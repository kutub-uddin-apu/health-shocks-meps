"""Pool the two-year panels, define the hospitalization shock and the outcomes."""
import numpy as np
import pandas as pd
from common import WORK, TABLES, PANELS, AGE_MIN, AGE_MAX, employed, yes

d = pd.concat([pd.read_pickle(WORK / f"{c}.pkl").assign(src=c) for c in PANELS], ignore_index=True)
n0 = len(d)
d = d[(d.YEARIND == 1) & (d.LONGWT > 0)]          # in the survey both years, positive weight
n1 = len(d)
d = d[d.AGEY1X.between(AGE_MIN, AGE_MAX)].copy()  # working-age adults
n2 = len(d)

# Treatment: no hospital discharge in year 1 and at least one in year 2.
# Comparison: no hospital discharge in either year.
ok = (d.IPDISY1 >= 0) & (d.IPDISY2 >= 0)
d["treat"] = np.select([ok & (d.IPDISY1 == 0) & (d.IPDISY2 >= 1), ok & (d.IPDISY1 == 0) & (d.IPDISY2 == 0)],
                       [1.0, 0.0], np.nan)
d = d[d.treat.notna()].copy()

d["race"] = d.RACETHX
d["lowinc"] = d.POVCATY1.isin([1, 2, 3]).astype(int)   # below 200% of the poverty line
d["age50"] = (d.AGEY1X >= 50).astype(int)
d["w"] = d.LONGWT / d.groupby("src").LONGWT.transform("sum")  # each panel gets equal total weight

# Outcomes: _pre = year 1 (or round 1/2), _post = year 2 (or round 4/5)
d["emp_pre"], d["emp_post"] = employed(d.EMPST1), employed(d.EMPST5)
d["unins_pre"], d["unins_post"] = yes(d.UNINSY1), yes(d.UNINSY2)
for y, s in [(1, "pre"), (2, "post")]:
    cov = d[f"INSCOVY{y}"]
    d[f"priv_{s}"] = np.where(cov < 0, np.nan, (cov == 1).astype(float))
    d[f"pub_{s}"] = np.where(cov < 0, np.nan, (cov == 2).astype(float))
    d[f"exp_{s}"] = np.log1p(d[f"TOTEXPY{y}"].clip(lower=0))
    d[f"oop_{s}"] = d[f"TOTSLFY{y}"].clip(lower=0) / 1000
    d[f"wage_{s}"] = d[f"WAGEPY{y}X"].clip(lower=0) / 1000
    col = f"DDNWRKY{y}"
    d[f"miss_{s}"] = d[col].where(d[col] >= 0) if col in d else np.nan


def cost_barrier(r):
    a, b = d.get(f"DLAYCA{r}"), d.get(f"AFRDCA{r}")
    if a is None or b is None:
        return np.nan
    return np.where((a < 0) & (b < 0), np.nan, ((a == 1) | (b == 1)).astype(float))


d["cost_pre"], d["cost_post"] = cost_barrier(2), cost_barrier(4)

d.to_pickle(WORK / "sample.pkl")
flow = pd.DataFrame([
    ("All persons in the seven two-year files", n0),
    ("In the survey both years with a positive longitudinal weight", n1),
    (f"Age {AGE_MIN}-{AGE_MAX} at the start", n2),
    ("Analysis sample (no stay in year 1, valid hospital counts)", len(d)),
    ("  Treated: first hospital stay in year 2", int(d.treat.sum())),
    ("  Comparison: no hospital stay in either year", int((d.treat == 0).sum())),
], columns=["step", "n"])
flow.to_csv(TABLES / "table1_sample_flow.csv", index=False)
by = d.groupby("src").treat.agg(["size", "sum"]).rename(columns={"size": "n", "sum": "treated"})
by.insert(0, "panel", [PANELS[c] for c in by.index])
by.to_csv(TABLES / "table2_sample_by_panel.csv")
print(flow.to_string(index=False)); print(by.to_string())
