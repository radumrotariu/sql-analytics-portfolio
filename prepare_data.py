"""Build compact analysis snapshots from downloaded public datasets."""
from pathlib import Path
import pandas as pd
import numpy as np
import io, zipfile, hashlib, json, calendar, sys

import urllib.request
ROOT=Path(__file__).resolve().parent
S=ROOT/'.source_downloads'; S.mkdir(exist_ok=True)
OUT=ROOT/'rebuilt'
URLS={}
for manifest in (ROOT/'projects').glob('*/source.json'):
    for source in json.loads(manifest.read_text())['sources']:
        filename=source['filename']; URLS[filename]=source['download_url']
        target=S/filename
        if not target.exists():
            print('Downloading',source['download_url'],flush=True)
            urllib.request.urlretrieve(source['download_url'],target)
        if hashlib.sha256(target.read_bytes()).hexdigest()!=source['sha256']:
            print('Source has changed since the original snapshot:',filename,flush=True)

UCI='https://archive.ics.uci.edu/dataset/'
CC='https://creativecommons.org/licenses/by/4.0/'
META={}
def src(file,title,page,credit,member,license=CC):
    return {'filename':file,'title':title,'dataset_page':page,'download_url':URLS[file],'citation':credit,'archive_member':member,'license_url':license,'sha256':hashlib.sha256((S/file).read_bytes()).hexdigest(),'retrieved':__import__('datetime').date.today().isoformat()}
def uci(file,title,id_slug,credit,member): return src(file,title,UCI+id_slug,credit,member)
def read(file,member,**kw):
    with zipfile.ZipFile(S/file) as z: return pd.read_csv(io.BytesIO(z.read(member)),**kw)
def save(repo,slug,title,d,sources,raw_count,method,question,limits):
    if repo!=ROOT.name and not (ROOT/'projects'/slug).exists(): return
    p=OUT/'projects'/slug;p.mkdir(parents=True,exist_ok=True)
    assert not d.isna().any().any(),(slug,d.isna().sum())
    d.to_csv(p/'data.csv',index=False,float_format='%.6f')
    meta={'project':title,'question':question,'source_rows':raw_count,'snapshot_rows':len(d),'columns':list(d.columns),'preparation':method,'limitations':limits,'sources':sources,'snapshot_sha256':hashlib.sha256((p/'data.csv').read_bytes()).hexdigest()}
    (p/'source.json').write_text(json.dumps(meta,indent=2,ensure_ascii=False)+'\n')
    print(repo,slug,len(d),flush=True)

# Retail: month-country financial totals; canceled invoices and nonpositive prices
# are handled explicitly rather than treating every invoice line as a sale.
ret=uci('retail.zip','Online Retail','352/online%2Bretail','Chen, D. (2015). Online Retail. UCI. https://doi.org/10.24432/C5BW33','Online Retail.xlsx')
if (S/'retail.pkl').exists(): r=pd.read_pickle(S/'retail.pkl')
else:
    with zipfile.ZipFile(S/'retail.zip') as z: r=pd.read_excel(io.BytesIO(z.read('Online Retail.xlsx')),usecols=['InvoiceNo','Quantity','InvoiceDate','UnitPrice','CustomerID','Country'])
n=len(r)
r['month']=r.InvoiceDate.dt.strftime('%Y-%m')
v=r[r.UnitPrice.gt(0)&r.Quantity.ne(0)].copy()
v['cancel']=v.InvoiceNo.astype(str).str.startswith('C') | v.Quantity.lt(0)
v['gross_gbp']=np.where(~v.cancel,v.Quantity*v.UnitPrice,0)
v['returns_gbp']=np.where(v.Quantity.lt(0),-v.Quantity*v.UnitPrice,0)
v['net_gbp']=v.gross_gbp-v.returns_gbp
v['purchase_invoice']=v.InvoiceNo.where(~v.cancel)
d=v.groupby(['month','Country'],as_index=False).agg(gross_gbp=('gross_gbp','sum'),returns_gbp=('returns_gbp','sum'),net_gbp=('net_gbp','sum'),purchase_invoices=('purchase_invoice','nunique'),line_count=('InvoiceNo','size')).rename(columns={'Country':'country'})
save('power-bi-portfolio','01-retail-sales','Online retail sales and returns',d,[ret],n,'All dated invoice lines with positive unit price and nonzero quantity; canceled/negative lines excluded from gross sales, negative quantities counted as returns. Grouped by calendar month and country. Invoice count is distinct within each month-country cell.','How do net sales, returns and market concentration vary across months?','Invoice data, not profit or audited accounts; December 2011 is partial. Negative lines are a proxy for returns. Invoice counts summed across cells assume invoice country/month is consistent.')
# Cohort uses observed positive purchases with customer IDs. Publish a small set
# of anonymous customer-month rows for cohort SQL rather than personal details.
p=v[~v.cancel & v.CustomerID.notna()].copy()
p['customer_id']=p.CustomerID.astype(int)
# A stable cohort sample avoids cherry-picking high spenders.
ids=sorted(p.customer_id.unique())[::5]
p=p[p.customer_id.isin(ids)]
d=p.groupby(['customer_id','month'],as_index=False).agg(purchase_invoices=('InvoiceNo','nunique'),sales_gbp=('gross_gbp','sum'))
save('sql-analytics-portfolio','10-cohort-retention','Customer cohort retention',d,[ret],n,'Positive noncanceled purchases with known customer IDs; every fifth sorted anonymous customer ID; aggregate purchases into observed customer-month rows. First observed month defines the cohort.','What fraction of each observed first-purchase cohort buys again in subsequent calendar months?','Sample is systematic, not guaranteed representative. First observed purchase may not be first lifetime purchase. December 2011 is partial and excluded from cohort retention. Missing months are no recorded positive purchase.')

