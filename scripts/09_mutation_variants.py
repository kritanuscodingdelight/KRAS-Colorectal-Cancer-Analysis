import pandas as pd
mutations = pd.read_csv('data/kras_mutations.csv')
variants = mutations['proteinChange'].value_counts()
print(variants.to_string())
variants.to_csv('results/kras_variant_frequency.csv')