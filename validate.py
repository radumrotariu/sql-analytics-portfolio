"""Cross-check query results, dimensional model, and portable BI source structure."""
from pathlib import Path
import json
import sqlite3
import zipfile
import xml.etree.ElementTree as ET
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parent
PROJECTS=ROOT/"projects"
dirs=list(PROJECTS.iterdir())
assert len(dirs)==3
for p in dirs:
    for f in ["data.csv","analysis.py","queries.sql","dashboard.png","README.md"]:
        assert (p/f).is_file(), (p.name,f)
    assert len(list((p/"outputs").glob("*.csv")))>=2

p=PROJECTS/"03-ecommerce-funnel"
df=pd.read_csv(p/"data.csv"); sql=pd.read_csv(p/"outputs/channel_funnel.csv")
assert sql.sessions.sum()==len(df) and sql.purchases.sum()==df.purchase.sum()
p=PROJECTS/"10-cohort-retention"
sql=pd.read_csv(p/"outputs/cohort_retention.csv")
py=pd.read_csv(p/"outputs/retention_matrix.csv",index_col=0)
for x in sql.itertuples():
    assert np.isclose(x.retention_pct,py.loc[x.cohort_month,str(x.month_age)],atol=.051)
for p in PROJECTS.rglob("*.json"): json.loads(p.read_text())
for p in PROJECTS.rglob("*.pbip"):
    j=json.loads(p.read_text()); report=p.parent/j["artifacts"][0]["report"]["path"]
    link=json.loads((report/"definition.pbir").read_text())
    model=report/link["datasetReference"]["byPath"]["path"]
    assert (model/"model.bim").exists()
for p in PROJECTS.rglob("*.twbx"):
    with zipfile.ZipFile(p) as z:
        assert z.testzip() is None
        twb=next(f for f in z.namelist() if f.endswith(".twb"))
        ET.fromstring(z.read(twb)); assert "tableau_data.csv" in z.namelist()
print("PASS: 3 project completeness, applicable cross-checks, and BI file integrity.")
