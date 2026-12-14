import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("results/cox_multivariable.csv")

labels = [
    "KRAS mutation", "Age (per 10 years)", "Male sex",
    "Stage II", "Stage III", "Stage IV"
]

hr = df["exp(coef)"]
lower = df["exp(coef) lower 95%"]
upper = df["exp(coef) upper 95%"]

fig, ax = plt.subplots(figsize=(8, 5))

ax.errorbar(
    hr, labels,
    xerr=[hr - lower, upper - hr],
    fmt="o", color="#365B7D", capsize=4
)

ax.axvline(1, color="grey", linestyle="--")
ax.set_xscale("log")
ax.set_xlabel("Adjusted hazard ratio (95% CI)")
ax.set_title("Multivariable Cox regression")
ax.invert_yaxis()
ax.spines[["top", "right"]].set_visible(False)

fig.tight_layout()
fig.savefig("figures/cox_forest.png", dpi=600)
fig.savefig("figures/cox_forest.pdf")
plt.show()