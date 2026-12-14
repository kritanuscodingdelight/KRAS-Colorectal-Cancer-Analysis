import pandas as pd
from lifelines import CoxPHFitter

df=pd.read_csv('data/cox_cohort.csv')

df['AGE']/=10

cox = CoxPHFitter()

cox.fit(
    df,
    duration_col="OS_MONTHS",
    event_col="EVENT",
    formula="KRAS+AGE+MALE+C(STAGE)"
)

cox.print_summary()
cox.summary.to_csv('results/cox_multivariable.csv')