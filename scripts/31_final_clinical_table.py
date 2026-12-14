import pandas as pd

df = pd.read_csv("data/integrated_cohort.csv")

df["KRAS"] = df["KRAS"].map({0: "Non-mutated", 1: "Mutated"})

df["Stage"] = df["AJCC_PATHOLOGIC_TUMOR_STAGE"].str.extract(
    r"^STAGE (IV|III|II|I)(?:[ABC])?$"
)[0].fillna("Missing")

df["Sex"] = df["SEX"].fillna("Missing")

table = {}

for name, g in df.groupby("KRAS"):
    n = len(g)

    rows = {
        "Patients": n,
        "Age (mean ± SD)": f"{g.AGE.mean():.2f} ± {g.AGE.std():.2f}",
        "Median age": g.AGE.median(),
        "Median observed survival (months)": g.OS_MONTHS.median()
    }

    for col in ["Sex", "Stage"]:
        for value, count in g[col].value_counts().items():
            rows[f"{col}: {value}"] = f"{count} ({count/n:.1%})"

    table[name] = rows

table = pd.DataFrame(table)
table.to_csv("results/clinical_table_final.csv")
print(table.to_string())