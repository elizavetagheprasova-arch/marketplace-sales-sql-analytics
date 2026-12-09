"""Reproducible SQLite performance and pre-analysis integrity checks.
Use a scratch database: never changes the source database.
Run after build_data.py. Timings are local measurements, not production SLAs.
"""
import argparse
import json
import math
import sqlite3
import statistics
import time
from pathlib import Path

CHECKS = {
    'duplicate_order_id': 'SELECT COUNT(*) FROM (SELECT order_id FROM orders GROUP BY order_id HAVING COUNT(*)>1)',
    'null_required': 'SELECT COUNT(*) FROM orders WHERE order_id IS NULL OR client_id IS NULL OR sku_id IS NULL OR month IS NULL OR qty IS NULL OR revenue IS NULL OR unit_price IS NULL OR unit_cost IS NULL OR cogs IS NULL OR contribution IS NULL OR delivery_cost IS NULL OR discount IS NULL',
    'orphan_client': 'SELECT COUNT(*) FROM orders o WHERE NOT EXISTS (SELECT 1 FROM clients c WHERE c.client_id=o.client_id)',
    'orphan_sku': 'SELECT COUNT(*) FROM orders o WHERE NOT EXISTS (SELECT 1 FROM products p WHERE p.sku_id=o.sku_id)',
    'invalid_values': 'SELECT COUNT(*) FROM orders WHERE qty<=0 OR unit_price<0 OR unit_cost<0 OR delivery_cost<0 OR discount<0 OR discount>1 OR revenue<0 OR cogs<0',
    'invalid_month': "SELECT COUNT(*) FROM orders WHERE length(month)<>7 OR month NOT GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]' OR substr(month,6,2) NOT BETWEEN '01' AND '12'",
    'revenue_mismatch': 'SELECT COUNT(*) FROM orders WHERE ABS(revenue-qty*unit_price)>0.011',
    'cogs_mismatch': 'SELECT COUNT(*) FROM orders WHERE ABS(cogs-qty*unit_cost)>0.011',
    'contribution_mismatch': 'SELECT COUNT(*) FROM orders WHERE ABS(contribution-(revenue-cogs-delivery_cost))>0.011',
    'duplicate_client_id': 'SELECT COUNT(*) FROM (SELECT client_id FROM clients GROUP BY client_id HAVING COUNT(*)>1)',
    'duplicate_sku_id': 'SELECT COUNT(*) FROM (SELECT sku_id FROM products GROUP BY sku_id HAVING COUNT(*)>1)',
}
def quality(db):
    failures = {k:db.execute(q).fetchone()[0] for k,q in CHECKS.items()}
    # Unusually large revenue is a review signal, not automatically a bad row.
    vals = [r[0] for r in db.execute('SELECT revenue FROM orders WHERE revenue IS NOT NULL ORDER BY revenue')]
    def quantile(p):
        j=(len(vals)-1)*p; lo=math.floor(j); hi=math.ceil(j)
        return vals[lo]+(vals[hi]-vals[lo])*(j-lo)
    if vals:
        q1,q3=quantile(.25),quantile(.75)
        fence=q3+1.5*(q3-q1)
        anomalies=sum(v>fence for v in vals)
    else:
        fence=None; anomalies=0
    return {'blocking_checks':failures,'status':'PASS' if not any(failures.values()) and vals else 'FAIL',
            'review_only':{'high_revenue_iqr_count':anomalies,'upper_fence':fence},
            'orders':len(vals)}

def benchmark(db, repeats=9):
    # The grain is one order row. No dimension joins are required for this KPI.
    # Avoid wrapping the month column in a function; use a sargable half-open range.
    query="SELECT COUNT(*), SUM(revenue), SUM(contribution) FROM bench_orders WHERE month>=? AND month<?"
    month=db.execute('SELECT MAX(month) FROM orders').fetchone()[0]
    year,m=map(int,month.split('-')); end=f'{year+(m==12):04d}-{m%12+1:02d}'
    args=(month,end)
    db.execute('CREATE TEMP TABLE bench_orders AS SELECT month,revenue,contribution FROM orders')
    def measure():
        plan=[r[3] for r in db.execute('EXPLAIN QUERY PLAN '+query,args)]
        expected=db.execute(query,args).fetchone()
        times=[]
        for _ in range(repeats):
            start=time.perf_counter_ns(); actual=db.execute(query,args).fetchone()
            times.append((time.perf_counter_ns()-start)/1e6)
            assert actual==expected
        return {'plan':plan,'median_ms':statistics.median(times),'result':expected}
    before=measure()
    # Covering index: predicate and projected measures live in the index.
    # This is intentionally a scratch copy; measure write/storage tradeoffs separately.
    db.execute('CREATE INDEX temp.idx_bench_month_cover ON bench_orders(month,revenue,contribution)')
    after=measure()
    assert before['result'][0]==after['result'][0]
    for a,b in zip(before['result'][1:],after['result'][1:]):
        assert math.isclose(a,b,rel_tol=1e-10,abs_tol=0.01)
    assert any('SCAN' in p for p in before['plan'])
    assert any('SEARCH' in p and 'COVERING INDEX' in p for p in after['plan'])
    return {'before':before,'after':after,'speedup':before['median_ms']/after['median_ms'],
            'repeats':repeats,'period':[month,end],'rows':db.execute('SELECT COUNT(*) FROM orders').fetchone()[0],
            'result_equivalence':'PASS','engine':sqlite3.sqlite_version}

def negative_tests(db):
    # Inject errors into isolated in-memory copy; never silently delete legitimate records.
    db.execute('SAVEPOINT injected')
    try:
        db.execute('INSERT INTO orders SELECT * FROM orders LIMIT 1')
        db.execute('UPDATE orders SET client_id=-1,qty=-1,revenue=revenue+100 WHERE rowid=(SELECT MIN(rowid) FROM orders)')
        db.execute('UPDATE orders SET month=NULL WHERE rowid=(SELECT MAX(rowid) FROM orders)')
        result=quality(db)
        assert result['status']=='FAIL'
        for key in ('duplicate_order_id','orphan_client','invalid_values','revenue_mismatch','null_required'):
            assert result['blocking_checks'][key]>0,key
        return {'status':'PASS','injected_checks_detected':5}
    finally:
        db.execute('ROLLBACK TO injected');db.execute('RELEASE injected')

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--db',type=Path,required=True)
    parser.add_argument('--out',type=Path,default=Path('bi/sql_quality_benchmark.json'))
    args=parser.parse_args()
    if not args.db.is_file(): raise FileNotFoundError(args.db)
    source=sqlite3.connect(args.db.resolve().as_uri()+'?mode=ro',uri=True)
    db=sqlite3.connect(':memory:')
    source.backup(db);source.close()
    # Strip constraints from only the scratch order table to test duplicate ingestion.
    db.execute('CREATE TABLE raw_orders AS SELECT * FROM orders')
    db.execute('DROP TABLE orders');db.execute('ALTER TABLE raw_orders RENAME TO orders')
    db.execute('CREATE INDEX IF NOT EXISTS idx_quality_client ON clients(client_id)')
    db.execute('CREATE INDEX IF NOT EXISTS idx_quality_sku ON products(sku_id)')
    report=quality(db)
    if report['status']!='PASS': raise RuntimeError(json.dumps(report))
    result={'quality':report,'negative_tests':negative_tests(db),'benchmark':benchmark(db)}
    assert quality(db)==report,'rollback failed'
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result,indent=2));db.close()

if __name__=='__main__':main()
