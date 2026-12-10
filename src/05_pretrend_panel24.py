"""Pre-trend (placebo) check with the four-year Panel 24 file (2019-2022).

Treated: no hospital stay in years 1-2, first stay in year 3. Comparison: no stay in years 1-3.
If treated people were already on a different path, their change from year 1 to year 2
(before the stay) would differ from the comparison group.
"""
import numpy as np
import pandas as pd
from common import WORK, TABLES, FOUR_YEAR, AGE_MIN, AGE_MAX, CONTROLS, employed, yes, did

d = pd.read_pickle(WORK / f"{FOUR_YEAR}.pkl")
d = d[(d.YEARIND == 1) & (d.LONGWT > 0) & d.AGEY1X.between(AGE_MIN, AGE_MAX)].copy()
ok = (d[["IPDISY1", "IPDISY2", "IPDISY3"]] >= 0).all(axis=1)
none12 = (d.IPDISY1 == 0) & (d.IPDISY2 == 0)
d["treat"] = np.select([ok & none12 & (d.IPDISY3 >= 1), ok & none12 & (d.IPDISY3 == 0)], [1.0, 0.0], np.nan)
d = d[d.treat.notna()].copy()
d["race"] = d.RACETHX
d["w"] = d.LONGWT / d.LONGWT.mean()

# Employment at round 1 (early year 1), round 5 (end of year 2) and round 7 (end of year 3)
d["e1"], d["e5"], d["e7"] = employed(d.EMPST1), employed(d.EMPST5), employed(d.EMPST7)
for y in (1, 2, 3):
    d[f"u{y}"] = yes(d[f"UNINSY{y}"])
    d[f"x{y}"] = np.log1p(d[f"TOTEXPY{y}"].clip(lower=0))

TESTS = [
    ("Employed", "Placebo: before the stay (year 1 to 2)", "e1", "e5"),
    ("Employed", "Actual: around the stay (year 2 to 3)", "e5", "e7"),
    ("Uninsured all year", "Placebo: before the stay (year 1 to 2)", "u1", "u2"),
    ("Uninsured all year", "Actual: around the stay (year 2 to 3)", "u2", "u3"),
    ("Log total health spending", "Placebo: before the stay (year 1 to 2)", "x1", "x2"),
    ("Log total health spending", "Actual: around the stay (year 2 to 3)", "x2", "x3"),
]
rows = []
for out, period, a, b in TESTS:
    _, r = did(d, a, b, rhs="treat + " + CONTROLS)
    rows.append(dict(outcome=out, period=period, **r))
r = pd.DataFrame(rows)
r.round(4).to_csv(TABLES / "table6_pretrend_panel24.csv", index=False)
print(r.round(3).to_string(index=False))
