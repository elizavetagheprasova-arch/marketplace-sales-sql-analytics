"""Reproduce synthetic analytics; never interpret outputs as employer KPIs."""
from pathlib import Path
import pandas as pd, numpy as np, json, sqlite3
from scipy.stats import ttest_ind, norm
from statsmodels.tsa.holtwinters import ExponentialSmoothing
from statsmodels.stats.proportion import proportions_ztest
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]; DATA=ROOT/'data'; OUT=ROOT/'bi'; OUT.mkdir(exist_ok=True)
c,p,o,i,e,x=[pd.read_csv(DATA/f'{n}.csv') for n in ['clients','products','orders','inventory','experiments','expenses']]
assert c.client_id.is_unique and p.sku_id.is_unique and o.order_id.is_unique and e.client_id.is_unique
assert o.client_id.isin(c.client_id).all() and o.sku_id.isin(p.sku_id).all()
assert not i.duplicated(['month','sku_id']).any() and not o.isna().any().any()
assert np.allclose(o.revenue,o.qty*o.unit_price) and np.allclose(o.contribution,o.revenue-o.cogs-o.delivery_cost)
assert np.allclose(x.acquisition_cost,x.marketing_cost+x.sales_labor+x.first_order_incentive)
assert o.groupby(['month','sku_id']).qty.sum().reindex(pd.MultiIndex.from_frame(i[['month','sku_id']]),fill_value=0).to_numpy().tolist()==i.sold_qty.tolist()
res={}; charts=[]
def save(name,title,draw):
 fig,ax=plt.subplots(figsize=(8,3.8)); draw(ax); ax.set_title(title,loc='left',fontweight='bold'); ax.spines[['top','right']].set_visible(False); fig.tight_layout(); fig.savefig(OUT/(name+'.png'),dpi=140); plt.close(fig); charts.append((name,title))
a=o[['client_id','month']].drop_duplicates().merge(c[['client_id','first_month']],on='client_id'); a['age']=(pd.PeriodIndex(a.month,freq='M')-pd.PeriodIndex(a.first_month,freq='M')).map(lambda q:q.n)
size=c.groupby('first_month').size(); mat=a.groupby(['first_month','age']).client_id.nunique().unstack(fill_value=0).div(size,axis=0); max_month=pd.Period(o.month.max(),freq='M')
for m in mat.index:
 mat.loc[m,[k for k in mat.columns if k>(max_month-pd.Period(m,freq='M')).n]]=np.nan
