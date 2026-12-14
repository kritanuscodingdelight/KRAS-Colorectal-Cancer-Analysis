import requests
import pandas as pd

base = "https://www.cbioportal.org/api"
study = "coadread_tcga_pan_can_atlas_2018"

r = requests.get(
    f"{base}/molecular-profiles/{study}_mutations/mutations",
    params={
        "sampleListId": f"{study}_sequenced",
        "entrezGeneId": 3845,
        "projection": "DETAILED"
    },
    timeout=60
)
r.raise_for_status()

mutations = pd.DataFrame(r.json())
mutations.to_csv('data/kras_mutations.csv', index=False)
print('mutation records:', len(mutations))
print('mutated samples:', mutations['sampleId'].nunique())