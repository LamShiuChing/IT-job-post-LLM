# %%
"""IT Job Market Post-LLM — analysis notebook."""
from datetime import date
from pathlib import Path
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
