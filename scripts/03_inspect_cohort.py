import requests

base ="https://www.cbioportal.org/api"
study = "coadread_tcga_pan_can_atlas_2018"

r=requests.get(f"{base}/studies/{study}/molecular-profiles", timeout=30)
r.raise_for_status()

for p in r.json():
    print(p['molecularProfileId'], '|', p['molecularAlterationType'])
    