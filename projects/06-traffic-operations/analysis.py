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
profile=pd.read_csv(P/'outputs'/'hourly_profile.csv')
peak=pd.read_csv(P/'outputs'/'peak_hours.csv')
hours=d.observed_hours.sum();avg=d.vehicle_sum.sum()/hours
weekday=profile[profile.day_type.eq('Weekday')].set_index('hour').avg_vehicles
weekend=profile[profile.day_type.eq('Weekend')].set_index('hour').avg_vehicles
findings=[f"The 2018 snapshot covers {hours:,} observed hours and averages {avg:,.0f} vehicles per observed hour.",f"The weekday hourly profile peaks at {weekday.idxmax():02d}:00 ({weekday.max():,.0f} vehicles/hour).",f"The weekend profile peaks at {weekend.idxmax():02d}:00 ({weekend.max():,.0f} vehicles/hour). Missing timestamps are excluded, not interpreted as zero."]
def hourly(ax):
    ax.plot(weekday.index,weekday,label='Weekday',color=TEAL,marker='o',ms=3);ax.plot(weekend.index,weekend,label='Weekend',color=BLUE,marker='o',ms=3);ax.set_title('Average hourly profile',loc='left');ax.set_xlabel('Hour of day');ax.set_ylabel('Vehicles / observed hour');ax.legend()
p=peak.head(7).set_index('weekday').avg_vehicles
finish(P,'Interstate traffic patterns','UCI Metro Interstate Traffic Volume | observed 2018 hours',
       [('Observed hours',f'{hours:,}'),('Avg vehicles / hour',f'{avg:,.0f}'),('Weekday peak',f'{weekday.idxmax():02d}:00')],
       [hourly,lambda ax:bar(ax,p.sort_values(),'Peak hour by day of week','Vehicles/hour',True)],findings)
