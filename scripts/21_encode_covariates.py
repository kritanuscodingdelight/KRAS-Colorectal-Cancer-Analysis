import pandas as pd
df = pd.read_csv("data/survival_cohort.csv")

df["STAGE"] = df["AJCC_PATHOLOGIC_TUMOR_STAGE"].str.extract(
    r"^STAGE (IV|III|II|I)(?:[ABC])?$"
)

df["MALE"] = df["SEX"].map({"Male": 1, "Female": 0})

df = df.dropna(subset=["AGE", "STAGE", "MALE"])

df.to_csv("data/cox_cohort.csv", index=False)

print("Eligible patients:", len(df))
print("Deaths:", int(df["EVENT"].sum()))
print("\nStage distribution:")
print(df["STAGE"].value_counts().sort_index())