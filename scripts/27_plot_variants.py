import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/kras_mutations.csv")
variants = df["proteinChange"].value_counts().head(10).sort_values()

fig, ax = plt.subplots(figsize=(8, 5))

bars = ax.barh(variants.index, variants.values, color="#7895B2")

ax.bar_label(bars, padding=4)
ax.set_xlabel("Number of mutation records")
ax.set_ylabel("KRAS protein variant")
ax.set_title("Distribution of recurrent KRAS mutations")
ax.set_xlim(0, variants.max() * 1.15)
ax.spines[["top", "right"]].set_visible(False)

fig.tight_layout()
fig.savefig("figures/kras_variants.png", dpi=600)
fig.savefig("figures/kras_variants.pdf")
plt.show()