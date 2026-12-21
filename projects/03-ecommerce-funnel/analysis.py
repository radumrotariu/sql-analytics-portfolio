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

stages=["product_view","add_to_cart","checkout","purchase"]
assert (df[stages].diff(axis=1).iloc[:,1:]<=0).all().all()
funnel=pd.Series([len(df),*df[stages].sum().tolist()],index=["Sessions","Product","Cart","Checkout","Purchase"])
device=df.groupby("device").purchase.mean()*100
step=pd.DataFrame({"sessions":funnel,"pct_of_sessions":funnel/funnel.iloc[0]*100,"step_conversion":funnel/funnel.shift(1)*100})
step.to_csv(P/"outputs/funnel.csv")
dashboard(P,"E-commerce conversion funnel","6,500 unique sessions | stages must occur sequentially",
 [("Sessions",f"{len(df):,}"),("Purchases",f"{df.purchase.sum():,}"),("Session conversion",f"{df.purchase.mean():.1%}")],
 [lambda ax:bar(ax,funnel.iloc[::-1],"Stage completion","Sessions",True),lambda ax:bar(ax,device,"Conversion by device","%")])
print(f"Conversion {df.purchase.mean():.1%}; lowest device {device.idxmin()} ({device.min():.1f}%); view-to-cart {df.add_to_cart.sum()/df.product_view.sum():.1%}")
