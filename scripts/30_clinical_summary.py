import pandas as pd

df = pd.read_csv("data/integrated_cohort.csv")
df["KRAS"] = df["KRAS"].map({0: "Non-mutated", 1: "Mutated"})

summary = df.groupby("KRAS").agg(
    Patients=("patientId", "nunique"),
    Median_Age=("AGE", "median"),
    Mean_Age=("AGE", "mean"),
    Age_SD=("AGE", "std"),
    Deaths=("EVENT", "sum"),
    Median_Followup=("OS_MONTHS", "median")
).round(2)

sex = pd.crosstab(df["SEX"].fillna("Missing"), df["KRAS"])
stage = pd.crosstab(
    df["AJCC_PATHOLOGIC_TUMOR_STAGE"].fillna("Missing"),
    df["KRAS"]
)

table = pd.concat([summary.T, sex, stage])

table.to_csv("results/clinical_characteristics.csv")
print(table.to_string())