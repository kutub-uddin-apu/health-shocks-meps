"""Figures 1-2."""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import WORK, TABLES, FIGS

BLUE, GRAY = "#2f5d8a", "#9aa5b1"

# Figure 1: effects on binary outcomes, in percentage points
m = pd.read_csv(TABLES / "table3_main_did.csv")
keep = ["Employed (round 1 to round 5)", "Uninsured all year", "Any private coverage",
        "Public coverage only", "Delayed or went without care due to cost"]
labels = ["Employed", "Uninsured all year", "Any private coverage", "Public coverage only",
          "Delayed or skipped care\ndue to cost"]
m = m.set_index("outcome").loc[keep]
y = np.arange(len(m))[::-1]
fig, ax = plt.subplots(figsize=(6.2, 2.9), dpi=200)
ax.axvline(0, color=GRAY, lw=0.8)
ax.errorbar(m.estimate * 100, y, xerr=[(m.estimate - m.ci_low) * 100, (m.ci_high - m.estimate) * 100],
            fmt="o", color=BLUE, ms=4, capsize=3, lw=1)
for yi, v in zip(y, m.estimate * 100):
    ax.text(v, yi + 0.22, f"{v:+.1f}", ha="center", fontsize=7.5)
ax.set_yticks(y); ax.set_yticklabels(labels, fontsize=8)
ax.set_xlabel("Change after a first hospital stay vs comparison group (percentage points, 95% CI)", fontsize=8)
for s in ["top", "right"]:
    ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig(FIGS / "figure1_effects_binary_outcomes.png")

# Figure 2: weighted employment rate before and after, by group
s = pd.read_pickle(WORK / "sample.pkl").dropna(subset=["emp_pre", "emp_post"])
fig, ax = plt.subplots(figsize=(5.2, 2.9), dpi=200)
for g, col, lab in [(1, BLUE, "First hospital stay in year 2"), (0, GRAY, "No hospital stay")]:
    t = s[s.treat == g]
    v = [np.average(t.emp_pre, weights=t.w) * 100, np.average(t.emp_post, weights=t.w) * 100]
    ax.plot([0, 1], v, marker="o", color=col, lw=1.6, label=lab)
    for x, vv in zip([0, 1], v):
        ax.text(x + (0.04 if x else -0.04), vv, f"{vv:.1f}%", ha="left" if x else "right", va="center", fontsize=8)
ax.set_xticks([0, 1]); ax.set_xticklabels(["Start of year 1\n(round 1)", "End of year 2\n(round 5)"], fontsize=8)
ax.set_xlim(-0.4, 1.4); ax.set_ylabel("Employed (%)", fontsize=8)
ax.legend(frameon=False, fontsize=8, loc="lower left")
for sp in ["top", "right"]:
    ax.spines[sp].set_visible(False)
fig.tight_layout(); fig.savefig(FIGS / "figure2_employment_before_after.png")
print("figures saved")