s=uci('shoppers.zip','Online Shoppers Purchasing Intention','468/online%2Bshoppers%2Bpurchasing%2Bintention%2Bdataset','Sakar, C. & Kastro, Y. (2018). UCI. https://doi.org/10.24432/C5F88Q','online_shoppers_intention.csv')
x=read('shoppers.zip','online_shoppers_intention.csv')
x['month']=x.Month.str[:3].map({m:f'{i:02d} {m}' for i,m in enumerate(calendar.month_abbr) if i})
x['purchase']=x.Revenue.astype(int);x['weekend']=x.Weekend.astype(int)
x['page_band']=pd.cut(x.ProductRelated,[-1,0,5,20,50,np.inf],labels=['0','1–5','6–20','21–50','51+']).astype(str)
d=x.groupby(['month','VisitorType','weekend','page_band'],as_index=False).agg(sessions=('purchase','size'),purchases=('purchase','sum'),bounce_sum=('BounceRates','sum')).rename(columns={'VisitorType':'visitor_type'})
save('sql-analytics-portfolio','03-ecommerce-conversion','E-commerce session conversion',d,[s],len(x),'Group all sessions by month, visitor type, weekend flag and product-page count band; preserve session counts, purchase outcomes and bounce-rate sums for weighted aggregation.','Which observable session groups have higher or lower purchase conversion?','No event sequence or revenue amount; page counts and conversion occur in the same session, so descriptive only.')

t=uci('traffic.zip','Metro Interstate Traffic Volume','492/metro%2Binterstate%2Btraffic%2Bvolume','Hogue, J. (2019). Metro Interstate Traffic Volume. UCI. https://doi.org/10.24432/C5X60B','Metro_Interstate_Traffic_Volume.csv.gz')
x=read('traffic.zip','Metro_Interstate_Traffic_Volume.csv.gz',compression='gzip')
x['date_time']=pd.to_datetime(x.date_time)
# Duplicate timestamps can correspond to multiple weather categories. Average the
# recorded count once per timestamp, then use measured hours as denominators.
a=x.groupby('date_time',as_index=False).traffic_volume.mean()
a=a[a.date_time.dt.year.eq(2018)].copy()
a['month']=a.date_time.dt.strftime('%Y-%m');a['weekday']=a.date_time.dt.dayofweek.map(lambda n:f'{n+1} {calendar.day_abbr[n]}')
a['hour']=a.date_time.dt.hour
d=a.groupby(['month','weekday','hour'],as_index=False).agg(observed_hours=('traffic_volume','size'),vehicle_sum=('traffic_volume','sum'))
save('sql-analytics-portfolio','06-traffic-operations','Interstate traffic patterns',d,[t],len(x),'Average traffic volume for duplicate weather-linked timestamps; restrict to 2018; aggregate by month, weekday and hour, retaining observed-hour counts and vehicle sums.','When is westbound I-94 traffic typically highest, and how does the weekday hourly profile differ from weekends?','2018 records end in September; missing hours are not zero; one measurement station, not the whole highway network.')


# Rebuilt snapshots are separate from the version-controlled project files.
for f in (OUT/'projects').glob('*/data.csv'):
    original=ROOT/'projects'/f.parent.name/'data.csv'
    print(f.parent.name,'MATCH' if original.read_bytes()==f.read_bytes() else 'DIFF (review source version)',flush=True)
