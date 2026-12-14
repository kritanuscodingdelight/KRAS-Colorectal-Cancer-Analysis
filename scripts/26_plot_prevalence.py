import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/integrated_cohort.csv")
counts = df["KRAS"].value_counts().reindex([0, 1])
percent = counts / len(df) * 100

fig, ax = plt.subplots(figsize=(6, 5))

bars = ax.bar(
    ["Non-mutated", "Mutated"],
    percent,
    color=["#7895B2", "#C76D7E"],
    width=0.55
)

ax.bar_label(
    bars,
    labels=[f"{p:.2f}%\n(n={n})" for p, n in zip(percent, counts)],
    padding=5
)

ax.set_ylabel("Percentage of samples (%)")
ax.set_title("KRAS mutation prevalence in colorectal cancer")
ax.set_ylim(0, 75)
ax.spines[["top", "right"]].set_visible(False)

fig.tight_layout()
fig.savefig("figures/kras_prevalence.png", dpi=600)
fig.savefig("figures/kras_prevalence.pdf")
plt.show()