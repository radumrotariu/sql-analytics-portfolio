"""Reproduce the analysis, SQL results and visualization."""
from pathlib import Path
import sys
import numpy as np
import pandas as pd
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parents[1]))
from common import load,run_sql,dashboard,bar,line,TEAL,BLUE,GOLD,INK
df=load(P)
run_sql(P,df)

cohort=df.groupby(["cohort_month","month_age"]).customer_id.nunique().unstack()
# Missing future months are not churn. Mature cells absent after signup are zeros.
for m in cohort.index:
 for a in cohort.columns:
  if pd.Period(m)+int(a)<=pd.Period("2025-12") and pd.isna(cohort.loc[m,a]): cohort.loc[m,a]=0
ret=cohort.div(cohort[0],axis=0)*100
assert (ret[0]==100).all()
ret.to_csv(P/"outputs/retention_matrix.csv",float_format="%.2f")
eligible=cohort[3].notna(); weighted=cohort.loc[eligible,3].sum()/cohort.loc[eligible,0].sum()
def heat(ax):
 sample=ret.iloc[::2,:12]
 ax.imshow(sample,aspect="auto",cmap="YlGnBu",vmin=0,vmax=100)
 ax.set(yticks=np.arange(len(sample)),yticklabels=sample.index,xticks=np.arange(sample.shape[1]),xlabel="Month since signup",title="Retention heatmap · every second cohort")
 for j in range(sample.shape[0]):
  for k in range(sample.shape[1]):
   v=sample.iloc[j,k]
   if pd.notna(v): ax.text(k,j,f"{v:.0f}",ha="center",va="center",fontsize=7,color="white" if v>65 else INK)
def weighted_curve(ax):
 s=pd.Series({a:cohort[a].sum()/cohort.loc[cohort[a].notna(),0].sum()*100 for a in cohort.columns[:13]})
 line(ax,s,"Weighted retention · eligible cohorts","%")
dashboard(P,"Subscription cohort retention","Signup-month cohorts | observed through December 2025 | blank = not yet observed",
 [("New subscribers",f"{cohort[0].sum():,.0f}"),("Month 3 retention",f"{weighted:.1%}"),("Cohorts",f"{len(cohort)}")],[heat,weighted_curve])
print(f"Month 3 eligible-cohort retention {weighted:.1%}; total subscribers {cohort[0].sum():.0f}")
