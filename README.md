# Health Shocks, Employment and Health Insurance: Evidence from MEPS, 2016–2024

This project asks what happens to working-age adults after an unexpected health shock. It uses a
first hospital stay as the shock. It then follows changes in employment, earnings, health insurance,
cost-related barriers to care and medical spending. The goal is to see how much of the cost of
illness falls on workers and how much shifts to public programs such as Medicaid.

## Data

- Medical Expenditure Panel Survey (MEPS) Household Component, two-year longitudinal files for
  Panels 21–25, 27 and 28 (2016–2024). Each person is interviewed five times over two years.
- MEPS four-year longitudinal file for Panel 24 (2019–2022), used for a pre-trend check.

All files are public and free from AHRQ. See `data/README.md` for file names and links.

## Design

- **Sample:** adults aged 30–62 who were in the survey for both years (29,578 people).
- **Treated group:** no hospital stay in year 1 and a first stay in year 2 (1,555 people).
- **Comparison group:** no hospital stay in either year (28,023 people).
- **Method:** difference-in-differences on the change from year 1 to year 2. The model controls for
  age, sex, race and ethnicity, low income and panel. It uses MEPS longitudinal weights and
  robust standard errors.

This follows the approach of Dobkin, Finkelstein, Kluender and Notowidigdo (2018), who used
hospital admissions as a health shock.

## Main results

| Outcome (change after a first hospital stay) | Effect | 95% CI |
|---|---|---|
| Employed | −5.3 points | −7.5 to −3.1 |
| Wage income | −$2,700 a year | −$5,100 to −$400 |
| Public coverage only | +3.0 points | +1.6 to +4.4 |
| Uninsured all year | −2.3 points | −3.7 to −1.0 |
| Any private coverage | −0.7 points | −2.0 to +0.7 |
| Delayed or skipped care due to cost | −0.5 points | −2.8 to +1.7 |
| Out-of-pocket spending | +$700 | −$10 to +$1,400 |

![Effects of a first hospital stay](results/figures/figure1_effects_binary_outcomes.png)

![Employment before and after](results/figures/figure2_employment_before_after.png)

- A first hospital stay lowers employment and earnings.
- Public coverage rises and fewer people are uninsured for the whole year. Public programs absorb
  part of the shock.
- The employment drop is smaller for adults aged 50 and older (−2.6 vs −7.2 points).
- The results hold when childbirth stays are excluded, in ages 45–62 only, in the panels before
  COVID-19, and for longer or repeat stays.

## Limitations

- Hospital stays are not random. People who are hospitalized start with lower employment
  (69% vs 83%). The design compares changes, not levels, but people may already have been on a
  different path.
- The pre-trend check in the four-year Panel 24 file shows no clear prior difference in employment.
  It has only 87 treated people, so it has little power. Uninsurance was already falling slightly
  before the stay (p = 0.08).
- MEPS follows people for only two years, so long-run effects are not measured.
- Panel 26 (2021–2022) is not included.

## How to run

1. Download the eight Stata files listed in `data/README.md` and place the zip files in `data/raw/`.
2. Install the packages and run the pipeline.

```bash
pip install -r requirements.txt
cd src
python run_all.py
```

Tables are written to `results/tables/` and figures to `results/figures/`.

## Repository structure

```
data/raw/            MEPS zip files (not tracked; see data/README.md)
data/work/           intermediate files (created by the pipeline, not tracked)
src/                 analysis scripts, run in order by run_all.py
results/tables/      output tables (CSV)
results/figures/     output figures (PNG)
```

## Related project

[hospital-breach-resources](https://github.com/kutub-uddin-apu/hospital-breach-resources) links
HIPAA breach reports to hospital resources.

## Reference

Dobkin, C., Finkelstein, A., Kluender, R., & Notowidigdo, M. J. (2018). The economic consequences
of hospital admissions. *American Economic Review, 108*(2), 308–352.

## Author

Kutub Uddin Apu

## Acknowledgment

Analysis code was developed with the assistance of an AI tool (Claude, Anthropic). The author
reviewed the code and is responsible for the research question, interpretation and conclusions.
