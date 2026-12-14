import requests

url = "https://www.cbioportal.org/api/studies/coadread_tcga_pan_can_atlas_2018/clinical-attributes"

r = requests.get(url, timeout=30)
r.raise_for_status()

fields = {
    "AGE", "SEX", "AJCC_PATHOLOGIC_TUMOR_STAGE",
    "OS_MONTHS", "OS_STATUS"
}

for a in r.json():
    if a["clinicalAttributeId"] in fields:
        print(a["clinicalAttributeId"], "|", a["displayName"])