mat.to_csv(OUT/'01_cohorts.csv'); matured=c[pd.PeriodIndex(c.first_month,freq='M')<max_month]; r1=a[a.age==1].client_id.nunique()/len(matured)
res['01']={'clients':len(c),'month1_retention':round(r1,4),'definition':'M1 active / acquisitions with at least one subsequent observable month'}
save('01_retention','Monthly cohort retention',lambda ax: (ax.plot(mat.iloc[:,:13].mean(),marker='o'),ax.set(xlabel='Months since first purchase',ylabel='Mean cohort retention (unweighted)',ylim=(0,1.05))))
u=o.groupby('client_id').contribution.sum().rename('observed_margin').to_frame().join(x.set_index('client_id').acquisition_cost).join(c.set_index('client_id').segment); u['ratio']=u.observed_margin/u.acquisition_cost
monthly=o.groupby(['client_id','month']).contribution.sum().reset_index().merge(x[['client_id','acquisition_cost','first_month']],on='client_id').sort_values(['client_id','month']); monthly['cum']=monthly.groupby('client_id').contribution.cumsum(); paid=monthly[monthly['cum']>=monthly.acquisition_cost].drop_duplicates('client_id').copy(); paid['payback_months']=(pd.PeriodIndex(paid.month,freq='M')-pd.PeriodIndex(paid.first_month,freq='M')).map(lambda q:q.n+1)
seg=u.groupby('segment')[['observed_margin','acquisition_cost']].sum(); seg['ratio']=seg.observed_margin/seg.acquisition_cost; seg.to_csv(OUT/'02_unit_economics.csv'); res['02']={'mean_cac':round(x.acquisition_cost.mean(),2),'observed_margin_cac':round(u.observed_margin.sum()/u.acquisition_cost.sum(),2),'paid_back_share':round(len(paid)/len(c),4),'median_payback_months_among_paid':float(paid.payback_months.median())}; save('02_unit','Observed contribution / acquisition cost',lambda ax: seg.ratio.plot.bar(ax=ax,rot=0,ylabel='Ratio'))
A=e[e.arm=='A']; B=e[e.arm=='B']; d=B.contribution.mean()-A.contribution.mean(); se=np.sqrt(A.contribution.var(ddof=1)/len(A)+B.contribution.var(ddof=1)/len(B)); t=ttest_ind(B.contribution,A.contribution,equal_var=False); z,pv=proportions_ztest([B.converted.sum(),A.converted.sum()],[len(B),len(A)]); mde=(norm.ppf(.975)+norm.ppf(.8))*np.sqrt(2*.35*.65/2000)
agg=e.groupby('arm').agg(n=('client_id','size'),conversion=('converted','mean'),revenue_per_client=('revenue','mean'),contribution_per_client=('contribution','mean')); agg.to_csv(OUT/'03_experiment.csv'); res['03']={'n_per_arm':len(A),'conversion_A':round(A.converted.mean(),4),'conversion_B':round(B.converted.mean(),4),'conversion_p':float(pv),'margin_delta_per_client':round(d,2),'margin_ci95':[round(d-1.96*se,2),round(d+1.96*se,2)],'margin_p':float(t.pvalue),'approx_mde_conversion_pp':round(mde*100,2),'projected_delta_10000':round(d*10000,2)}; save('03_experiment','Contribution per randomized client',lambda ax: (ax.bar(['A: 5%','B: 15%'],[A.contribution.mean(),B.contribution.mean()],yerr=[1.96*A.contribution.sem(),1.96*B.contribution.sem()],capsize=5),ax.set_ylabel('RUB / assigned client')))
def kpi(q): return np.array([q.client_id.nunique(),len(q)/q.client_id.nunique(),q.revenue.sum()/len(q)])
periods=sorted(o.month.unique()); old=o[o.month.isin(periods[-24:-12])]; new=o[o.month.isin(periods[-12:])]; v0=kpi(old); v1=kpi(new); bridge=[np.prod(v0)]; v=v0.copy(); effects=[]
for j in range(3): v[j]=v1[j]; nxt=np.prod(v); effects.append(nxt-bridge[-1]); bridge.append(nxt)
assert np.isclose(sum(effects),new.revenue.sum()-old.revenue.sum()); rev=pd.DataFrame({'driver':['Active customers','Order frequency','Average order value'],'delta':effects}); rev.to_csv(OUT/'04_revenue_bridge.csv',index=False); res['04']={'old_revenue':round(bridge[0],2),'new_revenue':round(bridge[-1],2),'drivers':dict(zip(rev.driver,rev.delta.round(2))),'order_dependence':'Sequential substitution in the stated order'}; save('04_revenue','Revenue change by driver (sequential)',lambda ax: (ax.bar(rev.driver,rev.delta/1e6),ax.axhline(0,color='black',lw=.8),ax.set_ylabel('Million RUB')))
y=o.groupby('month').qty.sum().sort_index(); train=y.iloc[:-12]; test=y.iloc[-12:]; pred={'Seasonal naive':train.iloc[-12:].to_numpy(),'Moving average':np.repeat(train.iloc[-3:].mean(),12),'Holt-Winters':np.asarray(ExponentialSmoothing(train.to_numpy(dtype=float),trend='add',seasonal='add',seasonal_periods=12,initialization_method='estimated').fit().forecast(12))}; metrics=[]
for k,f in pred.items():
 err=np.asarray(f)-test.to_numpy(); metrics.append({'model':k,'MAE':np.abs(err).mean(),'WAPE':np.abs(err).sum()/test.sum(),'RMSE':np.sqrt(np.mean(err**2)),'bias':err.sum()/test.sum()})
