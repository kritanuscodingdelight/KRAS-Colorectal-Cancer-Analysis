import pandas as pd
from lifelines.statistics import logrank_test

df = pd.read_csv('data/survival_cohort.csv')
wt = df[df['KRAS']==0]
mut = df[df['KRAS']==1]
result = logrank_test(
    wt["OS_MONTHS"], mut["OS_MONTHS"],
    event_observed_A=wt["EVENT"],
    event_observed_B=mut["EVENT"]
)
result.print_summary()
result.summary.to_csv('results/logrank_test.csv')