import pandas as pd
from lifelines import CoxPHFitter

df = pd.read_csv("data/survival_cohort.csv")

cox = CoxPHFitter()
cox.fit(
    df[["OS_MONTHS", "EVENT", "KRAS"]],
    duration_col="OS_MONTHS",
    event_col="EVENT"
)

cox.print_summary()
cox.summary.to_csv("results/cox_univariate.csv")