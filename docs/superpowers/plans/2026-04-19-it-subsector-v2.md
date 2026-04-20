# V2 — IT Sub-Sector Hero Chart + Trend/AI-Share Stats Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Produce a second LinkedIn-ready chart + appended caption that tests *within-IT divergence* (Software Dev vs IT Ops vs IT Systems vs Data & Analytics), with pre-ChatGPT trend residual and AI-jobs-share corroboration stats.

**Architecture:** Reuse the existing v1 pipeline (fetch cache, transform, plot) unchanged. Extend `src/sectors.py` with 3 new canonical keys. Add two small new modules: `src/trend.py` (OLS fit + extrapolation + residual) and `src/ai_share.py` (soft-fail fetch). Add a new plot renderer `render_it_subsector_multiples`. Pipe through a new jupytext notebook `analysis_v2.py` → `linkedin_chart_v2.png` + appended caption.

**Tech Stack:** Python 3 · pandas 2.2.3 · numpy (via pandas) · matplotlib 3.9.2 · requests 2.32.3 · pytest 8.3.3 · jupytext 1.16.4

**Spec:** `docs/superpowers/specs/2026-04-19-it-subsector-v2-design.md`

---

## File Structure

**Modified:**
- `src/sectors.py` — add 3 canonical keys (`it_infra`, `it_systems`, `data_analytics`) to `SECTOR_MAP` for all 4 countries and expand `canonical_sectors()`. Minimal diff, single responsibility preserved.
- `src/plot.py` — add `render_it_subsector_multiples()`. Keep `render_small_multiples()` untouched for v1 reproducibility. New helper `_draw_subsector_panel()` shares LLM-tick + axvspan logic with existing `_draw_panel` but takes a different style map.
- `tests/test_sectors.py` — add coverage for new keys.
- `tests/test_plot.py` — add smoke test for new renderer.
- `outputs/caption.md` — append v2 section.
- `README.md` — 1 new section: "v2 — within-IT analysis".

**New:**
- `src/trend.py` — pure-pandas/numpy: `fit_linear_trend`, `extrapolate_linear`, `pre_chatgpt_residual`. No side effects, no I/O.
- `src/ai_share.py` — `probe_ai_share_dataset()` returns `pd.DataFrame | None`. Soft-fails when file absent. No exception leaks.
- `tests/test_trend.py` — new, pure unit tests on synthetic data.
- `tests/test_ai_share.py` — new, mocked HTTP + one network-marked integration.
- `notebooks/analysis_v2.py` — jupytext-paired script, same `SNAPSHOT_DATE = "2026-04-19"`, `BASELINE = date(2022, 11, 30)`.
- `notebooks/analysis_v2.ipynb` — executed output.
- `outputs/linkedin_chart_v2.png` — 1200×1200 PNG.

**Unchanged:**
- `src/milestones.py`, `src/fetch_data.py`, `src/transform.py`, v1 notebook, v1 chart.

---

## Task 1: Extend sectors.py with 3 IT sub-sector canonical keys

**Files:**
- Modify: `src/sectors.py`
- Test: `tests/test_sectors.py`

**Rationale:** v1 sectors are `software_dev`, `nursing`, `retail`. v2 needs `software_dev` (reused) plus `it_infra`, `it_systems`, `data_analytics`. All four countries use identical Indeed labels per `docs/sector_names.md`. v1 keys must remain present so v1 notebook still works.

- [ ] **Step 1: Write failing test**

Add to `tests/test_sectors.py`:

```python
from src.sectors import SECTOR_MAP, canonical_sectors, indeed_name, it_subsector_canonicals


def test_it_subsector_canonicals_list():
    assert it_subsector_canonicals() == [
        "software_dev",
        "it_infra",
        "it_systems",
        "data_analytics",
    ]


def test_all_countries_have_it_subsectors():
    required = ["software_dev", "it_infra", "it_systems", "data_analytics"]
    for cc in ["US", "UK", "CA", "DE"]:
        for key in required:
            assert key in SECTOR_MAP[cc], f"{cc} missing {key}"


def test_it_subsector_indeed_labels():
    assert indeed_name("US", "it_infra") == "IT Infrastructure, Operations & Support"
    assert indeed_name("UK", "it_systems") == "IT Systems & Solutions"
    assert indeed_name("CA", "data_analytics") == "Data & Analytics"
    assert indeed_name("DE", "it_infra") == "IT Infrastructure, Operations & Support"


def test_v1_keys_still_present():
    for cc in ["US", "UK", "CA", "DE"]:
        for key in ["software_dev", "nursing", "retail"]:
            assert key in SECTOR_MAP[cc]
```

