"""Regenerate the vector and PNG validation figure from audited archived results."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
records = json.loads((ROOT / "audit" / "archived_audit_results.json").read_text())["k_selection"]
x = np.array([r["k"] for r in records])
y = lambda field: np.array([r[field] for r in records])
plt.rcParams.update({"font.family": "serif", "font.size": 9.5,
                     "axes.labelsize": 9.5, "xtick.labelsize": 8.5,
                     "ytick.labelsize": 8.5, "legend.fontsize": 7.9,
                     "pdf.fonttype": 42})
fig, ax = plt.subplots(2, 1, figsize=(5.25, 5.35), sharex=True)
ax[0].plot(x, y("adjusted_rand"), "-o", color="black", ms=3.8, label="Adjusted Rand index")
ax[0].plot(x, y("silhouette"), "--s", color=".45", ms=3.8, label="Silhouette")
ax[0].set(ylabel="Validation score", ylim=(-.02, 1.14))
ax[0].legend(loc="lower center", bbox_to_anchor=(.5, 1.025), ncol=2, frameon=False)
ax[0].annotate("K=6", (6, 1), xytext=(5, -14), textcoords="offset points", fontsize=8)
ax[0].grid(alpha=.12)
ax[1].plot(x, y("simple_dispersion"), "-o", color="black", ms=3.8, label="Simple mean")
ax[1].plot(x, y("weighted_dispersion"), "--s", color=".43", ms=3.8, label="Weighted mean")
ax[1].plot(x, y("max_dispersion"), ":^", color=".68", ms=3.8, label="Maximum")
ax[1].axhline(20, ls="-.", color="black", lw=.8, label="20% threshold")
ax[1].set(ylabel="Dispersion (%)", xlabel="Number of groups K", ylim=(14, 29.8))
ax[1].set_xticks(x)
ax[1].legend(loc="lower center", bbox_to_anchor=(.5, 1.02), ncol=2, frameon=False)
ax[1].grid(alpha=.12)
fig.subplots_adjust(top=.88, bottom=.10, left=.15, right=.98, hspace=.77)
fig.savefig(ROOT / "figures" / "audit_k_comparison.pdf")
fig.savefig(ROOT / "figures" / "audit_k_comparison.png", dpi=220)
plt.close(fig)
