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
a=pd.read_csv(P/'outputs'/'visitor_conversion.csv').set_index('visitor_type')
b=pd.read_csv(P/'outputs'/'page_depth.csv').set_index('page_band').reindex(['0','1–5','6–20','21–50','51+'])
n=d.sessions.sum(); conversions=d.purchases.sum()
assert n==12330 and conversions<=n
findings=[f"{conversions:,} out of {n:,} sessions ended in a purchase ({conversions/n:.1%}).",f"{a.conversion_rate.idxmax().replace('_',' ')} had the highest visitor-type conversion ({a.conversion_rate.max():.1%}).",f"The {b.conversion_rate.idxmax()} product-page group had the highest conversion rate ({b.conversion_rate.max():.1%}); this is not a causal effect of page views."]
finish(P,'E-commerce session conversion','UCI Online Shoppers | weighted session outcomes',
       [('Sessions',f'{n:,}'),('Purchases',f'{conversions:,}'),('Conversion',f'{conversions/n:.1%}')],
       [lambda ax:bar(ax,a.conversion_rate*100,'Conversion by visitor type','Percent',True),lambda ax:bar(ax,b.conversion_rate*100,'Conversion by product page count','Percent')],findings)
