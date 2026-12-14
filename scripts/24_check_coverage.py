import requests
import pandas as pd

base = "https://www.cbioportal.org/api"
study = "coadread_tcga_pan_can_atlas_2018"

samples = pd.read_csv("data/profiled_samples.csv")

r = requests.post(
    f"{base}/molecular-profiles/{study}_mutations/gene-panel-data/fetch",
    json={"sampleIds": samples["sampleId"].tolist()},
    timeout=60
)
r.raise_for_status()

coverage = pd.DataFrame(r.json())
coverage.to_csv("data/gene_panel_coverage.csv", index=False)

print(coverage.head().to_string(index=False))
print("Records:", len(coverage))
print("Columns:", coverage.columns.tolist())