"""Shared paths, file lists and helpers."""
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
WORK = ROOT / "data" / "work"
TABLES = ROOT / "results" / "tables"
FIGS = ROOT / "results" / "figures"
for p in (WORK, TABLES, FIGS):
    p.mkdir(parents=True, exist_ok=True)

# Two-year MEPS longitudinal files (panel: years covered)
PANELS = {
    "h202": "Panel 21 (2016-2017)",
    "h210": "Panel 22 (2017-2018)",
    "h217": "Panel 23 (2018-2019)",
    "h225": "Panel 24 (2019-2020)",
    "h234": "Panel 25 (2020-2021)",
    "h252": "Panel 27 (2022-2023)",
    "h257": "Panel 28 (2023-2024)",
}
# Four-year Panel 24 file, used for the pre-trend check
FOUR_YEAR = "h245"

AGE_MIN, AGE_MAX = 30, 62
CONTROLS = "AGEY1X + C(SEX) + C(race)"


def employed(x):
    """EMPST: 1-3 = employed or has a job; 4 = not employed; negative = missing."""
    return np.where(x < 0, np.nan, np.isin(x, [1, 2, 3]).astype(float))


def yes(x):
    """1 = yes, 2 = no, negative = missing."""
    return np.where(x < 0, np.nan, (x == 1).astype(float))


def did(t, pre, post, rhs="treat + C(src) + " + CONTROLS + " + lowinc", term="treat"):
    """First-difference DiD: change in outcome regressed on treatment, weighted, HC1 SEs."""
    t = t.dropna(subset=[pre, post]).copy()
    t["dy"] = t[post] - t[pre]
    f = smf.wls("dy ~ " + rhs, t, weights=t["w"]).fit(cov_type="HC1")
    ci = f.conf_int().loc[term]
    return f, dict(n=int(f.nobs), n_treated=int(t["treat"].sum()), estimate=f.params[term],
                   ci_low=ci[0], ci_high=ci[1], p=f.pvalues[term])
