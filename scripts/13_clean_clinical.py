import pandas as pd

df = pd.read_csv("data/clinical_processed.csv")

df["AGE"] = pd.to_numeric(df["AGE"], errors="coerce")
df["OS_MONTHS"] = pd.to_numeric(df["OS_MONTHS"], errors="coerce")

df["EVENT"] = df["OS_STATUS"].map({
    "0:LIVING": 0,
    "1:DECEASED": 1
})

df.to_csv("data/clinical_cleaned.csv", index=False)

print(df.isna().sum())
print("\nSurvival status:")
print(df["EVENT"].value_counts(dropna=False))
print("\nSurvival duration:")
print(df["OS_MONTHS"].describe())