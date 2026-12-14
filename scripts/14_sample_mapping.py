import requests
import pandas as pd

url = "https://www.cbioportal.org/api/studies/coadread_tcga_pan_can_atlas_2018/samples"

r = requests.get(url, timeout=60)
r.raise_for_status()

samples = pd.DataFrame(r.json())[["sampleId", "patientId"]]
profiled = pd.read_csv("data/profiled_samples.csv")

mapping = profiled.merge(samples, on="sampleId", validate="one_to_one")

assert len(mapping) == len(profiled)

mapping.to_csv("data/sample_patient_mapping.csv", index=False)

print("Mapped samples:", len(mapping))
print("Unique patients:", mapping["patientId"].nunique())
print(mapping.head())