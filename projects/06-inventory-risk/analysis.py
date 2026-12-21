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

# Service-level approximation assuming independent daily demand and fixed lead time.
df["reorder_point"]=np.ceil(df.daily_demand*df.lead_days+1.645*df.demand_sd*np.sqrt(df.lead_days)).astype(int)
df["shortfall"]=(df.reorder_point-df.on_hand).clip(lower=0)
df["at_risk"]=df.shortfall>0; df["shortfall_cost"]=df.shortfall*df.unit_cost
df.sort_values("shortfall_cost",ascending=False).to_csv(P/"outputs/reorder_priority.csv",index=False,float_format="%.2f")
risk=df.groupby("warehouse").at_risk.mean()*100
cost=df.groupby("category").shortfall_cost.sum().sort_values()
dashboard(P,"Inventory replenishment risk","1,000 SKU snapshots | 95% illustrative service target",
 [("SKUs monitored",f"{len(df):,}"),("Below reorder point",f"{df.at_risk.mean():.1%}"),("Gap at unit cost",f"$ {df.shortfall_cost.sum():,.0f}")],
 [lambda ax:bar(ax,risk,"At-risk share by warehouse","%"),lambda ax:bar(ax,cost,"Replenishment gap by category","USD",True)])
print(f"At risk {df.at_risk.sum()} SKUs; highest share {risk.idxmax()} {risk.max():.1f}%; cost gap {df.shortfall_cost.sum():,.2f}")
