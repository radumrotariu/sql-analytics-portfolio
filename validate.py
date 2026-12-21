"""Validate committed snapshot integrity, source details and generated artifacts."""
from pathlib import Path
import json, hashlib, zipfile, xml.etree.ElementTree as ET
import pandas as pd
ROOT=Path(__file__).resolve().parent
for project in sorted((ROOT/'projects').iterdir()):
    m=json.loads((project/'source.json').read_text()); data=project/'data.csv'
    assert hashlib.sha256(data.read_bytes()).hexdigest()==m['snapshot_sha256']
    df=pd.read_csv(data)
    assert len(df)==m['snapshot_rows'] and list(df.columns)==m['columns']
    assert not df.isna().any().any()
    assert len(json.loads((project/'outputs/findings.json').read_text()))>=3
    assert (project/'dashboard.png').read_bytes().startswith(b'\x89PNG')
    readme=(project/'README.md').read_text()
    for s in m['sources']:
        assert s['dataset_page'].startswith('https://') and s['download_url'].startswith('https://')
        assert len(s['sha256'])==64
        assert s['dataset_page'] in readme and s['download_url'] in readme
    for f in project.rglob('*.json'): json.loads(f.read_text())
    for f in project.rglob('*.bim'): json.loads(f.read_text())
    for f in project.rglob('*.pbip'): json.loads(f.read_text())
    for f in project.rglob('*.pbir'): json.loads(f.read_text())
    for f in project.rglob('*.twb'): ET.parse(f)
    for f in project.rglob('*.twbx'):
        with zipfile.ZipFile(f) as z:
            assert z.testzip() is None and any(n.endswith('.twb') for n in z.namelist())
    print(project.name, 'OK')
