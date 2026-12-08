"""RFM segmentation, snowflake dimensional model and GMROI audit."""
import argparse
import json
import sqlite3
from pathlib import Path
import pandas as pd
import numpy as np
from scipy.stats import ttest_ind, norm


def run(data, out):
    out.mkdir(parents=True, exist_ok=True)
    o, c, p, i, e = [pd.read_csv(data / (n + '.csv')) for n in ('orders','clients','products','inventory','experiments')]
    assert o.order_id.is_unique and c.client_id.is_unique and p.sku_id.is_unique
    assert o.client_id.isin(c.client_id).all() and o.sku_id.isin(p.sku_id).all()
    assert not i.duplicated(['month','sku_id']).any()
    assert (i.avg_stock_value >= 0).all()
    last = pd.Period(o.month.max(), freq='M') + 1
    rfm = o.groupby('client_id').agg(last_month=('month','max'), frequency=('order_id','nunique'), monetary=('revenue','sum')).reset_index()
    rfm['recency_months'] = [(last-pd.Period(m,freq='M')).n for m in rfm.last_month]
    for key, col, ascending in [('R','recency_months',False),('F','frequency',True),('M','monetary',True)]:
        rfm[key] = np.ceil(rfm[col].rank(pct=True,method='average',ascending=ascending)*5).clip(1,5).astype(int)
    rfm['segment'] = np.select([(rfm.R>=4)&(rfm.F>=4)&(rfm.M>=4),(rfm.R<=2)&((rfm.F>=4)|(rfm.M>=4)),(rfm.R>=4)&(rfm.F<=2),(rfm.R<=2)],['Champions','At risk high value','New or infrequent recent','Inactive'],default='Regular')
    rfm.to_csv(out/'rfm_customers.csv',index=False)
    summary=rfm.groupby('segment').agg(customers=('client_id','size'),revenue=('monetary','sum')).reset_index()
    summary.to_csv(out/'rfm_segments.csv',index=False)
    assert len(rfm)==o.client_id.nunique() and np.isclose(rfm.monetary.sum(),o.revenue.sum())
    db=out/'snowflake.sqlite'
    if db.exists(): db.unlink()
    with sqlite3.connect(db) as con:
        con.execute('PRAGMA foreign_keys=ON')
        con.executescript('''
        CREATE TABLE category(category TEXT PRIMARY KEY);
        CREATE TABLE supplier(supplier_id INTEGER PRIMARY KEY);
        CREATE TABLE segment(segment TEXT PRIMARY KEY);
        CREATE TABLE year(year INTEGER PRIMARY KEY);
        CREATE TABLE month(month TEXT PRIMARY KEY, year INTEGER NOT NULL REFERENCES year(year));
        CREATE TABLE product(sku_id INTEGER PRIMARY KEY, category TEXT NOT NULL REFERENCES category(category), supplier_id INTEGER NOT NULL REFERENCES supplier(supplier_id));
        CREATE TABLE customer(client_id INTEGER PRIMARY KEY, segment TEXT NOT NULL REFERENCES segment(segment));
        CREATE TABLE fact_sales(order_id INTEGER PRIMARY KEY, client_id INTEGER NOT NULL REFERENCES customer(client_id), sku_id INTEGER NOT NULL REFERENCES product(sku_id), month TEXT NOT NULL REFERENCES month(month), qty INTEGER NOT NULL, revenue REAL NOT NULL, cogs REAL NOT NULL);
        CREATE TABLE fact_inventory(month TEXT REFERENCES month(month), sku_id INTEGER REFERENCES product(sku_id), avg_stock_value REAL NOT NULL, PRIMARY KEY(month,sku_id));
        ''')
        months=sorted(set(o.month)|set(i.month))
        for name,frame in [('category',p[['category']].drop_duplicates()),('supplier',p[['supplier_id']].drop_duplicates()),('segment',c[['segment']].drop_duplicates()),('year',pd.DataFrame({'year':sorted({int(m[:4]) for m in months})})),('month',pd.DataFrame({'month':months,'year':[int(m[:4]) for m in months]})),('product',p[['sku_id','category','supplier_id']]),('customer',c[['client_id','segment']]),('fact_sales',o[['order_id','client_id','sku_id','month','qty','revenue','cogs']]),('fact_inventory',i[['month','sku_id','avg_stock_value']])]:
            con.executemany(f'INSERT INTO {name} VALUES ({",".join("?" for _ in frame.columns)})',frame.itertuples(index=False,name=None))
        assert not con.execute('PRAGMA foreign_key_check').fetchall()
        report=pd.read_sql_query('SELECT m.year, cat.category, s.supplier_id, SUM(f.revenue) AS revenue, SUM(f.revenue-f.cogs) AS gross_profit FROM fact_sales f JOIN month m ON m.month=f.month JOIN product p ON p.sku_id=f.sku_id JOIN category cat ON cat.category=p.category JOIN supplier s ON s.supplier_id=p.supplier_id GROUP BY m.year,cat.category,s.supplier_id',con)
        assert np.isclose(report.revenue.sum(),o.revenue.sum())
        report.to_csv(out/'snowflake_report.csv',index=False)
    periods=pd.period_range(end=last-1,periods=24,freq='M').astype(str)
    gm=[]
    for label, months in [('before',periods[:12]),('after',periods[12:])]:
        inv=i[i.month.isin(months)]; sales=o[o.month.isin(months)]
        assert set(inv.month)==set(months), 'GMROI requires complete monthly inventory data'
        assert len(inv)==12*len(p) and inv.sku_id.isin(p.sku_id).all(), 'Missing or inconsistent inventory SKU coverage'
        stock=inv.groupby('month').avg_stock_value.sum().mean()
        assert stock>0
        gp=(sales.revenue-sales.cogs).sum()
        gm.append({'period':label,'start':months[0],'end':months[-1],'gross_profit':float(gp),'average_stock_cost':float(stock),'gmroi':float(gp/stock)})
    delta=(gm[1]['gmroi']/gm[0]['gmroi']-1)*100 if gm[0]['gmroi']>0 else None
    pd.DataFrame(gm).to_csv(out/'gmroi_audit.csv',index=False)
    a,b=[e.loc[e.arm==arm,'contribution'] for arm in ['A','B']]
    test=ttest_ind(b,a,equal_var=False)
    mde=(norm.ppf(.975)+norm.ppf(.8))*np.sqrt(.35*.65*(1/len(a)+1/len(b)))
    result={'rfm_customers':len(rfm),'rfm_segments':summary.segment.tolist(),'snowflake_sales_rows':len(o),'foreign_keys':'PASS','revenue_reconciliation':'PASS','gmroi_periods':gm,'gmroi_relative_change_pct':delta,'welch_p':float(test.pvalue),'approx_conversion_mde_pp':float(mde*100),'note':'Results apply only to supplied input data. They do not authenticate employer KPIs.'}
    (out/'results.json').write_text(json.dumps(result,indent=2,ensure_ascii=False),encoding='utf-8')
    return result

if __name__=='__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('--data',type=Path,required=True); parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args(); print(json.dumps(run(args.data,args.out),indent=2,ensure_ascii=False))