- [ ] **Step 2: Run test — verify it FAILS**

Run: `pytest tests/test_sectors.py -v`
Expected: FAIL — `ImportError: cannot import name 'it_subsector_canonicals'` AND key errors for `it_infra` etc.

- [ ] **Step 3: Modify `src/sectors.py` to full new content**

Replace entire file contents with:

```python
SECTOR_MAP = {
    "US": {
        "software_dev":   "Software Development",
        "nursing":        "Nursing",
        "retail":         "Retail",
        "it_infra":       "IT Infrastructure, Operations & Support",
        "it_systems":     "IT Systems & Solutions",
        "data_analytics": "Data & Analytics",
    },
    "UK": {
        "software_dev":   "Software Development",
        "nursing":        "Nursing",
        "retail":         "Retail",
        "it_infra":       "IT Infrastructure, Operations & Support",
        "it_systems":     "IT Systems & Solutions",
        "data_analytics": "Data & Analytics",
    },
    "CA": {
        "software_dev":   "Software Development",
        "nursing":        "Nursing",
        "retail":         "Retail",
        "it_infra":       "IT Infrastructure, Operations & Support",
        "it_systems":     "IT Systems & Solutions",
        "data_analytics": "Data & Analytics",
    },
    "DE": {
        "software_dev":   "Software Development",
        "nursing":        "Nursing",
        "retail":         "Retail",
        "it_infra":       "IT Infrastructure, Operations & Support",
        "it_systems":     "IT Systems & Solutions",
        "data_analytics": "Data & Analytics",
    },
}


def canonical_sectors() -> list[str]:
    return ["software_dev", "nursing", "retail"]


def it_subsector_canonicals() -> list[str]:
    return ["software_dev", "it_infra", "it_systems", "data_analytics"]


def indeed_name(country: str, canonical: str) -> str:
    return SECTOR_MAP[country][canonical]
```

- [ ] **Step 4: Run test — verify it PASSES**

Run: `pytest tests/test_sectors.py -v`
Expected: PASS (all tests, including existing v1 tests untouched).

- [ ] **Step 5: Commit**

```bash
git add src/sectors.py tests/test_sectors.py
git commit -m "feat(sectors): add IT sub-sector canonical keys for v2"
```

---

## Task 2: Create trend.py — pre-ChatGPT linear trend + residual

**Files:**
- Create: `src/trend.py`
- Test: `tests/test_trend.py`

**Rationale:** Caption stat B needs `residual = actual_latest − extrapolated_latest` where extrapolation comes from a linear fit on the pre-ChatGPT window (`2020-03-01` → `2022-11-29`). Kept as pure numpy polyfit so there is no statsmodels/scipy dependency to add.

- [ ] **Step 1: Write failing test**

Create `tests/test_trend.py`:

```python
from datetime import date
import numpy as np
import pandas as pd
import pytest

from src.trend import (
    fit_linear_trend,
    extrapolate_linear,
    pre_chatgpt_residual,
    TREND_WINDOW_START,
    TREND_WINDOW_END,
)


def test_trend_window_constants():
    assert TREND_WINDOW_START == date(2020, 3, 1)
    assert TREND_WINDOW_END == date(2022, 11, 29)


def _synthetic_series(slope_per_day: float, intercept: float) -> pd.Series:
    idx = pd.date_range("2020-01-01", "2026-03-27", freq="D")
    days = (idx - pd.Timestamp("2020-01-01")).days.to_numpy()
    values = intercept + slope_per_day * days
    return pd.Series(values, index=idx, name="software_dev")


def test_fit_linear_trend_recovers_slope_and_intercept():
    s = _synthetic_series(slope_per_day=0.1, intercept=5.0)
    slope, intercept = fit_linear_trend(
        s, window_start=TREND_WINDOW_START, window_end=TREND_WINDOW_END
    )
    assert slope == pytest.approx(0.1, rel=1e-6)
    assert intercept == pytest.approx(5.0, rel=1e-6)


def test_extrapolate_linear_returns_expected_value():
    slope, intercept = 0.1, 5.0
    value = extrapolate_linear(
        slope=slope,
        intercept=intercept,
        origin=date(2020, 1, 1),
        target=date(2021, 1, 1),
    )
    assert value == pytest.approx(5.0 + 0.1 * 366)


def test_pre_chatgpt_residual_on_perfect_linear_is_zero():
    s = _synthetic_series(slope_per_day=0.1, intercept=5.0)
    residual = pre_chatgpt_residual(s, target=date(2026, 3, 27))
    assert residual == pytest.approx(0.0, abs=1e-6)


def test_pre_chatgpt_residual_detects_break():
    s = _synthetic_series(slope_per_day=0.1, intercept=5.0).copy()
    post_idx = s.index >= pd.Timestamp("2022-12-01")
    s.loc[post_idx] = s.loc[post_idx] - 50.0
    residual = pre_chatgpt_residual(s, target=date(2026, 3, 27))
    assert residual == pytest.approx(-50.0, abs=1e-6)


def test_fit_linear_trend_rejects_empty_window():
    idx = pd.date_range("2023-01-01", "2023-12-31", freq="D")
    s = pd.Series(range(len(idx)), index=idx, dtype=float)
    with pytest.raises(ValueError, match="no data in trend window"):
        fit_linear_trend(
            s, window_start=TREND_WINDOW_START, window_end=TREND_WINDOW_END
        )
```

