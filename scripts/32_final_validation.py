import pandas as pd

full = pd.read_csv("data/integrated_cohort.csv")
surv = pd.read_csv("data/survival_cohort.csv")
cox = pd.read_csv("data/cox_cohort.csv")

for name, df in [
    ("Full cohort", full),
    ("Survival cohort", surv),
    ("Cox cohort", cox)
]:
    print(f"\n{name}")
    print("Patients:", len(df))
    print("Duplicates:", df.patientId.duplicated().sum())
    print("KRAS mutated:", df.KRAS.sum())
    print("Deaths:", df.EVENT.sum())

assert full.patientId.is_unique
assert surv.patientId.is_unique
assert cox.patientId.is_unique

assert set(cox.patientId) <= set(surv.patientId)
assert set(surv.patientId) <= set(full.patientId)

assert surv[["OS_MONTHS", "EVENT"]].notna().all().all()
assert (surv.OS_MONTHS >= 0).all()

print("\nAll validation checks passed.")