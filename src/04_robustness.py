"""Robustness checks on the main sample."""
import pandas as pd
from common import WORK, TABLES, did

s = pd.read_pickle(WORK / "sample.pkl")
serious = (s.IPNGTDY2 >= 2) | (s.IPDISY2 >= 2)

SAMPLES = [
    ("Main sample (age 30-62)", s),
    ("Excluding women under 45 (childbirth stays)", s[~((s.SEX == 2) & (s.AGEY1X < 45))]),
    ("Age 45-62 only", s[s.AGEY1X >= 45]),
    ("Panels before COVID-19 (2016-2019)", s[s.src.isin(["h202", "h210", "h217"])]),
    ("Treated = 2+ nights or 2+ stays", s[(s.treat == 0) | serious]),
]
OUT = [("emp", "Employed"), ("wage", "Wage income ($1,000s)"), ("unins", "Uninsured all year"),
       ("pub", "Public coverage only")]

rows = []
for name, t in SAMPLES:
    for o, lab in OUT:
        _, r = did(t, o + "_pre", o + "_post")
        rows.append(dict(sample=name, outcome=lab, **r))
r = pd.DataFrame(rows)
r.round(4).to_csv(TABLES / "table5_robustness.csv", index=False)
print(r.pivot(index="sample", columns="outcome", values="estimate").round(3).to_string())
