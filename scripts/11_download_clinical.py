import requests
import pandas as pd

base = "https://www.cbioportal.org/api"
study = "coadread_tcga_pan_can_atlas_2018"

r = requests.get(
    f"{base}/studies/{study}/clinical-data",
    params={"clinicalDataType": "PATIENT"},
    timeout=60
)
r.raise_for_status()

clinical=pd.DataFrame(r.json())
clinical.to_csv('data/clinical_raw.csv', index=False)

print('Clinical records:', len(clinical))
clinical.to_csv('data/clinical_raw.csv', index=False)

print('Clinical records:', len(clinical))
print('Unique patients:', clinical['patientId'].nunique())
print(clinical.columns.tolist())