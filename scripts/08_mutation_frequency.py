import pandas as pd

samples = pd.read_csv('data/profiled_samples.csv')
mutations = pd.read_csv('data/kras_mutations.csv')
profiled = set(samples['sampleId'])
mutated = set(mutations['sampleId'])

assert mutated <= profiled
total = len(profiled)
positive = len(mutated)
negative = total-positive

print(f'KRAS mutated: {positive}')
print(f'KRAS non-mutated: {negative}')
print(f'Mutation Frequency: {positive/total:.2%}')