fm=pd.DataFrame(metrics).set_index('model'); fm.to_csv(OUT/'05_forecast_metrics.csv'); best=fm.WAPE.idxmin(); res['05']={'best_holdout_model':best,'wape':round(fm.loc[best,'WAPE'],4),'mae':round(fm.loc[best,'MAE'],2),'bias':round(fm.loc[best,'bias'],4),'target':'observed units sold; not unconstrained demand'}; save('05_forecast','12-month holdout: actual vs forecast',lambda ax: (ax.plot(test.index,test.to_numpy(),label='Actual',marker='o'),ax.plot(test.index,pred[best],label=best,marker='.'),ax.tick_params(axis='x',rotation=45),ax.legend(),ax.set_ylabel('Units sold')))
inv=i[i.month.isin(periods[-12:])]; oo=new.assign(gp=new.revenue-new.cogs); sku=oo.groupby('sku_id').agg(gp=('gp','sum'),cogs=('cogs','sum')).reindex(p.sku_id,fill_value=0); st=inv.groupby('sku_id').agg(stock=('avg_stock_value','mean'),mean=('sold_qty','mean'),std=('sold_qty','std')); sku=sku.join(st); sku['gmroi']=sku.gp/sku.stock; sku=sku.sort_values('gp',ascending=False); before=(sku.gp.clip(lower=0).cumsum()-sku.gp.clip(lower=0))/sku.gp.clip(lower=0).sum(); sku['ABC']=np.select([before<.8,before<.95],['A','B'],default='C'); cv=sku['std']/sku['mean'].replace(0,np.nan); sku['XYZ']=np.select([cv<=.5,cv<=1],['X','Y'],default='Z'); sku.to_csv(OUT/'06_sku.csv'); res['06']={'gmroi':round(sku.gp.sum()/sku.stock.sum(),4),'turnover':round(sku.cogs.sum()/sku.stock.sum(),4),'dio':round(365/(sku.cogs.sum()/sku.stock.sum()),2),'sku_count':len(sku),'stockout_days_are_independent_synthetic':True}; save('06_inventory','ABC / XYZ distribution',lambda ax: pd.crosstab(sku.ABC,sku.XYZ).plot.bar(ax=ax,rot=0,ylabel='SKU count'))
res['07']={'orders':len(o),'inventory_rows':len(i),'clients':len(c),'products':len(p),'experiment_rows':len(e),'expense_rows':len(x),'checks':'PASS: keys, references, completeness, revenue, margin, expense and inventory reconciliation'}; trend=o.groupby('month')[['revenue','contribution']].sum()/1e6; trend.to_csv(OUT/'07_monthly_kpi.csv'); save('07_bi','Executive KPI trend',lambda ax: (trend.plot(ax=ax),ax.set_ylabel('Million RUB')))
with sqlite3.connect(DATA/'analytics.sqlite') as con:
 for path in sorted((ROOT/'sql').glob('*.sql')):
  result=pd.read_sql_query(path.read_text(),con)
  if path.name.startswith('07'): assert not result.failures.any()
  print(path.name,'PASS',len(result))
(OUT/'results.json').write_text(json.dumps(res,ensure_ascii=False,indent=2))
import base64, html
parts=['<!doctype html><meta charset="utf-8"><title>Elizaveta Cheprasova | Analytics portfolio</title><style>body{font:16px system-ui;max-width:1000px;margin:40px auto;padding:0 20px;color:#17233b}section{border-bottom:1px solid #ddd;padding:20px 0}img{max-width:100%}pre{white-space:pre-wrap;background:#f1f5f9;padding:12px}</style><h1>Data Analytics Portfolio</h1><p>Elizaveta Cheprasova | All charts and calculated metrics use synthetic data, not employer results.</p>']
for name,title in charts:
 b=base64.b64encode((OUT/(name+'.png')).read_bytes()).decode(); parts.append(f'<section><h2>{html.escape(title)}</h2><img alt="{html.escape(title)}" src="data:image/png;base64,{b}"><pre>{html.escape(json.dumps(res[name[:2]],indent=2))}</pre></section>')
(OUT/'dashboard.html').write_text(''.join(parts)); print(json.dumps(res,ensure_ascii=False,indent=2))
