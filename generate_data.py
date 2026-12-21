"""Create deterministic, entirely fictional case-study datasets. No real people or companies."""
from pathlib import Path
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parent / "projects"
r=np.random.default_rng(42)
SELECTED = {'06-inventory-risk', '03-ecommerce-funnel', '10-cohort-retention'}

def save(name, df):
    if name not in SELECTED: return
    p=ROOT/name; p.mkdir(parents=True,exist_ok=True)
    df.to_csv(p/"data.csv",index=False,float_format="%.2f")
    print(name,len(df))

def days(n,start="2024-01-01",span=730):
    return (pd.Timestamp(start)+pd.to_timedelta(r.integers(0,span,n),unit="D")).strftime("%Y-%m-%d")
def choice(xs,n,p=None): return r.choice(xs,n,p=p)

# 01 Retail: order lines with seasonal/category/region variation and discounts.
n=4800
cat=choice(["Furniture","Technology","Office supplies","Home decor"],n)
region=choice(["North","South","East","West"],n)
q=r.integers(1,7,n); price=np.round(r.lognormal(3.9,.65,n),2); disc=choice([0,.05,.1,.15,.25],n)
rev=np.round(q*price*(1-disc),2); cost=np.round(q*price*choice([.48,.57,.67,.78],n),2)
save("01-retail-sales",pd.DataFrame(dict(order_id=np.arange(1,n+1),date=days(n),region=region,category=cat,quantity=q,unit_price=price,discount=disc,revenue=rev,cost=cost)))

# 02 Churn: features observable before the subsequent 90-day churn window.
n=4200; tenure=r.integers(1,73,n); support=r.poisson(1.7,n); usage=r.gamma(2.4,8,n); fee=r.normal(62,17,n).clip(15,130); contract=choice(["Monthly","Annual"],n,[.64,.36])
logit=-.65-.035*tenure+.31*support-.035*usage+.012*(fee-60)+.95*(contract=="Monthly")
p=1/(1+np.exp(-logit))
save("02-subscription-churn",pd.DataFrame(dict(customer_id=np.arange(1,n+1),tenure_months=tenure,support_tickets=support,weekly_hours=usage,monthly_fee=fee,contract=contract,churned=r.binomial(1,p))))

# 03 Funnel: one row per session; sequential conditional events.
n=6500; channel=choice(["Organic","Paid search","Social","Email","Direct"],n)
device=choice(["Desktop","Mobile","Tablet"],n,[.37,.57,.06]); product=r.random(n)<np.where(channel=="Email",.78,.63)
cart=product & (r.random(n)<np.where(device=="Mobile",.44,.55)); checkout=cart & (r.random(n)<.71); purchase=checkout & (r.random(n)<np.where(device=="Mobile",.61,.80))
save("03-ecommerce-funnel",pd.DataFrame(dict(session_id=np.arange(1,n+1),date=days(n,span=365),channel=channel,device=device,product_view=product.astype(int),add_to_cart=cart.astype(int),checkout=checkout.astype(int),purchase=purchase.astype(int))))

# 04 Forecast: 30 months of daily demand with weekly pattern, growth and promotions.
dates=pd.date_range("2023-01-01","2025-06-30"); i=np.arange(len(dates)); promo=r.binomial(1,.12,len(i)); units=np.maximum(0,np.rint(105+.065*i+18*np.sin(i*2*np.pi/7)+15*np.sin(i*2*np.pi/365.25)+22*promo+r.normal(0,9,len(i)))).astype(int)
save("04-demand-forecast",pd.DataFrame(dict(date=dates.strftime("%Y-%m-%d"),units=units,promotion=promo)))

# 05 Marketing: daily channel/campaign granularity, varying cost efficiency.
rows=[]
for d in pd.date_range("2025-01-01","2025-06-30"):
 for channel,cpc,ctr,cvr in [("Paid search",1.3,.065,.044),("Paid social",.75,.026,.023),("Display",.55,.013,.012),("Email",.26,.105,.055)]:
  impressions=int(r.integers(1700,18000)); clicks=r.binomial(impressions,ctr); conversions=r.binomial(clicks,cvr)
  spend=round(clicks*cpc*r.uniform(.85,1.15),2); revenue=round(conversions*r.uniform(65,110),2)
  rows.append((str(d.date()),channel,impressions,clicks,conversions,spend,revenue))
