"""Deterministic synthetic reconstruction; no employer/customer records."""
from pathlib import Path
import sqlite3
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]; DATA=ROOT/'data'; DATA.mkdir(exist_ok=True)
rng=np.random.default_rng(42)
months=pd.period_range('2022-10','2026-09',freq='M').astype(str)
clients=pd.DataFrame({'client_id':np.arange(1,6501),'segment':rng.choice(['retail','entrepreneur','wholesale'],6500,p=[.55,.3,.15]),'acquisition_cost':rng.integers(400,4500,6500)})
products=pd.DataFrame({'sku_id':np.arange(1,5001),'category':rng.choice(['home','fabric','accessories','linen','decor'],5000),'unit_cost':rng.integers(80,1400,5000),'supplier_id':rng.integers(1,81,5000)})
products['list_price']=(products.unit_cost*rng.uniform(1.25,1.9,5000)).round(2)
n=150000
cid=np.r_[clients.client_id.to_numpy(),rng.integers(1,6501,n-6500)]
weights=np.arange(1,5001,dtype=float)**(-.55); weights/=weights.sum()
sku=rng.choice(products.sku_id,n,p=weights)
month=rng.choice(months,n,p=(lambda w:w/w.sum())(np.linspace(.65,1.35,48)*(1+.18*np.sin(np.arange(48)*2*np.pi/12))))
qty=rng.integers(1,9,n); discount=rng.choice([0,.05,.1,.15],n,p=[.5,.25,.18,.07]); cost=products.unit_cost.to_numpy()[sku-1]; price=(products.list_price.to_numpy()[sku-1]*(1+np.array([list(months).index(m) for m in month])*.002)*(1-discount)).round(2)
orders=pd.DataFrame({'order_id':np.arange(1,n+1),'client_id':cid,'sku_id':sku,'month':month,'qty':qty,'unit_price':price,'unit_cost':cost,'discount':discount,'delivery_cost':rng.integers(20,150,n)})
orders['revenue']=(orders.qty*orders.unit_price).round(2); orders['cogs']=orders.qty*orders.unit_cost; orders['contribution']=(orders.revenue-orders.cogs-orders.delivery_cost).round(2)
clients['first_month']=clients.client_id.map(orders.groupby('client_id').month.min())
monthly=orders.groupby(['month','sku_id']).qty.sum().rename('sold_qty'); idx=pd.MultiIndex.from_product([months,products.sku_id],names=['month','sku_id']); inv=monthly.reindex(idx,fill_value=0).reset_index(); inv['avg_stock_qty']=np.maximum(1,(inv.sold_qty*rng.uniform(.8,2.1,len(inv))+rng.integers(0,20,len(inv))).astype(int)); inv['stockout_days']=rng.choice([0,2,5,10],len(inv),p=[.82,.1,.06,.02]); inv['unit_cost']=products.unit_cost.to_numpy()[inv.sku_id.to_numpy()-1]; inv['avg_stock_value']=inv.avg_stock_qty*inv.unit_cost
exp=clients.sample(n=4000,random_state=42)[['client_id']].copy().reset_index(drop=True); exp['arm']=np.where(rng.permutation(len(exp))<2000,'A','B'); exp['discount']=np.where(exp.arm=='A',.05,.15); exp['converted']=(rng.random(len(exp))<np.where(exp.arm=='A',.35,.42)).astype(int); exp['revenue']=exp.converted*1000*(1-exp.discount); exp['contribution']=exp.revenue-exp.converted*700
expenses=clients[['client_id','first_month','acquisition_cost']].copy(); expenses['marketing_cost']=(expenses.acquisition_cost*.5).round(2); expenses['sales_labor']=(expenses.acquisition_cost*.35).round(2); expenses['first_order_incentive']=(expenses.acquisition_cost-expenses.marketing_cost-expenses.sales_labor).round(2)
for name,df in {'clients':clients,'products':products,'orders':orders,'inventory':inv,'experiments':exp,'expenses':expenses}.items():
 df.to_csv(DATA/f'{name}.csv',index=False)
with sqlite3.connect(DATA/'analytics.sqlite') as con:
 for name,df in {'clients':clients,'products':products,'orders':orders,'inventory':inv,'experiments':exp,'expenses':expenses}.items(): df.to_sql(name,con,index=False,if_exists='replace')
 con.executescript('CREATE UNIQUE INDEX IF NOT EXISTS idx_order ON orders(order_id); CREATE INDEX IF NOT EXISTS idx_client_month ON orders(client_id,month); CREATE INDEX IF NOT EXISTS idx_sku_month ON orders(sku_id,month);')
print('Generated:',len(clients),len(products),len(orders),len(inv),len(exp))
