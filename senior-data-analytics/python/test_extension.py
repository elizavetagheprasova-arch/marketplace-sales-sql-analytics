import tempfile
from pathlib import Path
import pandas as pd
from extend_analytics import run

with tempfile.TemporaryDirectory() as tmp:
    data=Path(tmp)/'input'; data.mkdir(); out=Path(tmp)/'output'
    months=pd.period_range('2024-01',periods=24,freq='M').astype(str)
    pd.DataFrame({'client_id':[1,2], 'segment':['retail','wholesale']}).to_csv(data/'clients.csv',index=False)
    pd.DataFrame({'sku_id':[1,2],'category':['A','B'],'supplier_id':[1,2]}).to_csv(data/'products.csv',index=False)
    rows=[(k*2+j,k%2+1,j,m,1,200 if k<12 else 215,100) for k,m in enumerate(months) for j in [1,2]]
    pd.DataFrame(rows,columns=['order_id','client_id','sku_id','month','qty','revenue','cogs']).to_csv(data/'orders.csv',index=False)
    pd.DataFrame([(m,j,1000) for m in months for j in [1,2]],columns=['month','sku_id','avg_stock_value']).to_csv(data/'inventory.csv',index=False)
    pd.DataFrame({'arm':['A']*4+['B']*4,'contribution':[10,20,30,40,20,30,40,50]}).to_csv(data/'experiments.csv',index=False)
    r=run(data,out)
    assert abs(r['gmroi_relative_change_pct']-15)<1e-8
    assert r['rfm_customers']==2 and r['snowflake_sales_rows']==48
    assert r['foreign_keys']=='PASS' and r['revenue_reconciliation']=='PASS'
    print('PASS: RFM; Snowflake referential integrity; revenue reconciliation; SciPy; GMROI +15% on controlled test fixture.')
