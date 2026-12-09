"""Rolling-origin ridge-regression forecast for monthly observed sales.
The final 12 months are untouched during hyperparameter selection.
Each forecast is one month ahead, using only observations available at its origin.
"""
import argparse
import json
from pathlib import Path
import numpy as np
import pandas as pd

ALPHAS = (0.01, 0.1, 1.0, 10.0, 100.0)
LAG = 12

def feature(y, t):
    return [y[t-1], y[t-2], y[t-3], np.mean(y[t-3:t]),
            y[t-12], t, np.sin(2*np.pi*t/12), np.cos(2*np.pi*t/12)]

def ridge_predict(y, t, alpha):
    x = np.asarray([feature(y, k) for k in range(LAG, t)])
    target = y[LAG:t]
    mean = x.mean(axis=0)
    scale = x.std(axis=0)
    scale[scale == 0] = 1
    z = (x-mean)/scale
    design = np.column_stack([np.ones(len(z)), z])
    penalty = np.eye(design.shape[1])*alpha
    penalty[0,0] = 0
    beta = np.linalg.solve(design.T@design+penalty, design.T@target)
    return max(0.0, float(np.r_[1, (np.asarray(feature(y,t))-mean)/scale]@beta))

def metrics(actual, forecast):
    error = np.asarray(forecast)-actual
    total = np.abs(actual).sum()
    return {'MAE': float(np.abs(error).mean()), 'RMSE': float(np.sqrt(np.mean(error**2))),
            'WAPE': float(np.abs(error).sum()/total) if total else None,
            'bias': float(error.sum()/total) if total else None}

def evaluate(y):
    y = np.asarray(y, dtype=float)
    if len(y)<48 or not np.isfinite(y).all() or (y<0).any():
        raise ValueError('Require at least 48 nonnegative, finite monthly observations')
    val = range(len(y)-24, len(y)-12)
    test = range(len(y)-12, len(y))
    scores = {a:metrics(y[list(val)], [ridge_predict(y,t,a) for t in val])['MAE'] for a in ALPHAS}
    alpha = min(ALPHAS,key=lambda a:scores[a])
    baselines = {'seasonal_naive': lambda t:y[t-12], 'moving_average_3': lambda t:float(y[t-3:t].mean())}
    val_scores = {name:metrics(y[list(val)], [fn(t) for t in val])['MAE'] for name,fn in baselines.items()}
    val_scores['ridge']=scores[alpha]
    selected=min(val_scores,key=val_scores.get)
    predictions={name:[float(fn(t)) for t in test] for name,fn in baselines.items()}
    predictions['ridge']=[ridge_predict(y,t,alpha) for t in test]
    actual=y[list(test)]
    results={name:metrics(actual,p) for name,p in predictions.items()}
    return {'alpha':alpha,'validation_mae':val_scores,'selected_on_validation':selected,
            'holdout':results,'forecast_horizon_months':1,'test_months':12,
            'target':'observed units sold; not unconstrained demand',
            'note':'One-step rolling forecasts use realized previous months; not a fixed 12-month forecast.'},pd.DataFrame({'actual':actual,**predictions})

def self_test():
    t=np.arange(60)
    y=300+2*t+40*np.sin(2*np.pi*t/12)
    result,frame=evaluate(y)
    assert len(frame)==12 and np.isfinite(frame.to_numpy()).all()
    # Predictions at each origin must not depend on the target or any future observation.
    k=48
    altered=y.copy();altered[k:]+=1e6
    assert np.isclose(ridge_predict(y,k,1),ridge_predict(altered,k,1))
    # Hyperparameter selection does not see the final test period.
    r2,_=evaluate(np.r_[y[:-12],y[-12:]+1000])
    assert result['alpha']==r2['alpha'] and result['selected_on_validation']==r2['selected_on_validation']
    assert metrics(np.array([1.,2.]),[1.,2.])['WAPE']==0
    return 'PASS: finite forecasts, time leakage checks, holdout isolation, metric checks'

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--orders',type=Path)
    parser.add_argument('--out',type=Path,default=Path('bi/ml_forecast'))
    parser.add_argument('--self-test',action='store_true')
    args=parser.parse_args()
    if args.self_test: print(self_test())
    if not args.orders: return
    orders=pd.read_csv(args.orders,usecols=['month','qty'])
    monthly=orders.assign(month=pd.PeriodIndex(orders.month,freq='M')).groupby('month').qty.sum().sort_index()
    expected=pd.period_range(monthly.index.min(),monthly.index.max(),freq='M')
    if not monthly.index.equals(expected): raise ValueError('Missing months: distinguish no sales from missing data first')
    result,frame=evaluate(monthly.to_numpy())
    frame.insert(0,'month',monthly.index[-12:].astype(str))
    args.out.mkdir(parents=True,exist_ok=True)
    frame.to_csv(args.out/'predictions.csv',index=False)
    (args.out/'metrics.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig,ax=plt.subplots(figsize=(10,4.6))
    for col in ['actual','seasonal_naive','moving_average_3','ridge']:
        ax.plot(frame.month,frame[col],marker='o',label=col)
    ax.set(title='One-month-ahead rolling holdout forecasts',ylabel='Units sold')
    ax.tick_params(axis='x',rotation=45);ax.legend();fig.tight_layout()
    fig.savefig(args.out/'forecast.png',dpi=150);plt.close(fig)
    print(json.dumps(result,indent=2))

if __name__=='__main__': main()
