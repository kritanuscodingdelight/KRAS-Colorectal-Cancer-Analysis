import pandas as pd
import matplotlib.pyplot as plt
from lifelines import KaplanMeierFitter
df=pd.read_csv('data/survival_cohort.csv')
fig, ax = plt.subplots(figsize=(8,6))
km=KaplanMeierFitter()
for status, label in [(0, 'KRAS non-mutated'), (1, 'KRAS mutated')]:
    group = df[df['KRAS']==status]
    km.fit(group['OS_MONTHS'], group['EVENT'], label=label)
    km.plot_survival_function(ax=ax, ci_show=True)
    print(label, "| Median survival:", km.median_survival_time_)
ax.set_xlabel('Overall survival in months')
ax.set_ylabel('Survival Probability')
ax.set_title('Overall survival by KRAS mutation status')
ax.set_ylim(0, 1.05)
fig.tight_layout()
fig.savefig('figures/kaplan_meier.png', dpi=300)
plt.show()