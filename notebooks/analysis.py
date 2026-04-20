# ---
# jupyter:
#   jupytext:
#     cell_metadata_filter: -all
#     formats: ipynb,py:percent
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.19.1
#   kernelspec:
#     display_name: Python 3
#     language: python
#     name: python3
# ---

# %%
"""IT Job Market Post-LLM — analysis notebook."""
import os
import sys
from pathlib import Path

_HERE = Path.cwd()
_ROOT = _HERE if (_HERE / "src").exists() else _HERE.parent
os.chdir(_ROOT)
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from datetime import date
import pandas as pd
from src.fetch_data import fetch_all, COUNTRIES
from src.sectors import SECTOR_MAP
from src.transform import prepare_country_panel
from src.plot import render_small_multiples

SNAPSHOT_DATE = "2026-04-19"
BASELINE = date(2022, 11, 30)

# %%
raw = fetch_all(SNAPSHOT_DATE)
for c, df in raw.items():
    print(c, df.shape, df["date"].min().date(), "→", df["date"].max().date())

# %%
panels = {
    country: prepare_country_panel(
        raw[country],
        SECTOR_MAP[country],
        baseline=BASELINE,
        window=28,
    )
    for country in COUNTRIES
}

# %%
for c, p in panels.items():
    latest = p.iloc[-1]
    print(
        f"{c}: software_dev={latest['software_dev']:+.1f}  "
        f"nursing={latest['nursing']:+.1f}  "
        f"retail={latest['retail']:+.1f}  "
        f"(as of {p.index.max().date()})"
    )

# %%
out_path = Path("outputs/linkedin_chart.png")
render_small_multiples(
    panels,
    out_path=out_path,
    title="Did LLMs Change IT Hiring? 4 Countries, 3 Sectors, 2020–2026",
    subtitle=(
        f"Indexed % change vs 2022-11-30 (ChatGPT launch). "
        f"Source: Indeed Hiring Lab. Snapshot {SNAPSHOT_DATE}."
    ),
)
print("Wrote", out_path)
