import pandas as pd
mapping = pd.read_csv('data/sample_patient_mapping.csv')
mutations = pd.read_csv('data/kras_mutations.csv')
clinical=pd.read_csv('data/clinical_cleaned.csv')

mapping['KRAS']=mapping['sampleId'].isin(mutations['sampleId']).astype(int)
df=mapping.merge(clinical, on='patientId', how='left', validate='one_to_one')
df.to_csv('data/integrated_cohort.csv', index=False)
print('Total patients:', len(df))
print('\n KRAS status:')
print(df['KRAS'].value_counts())
print('\nMissing values:')
print(df.isna().sum())