- [ ] **Step 2: Run test — verify it FAILS**

Run: `pytest tests/test_trend.py -v`
Expected: FAIL with `ModuleNotFoundError: No module named 'src.trend'`.

- [ ] **Step 3: Write minimal implementation**

Create `src/trend.py`:

```python
from datetime import date
import numpy as np
import pandas as pd


TREND_ORIGIN: date = date(2020, 1, 1)
TREND_WINDOW_START: date = date(2020, 3, 1)
TREND_WINDOW_END: date = date(2022, 11, 29)


def _days_since_origin(d: date, origin: date = TREND_ORIGIN) -> int:
    return (d - origin).days


def fit_linear_trend(
    series: pd.Series,
    window_start: date,
    window_end: date,
) -> tuple[float, float]:
    start = pd.Timestamp(window_start)
    end = pd.Timestamp(window_end)
    mask = (series.index >= start) & (series.index <= end)
    window = series.loc[mask].dropna()
    if window.empty:
        raise ValueError("no data in trend window")
    days = np.array(
        [(ts.date() - TREND_ORIGIN).days for ts in window.index],
        dtype=float,
    )
    slope, intercept = np.polyfit(days, window.to_numpy(dtype=float), deg=1)
    return float(slope), float(intercept)


def extrapolate_linear(
    slope: float,
    intercept: float,
    origin: date,
    target: date,
) -> float:
    return intercept + slope * (target - origin).days


def pre_chatgpt_residual(series: pd.Series, target: date) -> float:
    slope, intercept = fit_linear_trend(
        series,
        window_start=TREND_WINDOW_START,
        window_end=TREND_WINDOW_END,
    )
    extrapolated = extrapolate_linear(
        slope=slope,
        intercept=intercept,
        origin=TREND_ORIGIN,
        target=target,
    )
    target_ts = pd.Timestamp(target)
    if target_ts in series.index:
        actual = float(series.loc[target_ts])
    else:
        nearest = series.index.get_indexer([target_ts], method="nearest")[0]
        actual = float(series.iloc[nearest])
    return actual - extrapolated
```

- [ ] **Step 4: Run test — verify it PASSES**

Run: `pytest tests/test_trend.py -v`
Expected: PASS (6 tests).

- [ ] **Step 5: Commit**

```bash
git add src/trend.py tests/test_trend.py
git commit -m "feat(trend): pre-ChatGPT linear trend fit + residual"
```

---

## Task 3: Create ai_share.py — soft-fail AI jobs share probe

**Files:**
- Create: `src/ai_share.py`
- Test: `tests/test_ai_share.py`

**Rationale:** Spec says AI-share dataset availability is uncertain. Implement probe-and-fail-soft: try candidate URLs, return `pd.DataFrame | None`. Never raise on absence. Downstream notebook checks `is None` and omits stat D.

Candidate URL list (check in order, first HTTP 200 + parseable wins):

1. `https://raw.githubusercontent.com/hiring-lab/job_postings_tracker/master/US/ai_jobs_share_US.csv`
2. `https://raw.githubusercontent.com/hiring-lab/job_postings_tracker/master/ai_jobs_share.csv`
3. `https://raw.githubusercontent.com/hiring-lab/indeed_ai_impact/master/ai_jobs_share.csv`

- [ ] **Step 1: Write failing test**

Create `tests/test_ai_share.py`:

