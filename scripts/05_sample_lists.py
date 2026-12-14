import requests

url = "https://www.cbioportal.org/api/studies/coadread_tcga_pan_can_atlas_2018/sample-lists"

r = requests.get(url, timeout=30)
r.raise_for_status()

for s in r.json():
    print(s["sampleListId"], "|", s["description"])