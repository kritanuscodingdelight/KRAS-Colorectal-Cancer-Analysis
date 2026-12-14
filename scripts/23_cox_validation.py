import pandas as pd
from lifelines import CoxPHFitter
from lifelines.statistics import proportional_hazard_test

df = pd.read_csv("data/cox_cohort.csv")
df["AGE"] /= 10

cox = CoxPHFitter()
cox.fit(df, "OS_MONTHS", "EVENT",
        formula="KRAS + AGE + MALE + C(STAGE)")

test = proportional_hazard_test(cox, df, time_transform="rank")

print(test.summary)
test.summary.to_csv("results/cox_assumptions.csv")