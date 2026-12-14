import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

fig, ax = plt.subplots(figsize=(8, 6))
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.axis("off")

def box(x, y, w, h, text, color):
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.02,rounding_size=0.15",
        facecolor=color,
        edgecolor="#526477",
        linewidth=1.2
    )
    ax.add_patch(patch)
    ax.text(x+w/2, y+h/2, text,
            ha="center", va="center", fontsize=10)

def arrow(x1, y1, x2, y2):
    ax.annotate(
        "", xy=(x2, y2), xytext=(x1, y1),
        arrowprops=dict(
            arrowstyle="->", color="#526477",
            lw=1.3, shrinkA=0, shrinkB=0
        )
    )

blue = "#E1EAF4"
red = "#F5E2E5"

main = [
    "TCGA colorectal cancer cohort\n594 samples",
    "Mutation-profiled cohort\n534 patients",
    "Overall survival cohort\n530 patients | 110 deaths",
    "Multivariable Cox cohort\n518 patients | 105 deaths"
]

excluded = [
    "Not mutation-profiled\n60 samples excluded",
    "Missing survival information\n4 patients excluded",
    "Incomplete clinical covariates\n12 patients excluded"
]

ys = [8.2, 5.8, 3.4, 1.0]

for y, text in zip(ys, main):
    box(0.3, y, 4.3, 1.2, text, blue)

for i, text in enumerate(excluded):
    mid = (ys[i] + ys[i+1] + 1.2) / 2

    box(5.3, mid-0.6, 4.4, 1.2, text, red)

    arrow(2.45, ys[i], 2.45, ys[i+1]+1.2)
    arrow(2.45, mid, 5.3, mid)

fig.tight_layout(pad=0.3)
fig.savefig("figures/cohort_flow.pdf", bbox_inches="tight")
fig.savefig("figures/cohort_flow.png", dpi=600,
            bbox_inches="tight")
plt.show()