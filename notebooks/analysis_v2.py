# ---
# jupyter:
#   jupytext:
#     formats: ipynb,py:percent
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.19.1
# ---

# %%
"""IT Job Market Post-LLM — v2 within-IT analysis notebook."""
import os
import sys
from pathlib import Path

_HERE = Path.cwd()
_ROOT = _HERE if (_HERE / "src").exists() else _HERE.parent
os.chdir(_ROOT)
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import json
from datetime import date
import pandas as pd

from src.fetch_data import COUNTRIES, fetch_all
from src.sectors import SECTOR_MAP, it_subsector_canonicals
from src.transform import prepare_country_panel, filter_variant, reshape_wide, rolling_smooth
from src.trend import pre_chatgpt_residual
from src.ai_share import probe_ai_share_dataset
from src.plot import render_it_subsector_multiples

SNAPSHOT_DATE = "2026-04-19"          # ADJUST if fetch_all expects a `date` object
BASELINE = date(2022, 11, 30)
LATEST_DATE = date(2026, 3, 27)
PROJECT_ROOT = Path.cwd()

# %%
raw_by_country = fetch_all(SNAPSHOT_DATE)
assert set(raw_by_country.keys()) == set(COUNTRIES)
for c, df in raw_by_country.items():
    print(c, df.shape)

# %% [markdown]
# ## Build rebased panels for the hero chart

# %%
panels: dict[str, pd.DataFrame] = {}
for cc in COUNTRIES:
    canonical_to_indeed = {k: SECTOR_MAP[cc][k] for k in it_subsector_canonicals()}
    panels[cc] = prepare_country_panel(
        raw_by_country[cc],
        canonical_to_indeed=canonical_to_indeed,
        baseline=BASELINE,
        window=28,
    )

# %% [markdown]
# ## Render hero chart

# %%
chart_path = PROJECT_ROOT / "outputs" / "linkedin_chart_v2.png"
render_it_subsector_multiples(
    panels,
    out_path=chart_path,
    title="Within IT: What Collapsed and What Didn't (2020–2026)",
    subtitle="Indeed Hiring Lab · Δ vs ChatGPT launch · snapshot 2026-04-19",
)
print(f"wrote {chart_path}")

# %% [markdown]
# ## Stat B — pre-ChatGPT residual per country (Software Dev, smoothed but NOT rebased)

# %%
residuals: dict[str, float] = {}
for cc in COUNTRIES:
    raw = raw_by_country[cc]
    swe_label = SECTOR_MAP[cc]["software_dev"]
    filtered = filter_variant(raw)
    filtered = filtered[filtered["display_name"] == swe_label]
    wide = reshape_wide(filtered)
    smooth = rolling_smooth(wide, window=28)
    swe_series = smooth[swe_label]
    residual = pre_chatgpt_residual(swe_series, target=LATEST_DATE)
    residuals[cc] = round(residual, 1)

print("Pre-ChatGPT trend residuals (index points):", residuals)

# %% [markdown]
# ## Stat D — AI jobs share probe

# %%
ai_share_df = probe_ai_share_dataset()
if ai_share_df is None:
    ai_share_summary = None
    print("AI-share dataset not available — stat D will be omitted.")
else:
    ai_share_summary = {
        "rows": int(len(ai_share_df)),
        "columns": list(ai_share_df.columns),
        "head": ai_share_df.head(3).astype(str).to_dict(orient="records"),
    }
    print(f"AI-share dataset found: {ai_share_summary['rows']} rows")

# %% [markdown]
# ## Dump stats for caption generation

# %%
stats_path = PROJECT_ROOT / "outputs" / "v2_stats.json"
stats_path.parent.mkdir(parents=True, exist_ok=True)
with stats_path.open("w", encoding="utf-8") as f:
    json.dump(
        {
            "snapshot_date": SNAPSHOT_DATE if isinstance(SNAPSHOT_DATE, str) else SNAPSHOT_DATE.isoformat(),
            "baseline_date": BASELINE.isoformat(),
            "latest_date": LATEST_DATE.isoformat(),
            "pre_chatgpt_residuals": residuals,
            "ai_share_summary": ai_share_summary,
        },
        f,
        indent=2,
    )
print(f"wrote {stats_path}")
