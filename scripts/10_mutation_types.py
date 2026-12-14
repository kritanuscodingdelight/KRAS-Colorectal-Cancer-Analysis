import pandas as pd
mutations = pd.read_csv('data/kras_mutations.csv')
types = mutations['mutationType'].value_counts()
print(types.to_string())
types.to_csv('results/kras_mutation_types.csv')