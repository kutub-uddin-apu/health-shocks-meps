"""Main difference-in-differences estimates and heterogeneity."""
import numpy as np
import pandas as pd
from common import WORK, TABLES, CONTROLS, did

s = pd.read_pickle(WORK / "sample.pkl")

OUTCOMES = [
    ("emp", "Employed (round 1 to round 5)"),
    ("wage", "Wage income ($1,000s)"),
    ("miss", "Days of work missed due to illness or injury"),
    ("unins", "Uninsured all year"),
    ("priv", "Any private coverage"),
    ("pub", "Public coverage only"),
    ("cost", "Delayed or went without care due to cost"),
    ("exp", "Log total health spending"),
    ("oop", "Out-of-pocket spending ($1,000s)"),
]

rows = []
for o, lab in OUTCOMES:
    t = s.dropna(subset=[o + "_pre", o + "_post"])
    tr = t[t.treat == 1]
    pre_mean = np.average(tr[o + "_pre"], weights=tr.w)
    _, r = did(s, o + "_pre", o + "_post")
    rows.append(dict(outcome=lab, treated_mean_year1=pre_mean, **r))
main = pd.DataFrame(rows)
main.round(4).to_csv(TABLES / "table3_main_did.csv", index=False)
print(main.round(3).to_string(index=False))

het = []
for o, lab in OUTCOMES[:1] + OUTCOMES[3:6]:
    for g, glab in [("lowinc", "Below 200% of poverty"), ("age50", "Age 50 or older")]:
        f, _ = did(s, o + "_pre", o + "_post", rhs=f"treat*{g} + C(src) + {CONTROLS}", term="treat")
        k = f"treat:{g}"
        het.append(dict(outcome=lab, group=glab, effect_other=f.params["treat"],
                        effect_group=f.params["treat"] + f.params[k], difference=f.params[k], p_difference=f.pvalues[k]))
het = pd.DataFrame(het)
het.round(4).to_csv(TABLES / "table4_heterogeneity.csv", index=False)
print(het.round(3).to_string(index=False))