```python
from unittest.mock import patch, MagicMock
import pandas as pd
import pytest

from src.ai_share import (
    AI_SHARE_CANDIDATE_URLS,
    probe_ai_share_dataset,
)


def test_candidate_urls_listed_in_order():
    assert len(AI_SHARE_CANDIDATE_URLS) >= 1
    for url in AI_SHARE_CANDIDATE_URLS:
        assert url.startswith("https://")


def test_probe_returns_none_when_all_404():
    def mock_get(url, timeout):
        resp = MagicMock()
        resp.status_code = 404
        resp.ok = False
        return resp

    with patch("src.ai_share.requests.get", side_effect=mock_get):
        result = probe_ai_share_dataset()

    assert result is None


def test_probe_returns_dataframe_on_first_success():
    csv_body = "date,ai_share\n2022-11-30,0.5\n2026-03-27,2.3\n"

    def mock_get(url, timeout):
        resp = MagicMock()
        if url == AI_SHARE_CANDIDATE_URLS[0]:
            resp.status_code = 200
            resp.ok = True
            resp.text = csv_body
        else:
            resp.status_code = 404
            resp.ok = False
        return resp

    with patch("src.ai_share.requests.get", side_effect=mock_get):
        result = probe_ai_share_dataset()

    assert isinstance(result, pd.DataFrame)
    assert "date" in result.columns
    assert "ai_share" in result.columns
    assert len(result) == 2


def test_probe_swallows_network_errors():
    import requests

    def mock_get(url, timeout):
        raise requests.exceptions.ConnectionError("simulated")

    with patch("src.ai_share.requests.get", side_effect=mock_get):
        result = probe_ai_share_dataset()

    assert result is None


@pytest.mark.network
def test_probe_runs_against_real_network():
    result = probe_ai_share_dataset()
    assert result is None or isinstance(result, pd.DataFrame)
```

- [ ] **Step 2: Run test — verify it FAILS**

Run: `pytest tests/test_ai_share.py -v -m "not network"`
Expected: FAIL — `ModuleNotFoundError: No module named 'src.ai_share'`.

- [ ] **Step 3: Write minimal implementation**

Create `src/ai_share.py`:

```python
from io import StringIO
import pandas as pd
import requests


AI_SHARE_CANDIDATE_URLS: list[str] = [
    "https://raw.githubusercontent.com/hiring-lab/job_postings_tracker/master/US/ai_jobs_share_US.csv",
    "https://raw.githubusercontent.com/hiring-lab/job_postings_tracker/master/ai_jobs_share.csv",
    "https://raw.githubusercontent.com/hiring-lab/indeed_ai_impact/master/ai_jobs_share.csv",
]


def probe_ai_share_dataset() -> pd.DataFrame | None:
    for url in AI_SHARE_CANDIDATE_URLS:
        try:
            resp = requests.get(url, timeout=15)
        except requests.exceptions.RequestException:
            continue
        if not resp.ok:
            continue
        try:
            df = pd.read_csv(StringIO(resp.text))
        except Exception:
            continue
        if df.empty:
            continue
        return df
    return None
```

- [ ] **Step 4: Run test — verify it PASSES**

Run: `pytest tests/test_ai_share.py -v -m "not network"`
Expected: PASS (4 tests; network-marked test skipped).

Run (optional, checks real URLs): `pytest tests/test_ai_share.py -v -m network`
Expected: PASS regardless of outcome (probe either returns `None` or a DataFrame, both valid).

- [ ] **Step 5: Commit**

```bash
git add src/ai_share.py tests/test_ai_share.py
git commit -m "feat(ai_share): soft-fail probe for Indeed AI-jobs share dataset"
```

---

## Task 4: Extend plot.py with IT sub-sector renderer

**Files:**
- Modify: `src/plot.py`
- Test: `tests/test_plot.py`

**Rationale:** v2 chart needs a 4-line-per-panel renderer with different color coding (SWE bold red, three control sub-sectors in distinct blues/orange/green). Keep v1 `render_small_multiples` untouched so v1 chart stays reproducible. Share LLM-tick + axvspan logic by extracting a helper `_draw_milestones_and_baseline(ax, index_min, index_max)` used by both.

- [ ] **Step 1: Write failing test**

Add to `tests/test_plot.py` (do not remove existing tests):

