# Data

All data come from the Medical Expenditure Panel Survey (MEPS), Household Component, published by
the Agency for Healthcare Research and Quality (AHRQ). The files are public and free.

Download the Stata (`.dta`) version of each file and place the zip files in `data/raw/` with
these names.

| File | Panel | Years | Download |
|---|---|---|---|
| `h202dta.zip` | Panel 21 (HC-202) | 2016–2017 | https://meps.ahrq.gov/data_files/pufs/h202/h202dta.zip |
| `h210dta.zip` | Panel 22 (HC-210) | 2017–2018 | https://meps.ahrq.gov/data_files/pufs/h210/h210dta.zip |
| `h217dta.zip` | Panel 23 (HC-217) | 2018–2019 | https://meps.ahrq.gov/data_files/pufs/h217/h217dta.zip |
| `h225dta.zip` | Panel 24 (HC-225) | 2019–2020 | https://meps.ahrq.gov/data_files/pufs/h225/h225dta.zip |
| `h234dta.zip` | Panel 25 (HC-234) | 2020–2021 | https://meps.ahrq.gov/data_files/pufs/h234/h234dta.zip |
| `h252dta.zip` | Panel 27 (HC-252) | 2022–2023 | https://meps.ahrq.gov/data_files/pufs/h252/h252dta.zip |
| `h257dta.zip` | Panel 28 (HC-257) | 2023–2024 | https://meps.ahrq.gov/data_files/pufs/h257/h257dta.zip |
| `h245dta.zip` | Panel 24, four-year file (HC-245) | 2019–2022 | https://meps.ahrq.gov/data_files/pufs/h245/h245dta.zip |

Documentation for each file is on the MEPS website, for example
https://meps.ahrq.gov/mepsweb/data_stats/download_data/pufs/h202/h202doc.shtml

## Main variables

| Variable | Meaning |
|---|---|
| `IPDISY1`, `IPDISY2` | Number of hospital discharges in year 1 and year 2 |
| `IPNGTDY2` | Nights in hospital in year 2 |
| `EMPST1`, `EMPST5` | Employment status in round 1 and round 5 |
| `WAGEPY1X`, `WAGEPY2X` | Wage income |
| `DDNWRKY1`, `DDNWRKY2` | Days of work missed due to illness or injury |
| `UNINSY1`, `UNINSY2` | Uninsured all year |
| `INSCOVY1`, `INSCOVY2` | Coverage type (any private, public only, uninsured) |
| `DLAYCA2/4`, `AFRDCA2/4` | Delayed or could not afford care due to cost (rounds 2 and 4) |
| `TOTEXPY1/2`, `TOTSLFY1/2` | Total and out-of-pocket health spending |
| `LONGWT` | Longitudinal weight |
