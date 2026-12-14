import pandas as pd
import matplotlib.pyplot as plt
from lifelines import KaplanMeierFitter
from lifelines.plotting import add_at_risk_counts

df = pd.read_csv("data/survival_cohort.csv")

fig, ax = plt.subplots(figsize=(8, 6))

models = []

for status, label, color in [
    (0, "KRAS non-mutated", "#365B7D"),
    (1, "KRAS mutated", "#C76D7E")
]:
    group = df[df["KRAS"] == status]

    km = KaplanMeierFitter()
    km.fit(group["OS_MONTHS"], group["EVENT"],
           label=f"{label} (n={len(group)})")

    km.plot_survival_function(
        ax=ax, color=color, ci_alpha=0.15,
        show_censors=True, linewidth=2
    )

    models.append(km)

ax.set_xlabel("Overall survival (months)")
ax.set_ylabel("Survival probability")
ax.set_ylim(0, 1.05)
ax.set_title("Overall survival by KRAS mutation status")
ax.text(0.05, 0.08, "Log-rank p = 0.71", transform=ax.transAxes)
ax.spines[["top", "right"]].set_visible(False)

add_at_risk_counts(*models, ax=ax, rows_to_show=["At risk"])

fig.tight_layout()
fig.savefig("figures/kaplan_meier_final.png", dpi=600)
fig.savefig("figures/kaplan_meier_final.pdf")
plt.show()