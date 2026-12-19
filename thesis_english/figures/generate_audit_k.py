"""Regenerate the model-selection figure from the archived-data audit output.

This script reads the project-level audit CSV and produces the PDF
illustration used in Chapter 6. It does not refit the clustering model.
For reproducibility, run src/stage04_audit.py from the repository root first.
"""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BOOK = Path(__file__).resolve().parents[1]
ROOT = BOOK.parent
SOURCE = ROOT / "outputs" / "audit" / "tables" / "k_selection.csv"
if not SOURCE.is_file():
    raise SystemExit(
        f"Missing {SOURCE}. From the repository root run: python src/stage04_audit.py"
    )
data = pd.read_csv(SOURCE).sort_values("K")
k = data["K"].to_numpy()
plt.rcParams.update({
    "font.family": "serif", "font.size": 9.5,
    "axes.labelsize": 9.5, "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5, "legend.fontsize": 7.9,
    "pdf.fonttype": 42
})
fig, axes = plt.subplots(2, 1, figsize=(5.25, 5.35), sharex=True)
axes[0].plot(k, data["adjusted_Rand_index"], "-o", color="black",
             ms=3.8, label="Adjusted Rand index")
axes[0].plot(k, data["silhouette"], "--s", color=".45",
             ms=3.8, label="Silhouette")
axes[0].set(ylabel="Validation score", ylim=(-.02, 1.14))
axes[0].legend(loc="lower center", bbox_to_anchor=(.5, 1.025),
               ncol=2, frameon=False)
axes[0].annotate("K=6", (6, 1), xytext=(5, -14),
                 textcoords="offset points", fontsize=8)
axes[0].grid(alpha=.12)
axes[1].plot(k, data["simple_dispersion"], "-o",
             color="black", ms=3.8, label="Simple mean")
axes[1].plot(k, data["weighted_dispersion"], "--s",
             color=".43", ms=3.8, label="Weighted mean")
axes[1].plot(k, data["maximum_dispersion"], ":^",
             color=".68", ms=3.8, label="Maximum")
axes[1].axhline(20, ls="-.", color="black", lw=.8,
                label="20% threshold")
axes[1].set(ylabel="Dispersion (%)",
            xlabel="Number of groups K", ylim=(14, 29.8))
axes[1].set_xticks(k)
axes[1].legend(loc="lower center", bbox_to_anchor=(.5, 1.02),
               ncol=2, frameon=False)
axes[1].grid(alpha=.12)
fig.subplots_adjust(top=.88, bottom=.10, left=.15, right=.98, hspace=.77)
out = BOOK / "figures" / "audit_k_comparison.pdf"
fig.savefig(out)
plt.close(fig)
print(f"Regenerated {out}")
