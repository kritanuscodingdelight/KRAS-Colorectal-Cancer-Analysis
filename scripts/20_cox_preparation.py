import pandas as pd
df = pd.read_csv('data/survival_cohort.csv')
print('Tumour stages:')
print(df['AJCC_PATHOLOGIC_TUMOR_STAGE'].value_counts(dropna=False))
print('\nSex:')
print(df['SEX'].value_counts(dropna=False))
print('\nAge:')
print(df['AGE'].describe())