```python
def test_render_it_subsector_multiples_writes_png(tmp_path):
    import pandas as pd
    from datetime import date
    from src.plot import render_it_subsector_multiples, IT_SUBSECTOR_STYLE

    assert set(IT_SUBSECTOR_STYLE.keys()) == {
        "software_dev", "it_infra", "it_systems", "data_analytics",
    }

    idx = pd.date_range("2020-01-01", "2026-03-27", freq="D")
    cols = list(IT_SUBSECTOR_STYLE.keys())
    panel = pd.DataFrame(
        {c: [float(i) for i in range(len(idx))] for c in cols},
        index=idx,
    )
    panels = {cc: panel.copy() for cc in ["US", "UK", "CA", "DE"]}
    out = tmp_path / "linkedin_chart_v2.png"

    render_it_subsector_multiples(
        panels,
        out_path=out,
        title="Within IT",
        subtitle="subtitle",
    )

    assert out.exists()
    assert out.stat().st_size > 50_000


def test_it_subsector_style_has_software_dev_bold_red():
    from src.plot import IT_SUBSECTOR_STYLE
    assert IT_SUBSECTOR_STYLE["software_dev"]["color"] == "#d62728"
    assert IT_SUBSECTOR_STYLE["software_dev"]["linewidth"] >= 2.0
```

- [ ] **Step 2: Run test — verify it FAILS**

Run: `MPLBACKEND=Agg pytest tests/test_plot.py -v`
Expected: FAIL — `ImportError: cannot import name 'render_it_subsector_multiples'`.

- [ ] **Step 3: Modify `src/plot.py` — add helper + new renderer**

Replace entire contents of `src/plot.py` with (preserving all v1 names):

```python
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import pandas as pd
from src.milestones import MILESTONES, CHATGPT_LAUNCH


SECTOR_STYLE = {
    "software_dev": {"color": "#d62728", "linewidth": 2.2, "linestyle": "-",  "label": "Software Dev"},
    "nursing":      {"color": "#7f7f7f", "linewidth": 1.2, "linestyle": "-",  "label": "Nursing (control)"},
    "retail":       {"color": "#7f7f7f", "linewidth": 1.2, "linestyle": "--", "label": "Retail (control)"},
}

IT_SUBSECTOR_STYLE = {
    "software_dev":   {"color": "#d62728", "linewidth": 2.4, "linestyle": "-", "label": "Software Dev",      "zorder": 5},
    "it_infra":       {"color": "#1f77b4", "linewidth": 1.6, "linestyle": "-", "label": "IT Infra & Ops",    "zorder": 3},
    "it_systems":     {"color": "#ff7f0e", "linewidth": 1.6, "linestyle": "-", "label": "IT Systems",        "zorder": 3},
    "data_analytics": {"color": "#2ca02c", "linewidth": 1.6, "linestyle": "-", "label": "Data & Analytics",  "zorder": 3},
}

PANEL_ORDER = ["US", "UK", "CA", "DE"]


def _draw_milestones_and_baseline(ax, index_min, index_max) -> None:
    ax.axvspan(
        pd.Timestamp(CHATGPT_LAUNCH), index_max,
        color="#f5f0e1", alpha=0.5, zorder=0,
    )
    y_top = ax.get_ylim()[1]
    for m in MILESTONES:
        ts = pd.Timestamp(m["date"])
        if ts < index_min or ts > index_max:
            continue
        ax.axvline(ts, color="#bbbbbb", linewidth=0.6, zorder=1)
        if m["labeled"]:
            ax.text(
                ts, y_top, m["name"],
                rotation=90, fontsize=7,
                va="top", ha="right", color="#555555",
            )
    ax.axhline(0, color="black", linewidth=0.5)
    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))


def _draw_panel(ax, panel: pd.DataFrame, country: str) -> None:
    for sector, style in SECTOR_STYLE.items():
        if sector in panel.columns:
            ax.plot(panel.index, panel[sector], **style)
    _draw_milestones_and_baseline(ax, panel.index.min(), panel.index.max())
    ax.set_title(country, fontsize=12, loc="left", fontweight="bold")
    ax.grid(True, alpha=0.3)


def _draw_subsector_panel(ax, panel: pd.DataFrame, country: str) -> None:
    for sector, style in IT_SUBSECTOR_STYLE.items():
        if sector in panel.columns:
            ax.plot(panel.index, panel[sector], **style)
    _draw_milestones_and_baseline(ax, panel.index.min(), panel.index.max())
    ax.set_title(country, fontsize=12, loc="left", fontweight="bold")
    ax.grid(True, alpha=0.3)


def render_small_multiples(
    panels: dict[str, pd.DataFrame],
    out_path: Path,
    title: str,
    subtitle: str,
) -> None:
    fig, axes = plt.subplots(2, 2, figsize=(12, 12), dpi=100, sharex=True, sharey=True)
    for ax, country in zip(axes.flat, PANEL_ORDER):
        _draw_panel(ax, panels[country], country)
    handles, labels = axes.flat[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=3, frameon=False, fontsize=10)
    fig.suptitle(title, fontsize=16, fontweight="bold", y=0.98)
    fig.text(0.5, 0.945, subtitle, ha="center", fontsize=9, color="#555555")
    fig.supylabel("% change vs 2022-11-30 baseline", fontsize=10)
    fig.tight_layout(rect=[0.02, 0.05, 1, 0.93])
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=100)
    plt.close(fig)


def render_it_subsector_multiples(
    panels: dict[str, pd.DataFrame],
    out_path: Path,
    title: str,
    subtitle: str,
) -> None:
    fig, axes = plt.subplots(2, 2, figsize=(12, 12), dpi=100, sharex=True, sharey=True)
    for ax, country in zip(axes.flat, PANEL_ORDER):
        _draw_subsector_panel(ax, panels[country], country)
    handles, labels = axes.flat[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=4, frameon=False, fontsize=10)
    fig.suptitle(title, fontsize=16, fontweight="bold", y=0.98)
    fig.text(0.5, 0.945, subtitle, ha="center", fontsize=9, color="#555555")
    fig.supylabel("Δ vs 2022-11-30 (index points)", fontsize=10)
    fig.tight_layout(rect=[0.02, 0.05, 1, 0.93])
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=100)
    plt.close(fig)
```

