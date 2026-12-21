"""Reproduce the analysis from the published dataset snapshot."""
from pathlib import Path
import sys
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parents[1]))
from common import *
import numpy as np
import pandas as pd
d=load(P)

run_sql(P,d)
cohort=pd.read_csv(P/'outputs'/'retention.csv')
pooled=pd.read_csv(P/'outputs'/'pooled_retention.csv').set_index('month_age')
mat=cohort.pivot(index='cohort_month',columns='month_age',values='retention_rate')
assert np.allclose(mat[0],1) and cohort.retention_rate.between(0,1).all()
customers=int(cohort[cohort.month_age.eq(0)].cohort_size.sum());m1=pooled.loc[1,'retention_rate']
findings=[f"The systematic sample contains {customers:,} customers observed through November 2011.",f"Pooled one-month retention was {m1:.1%}, using only cohorts with a full month of follow-up.",f"At month three, pooled retention was {pooled.loc[3,'retention_rate']:.1%}; this is repeat purchase in that month, not survival or cumulative retention."]
def heat(ax):
    im=ax.imshow(mat.to_numpy(),vmin=0,vmax=1,cmap='YlGnBu',aspect='auto');ax.set_xticks(range(len(mat.columns)),mat.columns);ax.set_yticks(range(len(mat.index)),mat.index);ax.set_xlabel('Months since first observed purchase');ax.set_title('Retention by cohort',loc='left');ax.figure.colorbar(im,ax=ax,shrink=.7)
finish(P,'Retail customer cohort retention','UCI Online Retail | systematic customer sample; through Nov 2011',
       [('Observed customers',f'{customers:,}'),('Month 1 return',f'{m1:.1%}'),('Month 3 return',f"{pooled.loc[3,'retention_rate']:.1%}")],
       [heat,lambda ax:line(ax,pooled.retention_rate*100,'Pooled monthly retention','Percent')],findings)
