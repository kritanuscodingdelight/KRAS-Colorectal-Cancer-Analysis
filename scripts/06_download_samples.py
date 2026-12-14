import requests
import pandas as pd

base = "https://www.cbioportal.org/api"
sample_list = "coadread_tcga_pan_can_atlas_2018_sequenced"

r = requests.get(f"{base}/sample-lists/{sample_list}/sample-ids", timeout=30)
r.raise_for_status()

samples = pd.DataFrame({"sampleId": r.json()})
samples.to_csv('data/profiled_samples.csv', index=False)

print(samples.head())
print('total samples:', len(samples))