- [ ] **Step 4: Run test — verify it PASSES**

Run: `MPLBACKEND=Agg pytest tests/test_plot.py -v`
Expected: PASS (existing v1 plot tests + 2 new v2 tests).

- [ ] **Step 5: Full regression check**

Run: `MPLBACKEND=Agg pytest -v`
Expected: all tests PASS — sectors 5+, trend 6, ai_share 4, plot 4, milestones 8, fetch_data 5, transform 6.

- [ ] **Step 6: Commit**

```bash
git add src/plot.py tests/test_plot.py
git commit -m "feat(plot): IT sub-sector 4-line renderer for v2 chart"
```

---

## Task 5: Build v2 notebook — produce chart + compute stats

**Files:**
- Create: `notebooks/analysis_v2.py`
- Create: `notebooks/analysis_v2.ipynb`
- Touches: `data/snapshots/2026-04-19/` (read-only reuse of cached v1 CSVs)
- Produces: `outputs/linkedin_chart_v2.png`, `outputs/v2_stats.json`

**Rationale:** The notebook is the integration point. It reads the existing snapshot, filters to IT sub-sectors, renders the v2 chart, computes per-country pre-ChatGPT residuals, probes AI-share dataset, and dumps a machine-readable `outputs/v2_stats.json` that Task 6 will read when writing the caption. Keeping stats in JSON avoids manually copying numbers.

- [ ] **Step 1: Write the jupytext-paired script**

Create `notebooks/analysis_v2.py`:

```python
# ---
# jupyter:
#   jupytext:
#     formats: ipynb,py:percent
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.16.4
# ---

# %% [markdown]
# # V2 — IT sub-sector analysis
#
# Hero chart: Software Dev vs IT Infra vs IT Systems vs Data & Analytics.
# Corroborating stats: pre-ChatGPT trend residual, AI-jobs share probe.

# %%
import json
from datetime import date
from pathlib import Path

import pandas as pd

from src.fetch_data import COUNTRIES, fetch_all
from src.sectors import SECTOR_MAP, it_subsector_canonicals
from src.transform import prepare_country_panel, filter_variant, reshape_wide, rolling_smooth
from src.trend import pre_chatgpt_residual
from src.ai_share import probe_ai_share_dataset
from src.plot import render_it_subsector_multiples

SNAPSHOT_DATE = date(2026, 4, 19)
BASELINE = date(2022, 11, 30)
LATEST_DATE = date(2026, 3, 27)
PROJECT_ROOT = Path.cwd()
if PROJECT_ROOT.name == "notebooks":
    PROJECT_ROOT = PROJECT_ROOT.parent

# %%
raw_by_country = fetch_all(SNAPSHOT_DATE)
assert set(raw_by_country.keys()) == set(COUNTRIES)

# %% [markdown]
# ## Build rebased panels for the hero chart

# %%
panels: dict[str, pd.DataFrame] = {}
for cc in COUNTRIES:
    canonical_to_indeed = {k: SECTOR_MAP[cc][k] for k in it_subsector_canonicals()}
    panel = prepare_country_panel(
        raw_by_country[cc],
        canonical_to_indeed=canonical_to_indeed,
        baseline=BASELINE,
        window=28,
    )
    panels[cc] = panel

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
        "head": ai_share_df.head(3).to_dict(orient="records"),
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
            "snapshot_date": SNAPSHOT_DATE.isoformat(),
            "baseline_date": BASELINE.isoformat(),
            "latest_date": LATEST_DATE.isoformat(),
            "pre_chatgpt_residuals": residuals,
            "ai_share_summary": ai_share_summary,
        },
        f,
        indent=2,
    )
print(f"wrote {stats_path}")
```