save("05-marketing-performance",pd.DataFrame(rows,columns="date channel impressions clicks conversions spend revenue".split()))

# 06 Inventory: current SKU/location snapshots with lead times and demand variability.
n=1000; demand=r.gamma(2,7,n); lead=r.integers(4,36,n); sd=demand*r.uniform(.15,.55,n); stock=np.maximum(0,np.rint(demand*lead*r.uniform(.35,2.4,n))).astype(int); unit=r.lognormal(3.3,.75,n)
save("06-inventory-risk",pd.DataFrame(dict(sku_id=np.arange(1,n+1),warehouse=choice(["Central","North","Coastal","West"],n),category=choice(["Parts","Packaging","Hardware","Consumables"],n),daily_demand=demand,demand_sd=sd,lead_days=lead,on_hand=stock,unit_cost=unit)))

# 07 Budget: department-month line items with seasonality and directional variances.
rows=[]
for m in pd.period_range("2024-01","2025-12",freq="M"):
 for dept,base,bias in [("Engineering",95000,.06),("Sales",72000,-.025),("Operations",68000,.035),("Marketing",52000,.10),("Finance",31000,-.04)]:
  for expense,share in [("Payroll",.62),("Software",.17),("Services",.15),("Travel",.06)]:
   budget=round(base*share*(1+.025*(m.year-2024))*r.uniform(.93,1.07),2); actual=round(budget*(1+bias+r.normal(0,.085)),2)
   rows.append((str(m),dept,expense,budget,actual))
save("07-budget-variance",pd.DataFrame(rows,columns="month department expense_type budget actual".split()))

# 08 Hotel: one row per property, date, and room class (occupancy as weighted ratio).
rows=[]
for d in pd.date_range("2025-01-01","2025-12-31"):
 for prop,cap,bias in [("City",110,.04),("Coast",82,-.04),("Airport",95,.02)]:
  for room,frac,adr in [("Standard",.65,105),("Premium",.26,155),("Suite",.09,240)]:
   available=round(cap*frac); occ=np.clip(.69+bias+.12*np.sin((d.dayofyear-100)*2*np.pi/365)+(.07 if d.dayofweek in [4,5] else 0)+r.normal(0,.09),.2,.98)
   sold=r.binomial(available,occ); rate=round(adr*(1+.17*np.sin((d.dayofyear-100)*2*np.pi/365))*r.uniform(.9,1.1),2)
   rows.append((str(d.date()),prop,room,available,sold,round(sold*rate,2)))
save("08-hotel-revenue",pd.DataFrame(rows,columns="date property room_type rooms_available rooms_sold room_revenue".split()))

# 09 Customer segmentation: repeat transactions with varying purchase intensity.
rows=[]
for cid in range(1,951):
 count=int(1+r.poisson(r.gamma(1.7,2.3))); avg=r.lognormal(3.75,.6)
 for date in days(count,span=730):
  rows.append((len(rows)+1,cid,date,round(avg*r.uniform(.45,1.8),2)))
save("09-customer-segmentation",pd.DataFrame(rows,columns="order_id customer_id date revenue".split()))

# 10 Cohorts: subscriptions that begin in different months; consecutive active months.
rows=[]
for m in pd.period_range("2024-01","2025-12",freq="M"):
 for k in range(75):
  cid=(m.year-2024)*900+(m.month-1)*75+k+1; months=1
  while m+months<=pd.Period("2025-12") and r.random()<(.83 if months<=3 else .92): months+=1
  for age in range(months): rows.append((cid,str(m),str(m+age),age,round(r.uniform(35,80),2)))
save("10-cohort-retention",pd.DataFrame(rows,columns="customer_id cohort_month activity_month month_age revenue".split()))
