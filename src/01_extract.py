"""Read the needed variables from each MEPS longitudinal Stata file (zipped) into data/work."""
import re
import zipfile
import tempfile
from pathlib import Path
import pandas as pd
from common import RAW, WORK, PANELS, FOUR_YEAR

BASE = ["DUPERSID", "PANEL", "YEARIND", "LONGWT", "AGEY1X", "SEX", "RACETHX", "POVCATY1", "REGIONY1"]
PER_YEAR = ["INSCOVY", "UNINSY", "TOTEXPY", "TOTSLFY", "IPDISY", "IPNGTDY", "DDNWRKY"]


def read_zip(code, years):
    with tempfile.TemporaryDirectory() as tmp, zipfile.ZipFile(RAW / f"{code}dta.zip") as z:
        z.extractall(tmp)
        f = next(Path(tmp).rglob("*.dta"))
        names = list(pd.read_stata(f, iterator=True).variable_labels())
        want = list(BASE)
        for y in years:
            want += [f"{v}{y}" for v in PER_YEAR] + [f"WAGEPY{y}X"]
        want += [n for n in names if re.fullmatch(r"EMPST\d+", n)]
        want += [n for n in names if re.fullmatch(r"(DLAYCA|AFRDCA)\d", n)]
        want = [w for w in dict.fromkeys(want) if w in names]
        return pd.read_stata(f, columns=want, convert_categoricals=False)


for code in PANELS:
    d = read_zip(code, [1, 2])
    d.to_pickle(WORK / f"{code}.pkl")
    print(code, d.shape)

d = read_zip(FOUR_YEAR, [1, 2, 3, 4])
d.to_pickle(WORK / f"{FOUR_YEAR}.pkl")
print(FOUR_YEAR, d.shape)