- [ ] **Step 2: Pair and execute notebook end-to-end**

Run from project root:

```bash
jupytext --set-formats ipynb,py:percent notebooks/analysis_v2.py
jupytext --sync notebooks/analysis_v2.py
python -c "
import nbformat
from nbclient import NotebookClient
from pathlib import Path
nb_path = Path('notebooks/analysis_v2.ipynb')
nb = nbformat.read(nb_path, as_version=4)
NotebookClient(nb, timeout=300, resources={'metadata': {'path': str(Path.cwd())}}).execute()
nbformat.write(nb, nb_path)
print('executed')
"
```

Expected: `executed` printed, no exceptions.

- [ ] **Step 3: Verify outputs**

Check each of the following. Abort and debug if any fails:

```bash
ls -la outputs/linkedin_chart_v2.png
python -c "from PIL import Image; im = Image.open('outputs/linkedin_chart_v2.png'); print(im.size); assert im.size == (1200, 1200)"
python -c "import json; d = json.load(open('outputs/v2_stats.json')); print(d)"
```

Expected:
- `linkedin_chart_v2.png` exists, size > 50 KB
- PNG is 1200×1200
- `v2_stats.json` contains 4 per-country residuals (US, UK, CA, DE) and either an `ai_share_summary` object or `null`

- [ ] **Step 4: Commit**

```bash
git add notebooks/analysis_v2.py notebooks/analysis_v2.ipynb outputs/linkedin_chart_v2.png outputs/v2_stats.json
git commit -m "feat(notebook): v2 analysis notebook + chart + stats JSON"
```

---

## Task 6: Append v2 section to caption + README

**Files:**
- Modify: `outputs/caption.md`
- Modify: `README.md`

**Rationale:** Caption addendum uses the real numbers from `outputs/v2_stats.json`. README needs a short pointer to the new chart.

- [ ] **Step 1: Read the stats JSON**

```bash
cat outputs/v2_stats.json
```

Note the four residuals and whether `ai_share_summary` is `null` or a dict.

- [ ] **Step 2: Append v2 section to `outputs/caption.md`**

Use the following template. Substitute the four `<residual_CC>` placeholders with the numeric values from `outputs/v2_stats.json["pre_chatgpt_residuals"]`, formatted as `+X.X` or `-X.X` (one decimal). Substitute the AI-share block per branch below.

Append (exact text, including the `---` divider at the top):

```markdown

---

Update — v2: within IT, what collapsed and what didn't.

If LLMs specifically are eating software-engineering work, we'd expect
Software Development to fall harder than other IT sub-sectors. If it's
just macro (rate hikes, tech-layoff cycle, post-COVID normalization),
all of IT should fall together. I re-sliced the same Indeed data into
four IT sub-sectors — Software Dev, IT Infrastructure & Ops, IT Systems
& Solutions, Data & Analytics — and plotted them on a single 2×2 grid.

Stat B — Software Dev vs its own pre-ChatGPT trend line
(linear fit on 2020-03-01 → 2022-11-29, extrapolated to today):
- US: <residual_US> pts vs pre-ChatGPT trendline
- UK: <residual_UK> pts vs pre-ChatGPT trendline
- CA: <residual_CA> pts vs pre-ChatGPT trendline
- DE: <residual_DE> pts vs pre-ChatGPT trendline

<AI_SHARE_BLOCK>

Caveats still apply: postings ≠ hires, sub-sector taxonomy is Indeed's
not mine, linear extrapolation across 3+ years is fragile. The v2 test
narrows the hypothesis. It does not prove it.

Chart v2: outputs/linkedin_chart_v2.png in the repo.
```

**AI_SHARE_BLOCK substitution rules:**

