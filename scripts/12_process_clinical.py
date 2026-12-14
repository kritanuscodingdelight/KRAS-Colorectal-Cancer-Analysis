import pandas as pd

df = pd.read_csv("data/clinical_raw.csv")

fields = [
    "AGE", "SEX", "AJCC_PATHOLOGIC_TUMOR_STAGE",
    "OS_MONTHS", "OS_STATUS"
]

clinical = df[df["clinicalAttributeId"].isin(fields)]

clinical = clinical.pivot(
    index="patientId",
    columns="clinicalAttributeId",
    values="value"
).reset_index()

clinical.to_csv("data/clinical_processed.csv", index=False)

print(clinical.head().to_string(index=False))
print("Shape:", clinical.shape)
print("\nMissing values:")
print(clinical.isna().sum())