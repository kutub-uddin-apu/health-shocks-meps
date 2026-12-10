"""Run the full pipeline in order."""
import runpy
from pathlib import Path

here = Path(__file__).resolve().parent
for script in ["01_extract.py", "02_build_sample.py", "03_main_models.py", "04_robustness.py",
               "05_pretrend_panel24.py", "06_figures.py"]:
    print(f"\n=== {script} ===")
    runpy.run_path(str(here / script), run_name="__main__")