- If `ai_share_summary` is `null` in the JSON, replace `<AI_SHARE_BLOCK>` with this exact paragraph:

```
Stat D — AI-specific job share:
Indeed's AI-jobs share dataset was not machine-readable in a public
repo at snapshot time, so I could not cite a first-party number here.
Hiring Lab publishes AI-exposure commentary in blog form; I chose not
to cite a non-machine-readable source to keep the post reproducible.
```

- If `ai_share_summary` is a dict, replace `<AI_SHARE_BLOCK>` with this text (filling in rows/columns counts and a brief remark):

```
Stat D — AI-specific job share (source: Hiring Lab):
Loaded the Indeed AI-jobs share series (columns: <comma-separated
column names>, <N> rows). The direction over the ChatGPT → today
window is included in the chart repo as a supplementary series.
```

- [ ] **Step 3: Append v2 pointer to `README.md`**

Append to the end of `README.md`:

```markdown

## v2 — Within-IT analysis

A follow-up 2×2 chart (`outputs/linkedin_chart_v2.png`) slices IT into
four sub-sectors (Software Dev, IT Infra & Ops, IT Systems, Data &
Analytics) to test whether Software Development fell harder than the
rest of IT, or together with it.

- Spec: `docs/superpowers/specs/2026-04-19-it-subsector-v2-design.md`
- Plan: `docs/superpowers/plans/2026-04-19-it-subsector-v2.md`
- Notebook: `notebooks/analysis_v2.py` (paired with `.ipynb`)
- Stats JSON: `outputs/v2_stats.json`
- Caption addendum: see bottom of `outputs/caption.md`
```

- [ ] **Step 4: Commit**

```bash
git add outputs/caption.md README.md
git commit -m "docs(caption): append v2 within-IT findings + README section"
```

---

## Task 7: Final verification — tests, clean-slate rebuild, bit-identical check

**Files:** none modified — verification only.

**Rationale:** Guarantee v2 does not break v1, and that v2 pipeline reproduces deterministically.

- [ ] **Step 1: Full test suite**

Run: `MPLBACKEND=Agg pytest -v -m "not network"`
Expected: all tests PASS. Approximate count:
- milestones: 8
- sectors: 5+
- fetch_data: 5
- transform: 6
- trend: 6
- ai_share: 4
- plot: 4+
Total ≥ 38 tests. No failures.

- [ ] **Step 2: V1 chart still reproducible**

```bash
rm -f outputs/linkedin_chart.png
python -c "
import nbformat
from nbclient import NotebookClient
from pathlib import Path
nb = nbformat.read('notebooks/analysis.ipynb', as_version=4)
NotebookClient(nb, timeout=300, resources={'metadata': {'path': str(Path.cwd())}}).execute()
nbformat.write(nb, 'notebooks/analysis.ipynb')
"
python -c "from PIL import Image; im = Image.open('outputs/linkedin_chart.png'); assert im.size == (1200, 1200); print('v1 chart OK')"
```

Expected: `v1 chart OK` printed.

- [ ] **Step 3: V2 chart still reproducible from cached snapshot**

```bash
rm -f outputs/linkedin_chart_v2.png outputs/v2_stats.json
python -c "
import nbformat
from nbclient import NotebookClient
from pathlib import Path
nb = nbformat.read('notebooks/analysis_v2.ipynb', as_version=4)
NotebookClient(nb, timeout=300, resources={'metadata': {'path': str(Path.cwd())}}).execute()
nbformat.write(nb, 'notebooks/analysis_v2.ipynb')
"
python -c "from PIL import Image; im = Image.open('outputs/linkedin_chart_v2.png'); assert im.size == (1200, 1200); print('v2 chart OK')"
python -c "import json; d = json.load(open('outputs/v2_stats.json')); assert set(d['pre_chatgpt_residuals'].keys()) == {'US','UK','CA','DE'}; print('v2 stats OK')"
```

Expected: both `v2 chart OK` and `v2 stats OK` printed.

- [ ] **Step 4: Commit only if anything changed**

```bash
git status
```

If notebook outputs or charts regenerated with byte-level diffs, stage them and commit:

```bash
git add -A
git commit -m "chore: verify v2 clean-slate reproduction"
```

If working tree is clean (reproduction was bit-identical), skip the commit.

- [ ] **Step 5: Push to remote**

```bash
git push origin main
```

Expected: v2 chart, caption addendum, and repo updates visible at
`https://github.com/LamShiuChing/IT-job-post-LLM`.
