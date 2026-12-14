import pandas as pd
df=pd.read_csv('data/integrated_cohort.csv')
survival=df.dropna(subset=['OS_MONTHS', 'EVENT'])
survival = survival[survival['OS_MONTHS']>=0]

survival.to_csv('data/survival_cohort.csv', index=False)
print('Total patients:', len(survival))
print('Excluded patients:', len(df)-len(survival))
print('\nSurvival groups:')
print(survival.groupby('KRAS')['EVENT'].agg(
    patients='count',
    deaths='sum'
))