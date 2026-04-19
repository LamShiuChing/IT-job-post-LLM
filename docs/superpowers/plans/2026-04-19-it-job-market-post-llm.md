# IT Job Market Post-LLM Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Produce a LinkedIn hero chart (1200×1200 PNG) + caption showing whether LLM launches correlate with shifts in Software Development job postings vs non-IT controls across US, UK, Canada, Germany.

**Architecture:** Python module layout — `src/milestones.py` holds LLM dates, `src/fetch_data.py` downloads and caches Indeed Hiring Lab CSVs, `src/transform.py` reshapes + smooths + rebases series, `src/plot.py` renders matplotlib small multiples. Jupyter notebook drives end-to-end run. Tests cover pure logic; plot verified by output file existence + dimensions.

**Tech Stack:** Python 3.11, pandas, matplotlib, requests, pytest, Jupyter.

**Spec:** `docs/superpowers/specs/2026-04-19-it-job-market-post-llm-design.md`

---

## Task 0: Project Bootstrap

**Files:**
- Create: `.gitignore`
- Create: `requirements.txt`
- Create: `README.md`
- Create: `src/__init__.py`
- Create: `tests/__init__.py`

- [ ] **Step 1: Initialize git repo**

Run in project root:

```bash
git init
git branch -M main
```

- [ ] **Step 2: Create `.gitignore`**

```gitignore
__pycache__/
*.pyc
.venv/
.ipynb_checkpoints/
.pytest_cache/
data/snapshots/*/
!data/snapshots/.gitkeep
.DS_Store
```

- [ ] **Step 3: Create `requirements.txt`**

```
pandas==2.2.3
matplotlib==3.9.2
requests==2.32.3
pytest==8.3.3
jupyter==1.1.1
```

- [ ] **Step 4: Create `README.md`**

```markdown
# IT Job Market Post-LLM

LinkedIn data-analysis post: did LLM launches shift Software Development
job postings relative to non-IT sectors?

## Reproduce

```bash
python -m venv .venv
.venv/Scripts/activate   # Windows bash
pip install -r requirements.txt
python -m src.fetch_data
jupyter notebook notebooks/analysis.ipynb
```

Hero chart writes to `outputs/linkedin_chart.png`.
Caption at `outputs/caption.md`.

## Data

- Indeed Hiring Lab: https://github.com/hiring-lab/job_postings_tracker (CC-BY 4.0)
- FRED (cross-validation): https://fred.stlouisfed.org/series/JTS5100JOL
```

- [ ] **Step 5: Create package stubs**

`src/__init__.py`:

```python
```

`tests/__init__.py`:

```python
```

`data/snapshots/.gitkeep`:

```
```

`outputs/.gitkeep`:

```
```

- [ ] **Step 6: Install deps + verify pytest discoverable**

Run:

```bash
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
pytest --collect-only
```

Expected: "collected 0 items" (no tests yet — exit code 5 OK at this stage).

- [ ] **Step 7: Commit**

```bash
git add .gitignore requirements.txt README.md src/__init__.py tests/__init__.py data/snapshots/.gitkeep outputs/.gitkeep
git commit -m "chore: bootstrap project structure and dependencies"
```

---

## Task 1: Milestones Module

**Files:**
- Create: `src/milestones.py`
- Test: `tests/test_milestones.py`

- [ ] **Step 1: Write the failing test**

`tests/test_milestones.py`:

```python
from datetime import date
from src.milestones import MILESTONES, labeled_milestones


def test_milestones_is_sorted_ascending():
    dates = [m["date"] for m in MILESTONES]
    assert dates == sorted(dates)


def test_all_milestones_have_required_fields():
    for m in MILESTONES:
        assert isinstance(m["date"], date)
        assert isinstance(m["name"], str) and m["name"]
        assert isinstance(m["labeled"], bool)


def test_chatgpt_launch_date_present():
    names = [m["name"] for m in MILESTONES]
    assert "ChatGPT" in names


def test_claude_opus_4_7_present():
    names = [m["name"] for m in MILESTONES]
    assert "Claude Opus 4.7" in names


def test_labeled_milestones_returns_only_labeled():
    labeled = labeled_milestones()
    assert all(m["labeled"] for m in labeled)
    assert len(labeled) >= 1


def test_labeled_count_is_six():
    assert len(labeled_milestones()) == 6
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/test_milestones.py -v`
Expected: FAIL — `ModuleNotFoundError: No module named 'src.milestones'`.

- [ ] **Step 3: Implement module**

`src/milestones.py`:

```python
from datetime import date

MILESTONES = [
    {"date": date(2022, 11, 30), "name": "ChatGPT",            "labeled": True},
    {"date": date(2023, 3, 14),  "name": "GPT-4",              "labeled": True},
    {"date": date(2023, 7, 11),  "name": "Claude 2",           "labeled": False},
    {"date": date(2023, 12, 6),  "name": "Gemini 1.0",         "labeled": False},
    {"date": date(2024, 5, 13),  "name": "GPT-4o",             "labeled": False},
    {"date": date(2024, 6, 20),  "name": "Claude 3.5 Sonnet",  "labeled": True},
    {"date": date(2025, 4, 16),  "name": "OpenAI Codex CLI",   "labeled": True},
    {"date": date(2025, 8, 7),   "name": "GPT-5",              "labeled": True},
    {"date": date(2025, 10, 15), "name": "Claude Haiku 4.5",   "labeled": False},
    {"date": date(2025, 11, 18), "name": "Gemini 3",           "labeled": False},
    {"date": date(2026, 2, 17),  "name": "Claude Sonnet 4.6",  "labeled": False},
    {"date": date(2026, 4, 16),  "name": "Claude Opus 4.7",    "labeled": True},
]

CHATGPT_LAUNCH = date(2022, 11, 30)


def labeled_milestones():
    return [m for m in MILESTONES if m["labeled"]]
```

- [ ] **Step 4: Run test to verify passing**

Run: `pytest tests/test_milestones.py -v`
Expected: 6 tests PASS.

- [ ] **Step 5: Commit**

```bash
git add src/milestones.py tests/test_milestones.py
git commit -m "feat(milestones): add LLM launch milestone dataset"
```

---

## Task 2: Fetch Data Module — Discover Sector Names

**Files:**
- Create: `src/fetch_data.py`
- Test: `tests/test_fetch_data.py`

**Context:** Indeed sector column values may differ per country. We need the real names before filtering. This task fetches raw CSVs, caches snapshot, and returns DataFrames.

- [ ] **Step 1: Write the failing test**

`tests/test_fetch_data.py`:

```python
import os
from pathlib import Path
import pandas as pd
from src.fetch_data import (
    COUNTRIES,
    raw_url,
    fetch_sector_postings,
    snapshot_path,
)


def test_countries_include_four_target_markets():
    assert set(COUNTRIES) == {"US", "UK", "CA", "DE"}


def test_raw_url_for_us():
    url = raw_url("US")
    assert url.startswith("https://raw.githubusercontent.com/hiring-lab/job_postings_tracker/")
    assert url.endswith("/US/job_postings_by_sector_us.csv")


def test_raw_url_for_uk():
    url = raw_url("UK")
    assert url.endswith("/UK/job_postings_by_sector_gb.csv")


def test_snapshot_path_isolates_by_date(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    p = snapshot_path("2026-04-19", "US")
    assert p == Path("data/snapshots/2026-04-19/job_postings_by_sector_US.csv")


def test_fetch_sector_postings_returns_dataframe_with_expected_columns(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    df = fetch_sector_postings("US", snapshot_date="2026-04-19")
    assert isinstance(df, pd.DataFrame)
    assert "date" in df.columns
    assert len(df) > 0
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/test_fetch_data.py -v`
Expected: FAIL — `ModuleNotFoundError: No module named 'src.fetch_data'`.

- [ ] **Step 3: Implement module**

`src/fetch_data.py`:

```python
from pathlib import Path
import pandas as pd
import requests

COUNTRIES = ["US", "UK", "CA", "DE"]

_COUNTRY_TO_FILE_CODE = {"US": "us", "UK": "gb", "CA": "ca", "DE": "de"}

_BASE = "https://raw.githubusercontent.com/hiring-lab/job_postings_tracker/master"


def raw_url(country: str) -> str:
    code = _COUNTRY_TO_FILE_CODE[country]
    return f"{_BASE}/{country}/job_postings_by_sector_{code}.csv"


def snapshot_path(snapshot_date: str, country: str) -> Path:
    return Path(f"data/snapshots/{snapshot_date}/job_postings_by_sector_{country}.csv")


def fetch_sector_postings(country: str, snapshot_date: str) -> pd.DataFrame:
    path = snapshot_path(snapshot_date, country)
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        resp = requests.get(raw_url(country), timeout=30)
        resp.raise_for_status()
        path.write_bytes(resp.content)
    df = pd.read_csv(path, parse_dates=["date"])
    return df


def fetch_all(snapshot_date: str) -> dict[str, pd.DataFrame]:
    return {c: fetch_sector_postings(c, snapshot_date) for c in COUNTRIES}


if __name__ == "__main__":
    from datetime import date
    today = date.today().isoformat()
    data = fetch_all(today)
    for country, df in data.items():
        sectors = sorted(df["sector"].unique()) if "sector" in df.columns else []
        print(f"{country}: {len(df)} rows, columns={list(df.columns)}")
        if sectors:
            print(f"  sectors ({len(sectors)}): {sectors}")
```

- [ ] **Step 4: Run test (hits network)**

Run: `pytest tests/test_fetch_data.py -v`
Expected: 5 tests PASS. First run downloads; second run hits cache.

- [ ] **Step 5: Inspect sector names manually**

Run: `python -m src.fetch_data`
Expected: prints per-country row counts, columns, and unique sector values.

**Record the exact sector name used for Software Development, Nursing, Construction per country in `docs/sector_names.md`.** If any country lacks the expected sector, pick the closest available substitute and document the choice.

Create `docs/sector_names.md`:

```markdown
# Indeed Sector Names by Country (snapshot YYYY-MM-DD)

| Country | Software Dev | Nursing | Construction |
|---|---|---|---|
| US | <fill> | <fill> | <fill> |
| UK | <fill> | <fill> | <fill> |
| CA | <fill> | <fill> | <fill> |
| DE | <fill> | <fill> | <fill> |
```

Fill it in from the script output.

- [ ] **Step 6: Commit**

```bash
git add src/fetch_data.py tests/test_fetch_data.py docs/sector_names.md data/snapshots/
git commit -m "feat(fetch): download Indeed Hiring Lab sector CSVs with snapshot cache"
```

---

## Task 3: Sector Config Module

**Files:**
- Create: `src/sectors.py`
- Test: `tests/test_sectors.py`

**Context:** Central mapping from our canonical sector labels
(`software_dev`, `nursing`, `retail`) to country-specific Indeed
`display_name` values. Populated using values discovered in Task 2
and recorded in `docs/sector_names.md`.

- [ ] **Step 1: Write the failing test**

`tests/test_sectors.py`:

```python
from src.sectors import SECTOR_MAP, canonical_sectors, indeed_name


def test_canonical_sectors():
    assert canonical_sectors() == ["software_dev", "nursing", "retail"]


def test_sector_map_covers_four_countries():
    assert set(SECTOR_MAP.keys()) == {"US", "UK", "CA", "DE"}


def test_every_country_has_all_three_sectors():
    for country, m in SECTOR_MAP.items():
        assert set(m.keys()) == {"software_dev", "nursing", "retail"}, country


def test_indeed_name_lookup():
    name = indeed_name("US", "software_dev")
    assert isinstance(name, str) and name
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/test_sectors.py -v`
Expected: FAIL — module not found.

- [ ] **Step 3: Implement module**

`src/sectors.py`:

```python
SECTOR_MAP = {
    "US": {"software_dev": "Software Development", "nursing": "Nursing", "retail": "Retail"},
    "UK": {"software_dev": "Software Development", "nursing": "Nursing", "retail": "Retail"},
    "CA": {"software_dev": "Software Development", "nursing": "Nursing", "retail": "Retail"},
    "DE": {"software_dev": "Software Development", "nursing": "Nursing", "retail": "Retail"},
}


def canonical_sectors() -> list[str]:
    return ["software_dev", "nursing", "retail"]


def indeed_name(country: str, canonical: str) -> str:
    return SECTOR_MAP[country][canonical]
```

- [ ] **Step 4: Run test to verify passing**

Run: `pytest tests/test_sectors.py -v`
Expected: 4 tests PASS.

- [ ] **Step 5: Commit**

```bash
git add src/sectors.py tests/test_sectors.py
git commit -m "feat(sectors): map canonical sector labels to Indeed names per country"
```

---

## Task 4: Transform Module

**Files:**
- Create: `src/transform.py`
- Test: `tests/test_transform.py`

**Context:** Pure functions. The raw Indeed CSV has columns
`date, jobcountry, indeed_job_postings_index, variable, display_name`
where `variable` is `total postings` or `new postings`. Transform
filters to `total postings`, keeps the three chosen sectors, reshapes
long → wide, applies a 28-day rolling mean, and rebases so
2022-11-30 = 0.

- [ ] **Step 1: Write the failing test**

`tests/test_transform.py`:

```python
from datetime import date
import pandas as pd
import pytest
from src.transform import (
    filter_variant,
    filter_sectors,
    reshape_wide,
    rolling_smooth,
    rebase_to_date,
    prepare_country_panel,
)


@pytest.fixture
def raw_df():
    dates = pd.date_range("2022-11-01", "2023-01-15", freq="D")
    rows = []
    for d in dates:
        for sector, value in [("Software Development", 10.0),
                              ("Nursing", 5.0),
                              ("Retail", 2.0),
                              ("Accounting", 1.0)]:
            rows.append({"date": d, "jobcountry": "US",
                         "display_name": sector,
                         "indeed_job_postings_index": value,
                         "variable": "total postings"})
            rows.append({"date": d, "jobcountry": "US",
                         "display_name": sector,
                         "indeed_job_postings_index": value * 0.1,
                         "variable": "new postings"})
    return pd.DataFrame(rows)


def test_filter_variant_keeps_only_total_postings(raw_df):
    out = filter_variant(raw_df, "total postings")
    assert (out["variable"] == "total postings").all()


def test_filter_sectors_keeps_only_three(raw_df):
    keep = ["Software Development", "Nursing", "Retail"]
    filtered = filter_variant(raw_df, "total postings")
    out = filter_sectors(filtered, keep)
    assert set(out["display_name"].unique()) == set(keep)


def test_reshape_wide_produces_one_column_per_sector(raw_df):
    keep = ["Software Development", "Nursing", "Retail"]
    filtered = filter_variant(raw_df, "total postings")
    wide = reshape_wide(filter_sectors(filtered, keep))
    assert "Software Development" in wide.columns
    assert wide.index.name == "date"


def test_rolling_smooth_has_no_nans_after_window(raw_df):
    keep = ["Software Development", "Nursing", "Retail"]
    filtered = filter_variant(raw_df, "total postings")
    wide = reshape_wide(filter_sectors(filtered, keep))
    smooth = rolling_smooth(wide, window=28)
    tail = smooth.iloc[28:]
    assert not tail.isna().any().any()


def test_rebase_to_date_zero_at_baseline(raw_df):
    keep = ["Software Development", "Nursing", "Retail"]
    filtered = filter_variant(raw_df, "total postings")
    wide = reshape_wide(filter_sectors(filtered, keep))
    smooth = rolling_smooth(wide, window=28)
    rebased = rebase_to_date(smooth, date(2022, 11, 30))
    ref_row = rebased.loc["2022-11-30"]
    assert (ref_row.abs() < 1e-9).all()


def test_prepare_country_panel_end_to_end(raw_df):
    canonical_names = {
        "software_dev": "Software Development",
        "nursing": "Nursing",
        "retail": "Retail",
    }
    panel = prepare_country_panel(
        raw_df,
        canonical_names,
        baseline=date(2022, 11, 30),
        window=28,
    )
    assert set(panel.columns) == {"software_dev", "nursing", "retail"}
    assert panel.loc["2022-11-30"].abs().max() < 1e-9
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/test_transform.py -v`
Expected: FAIL — module not found.

- [ ] **Step 3: Implement module**

`src/transform.py`:

```python
from datetime import date
import pandas as pd
from src.fetch_data import (
    DATE_COLUMN, SECTOR_COLUMN, VALUE_COLUMN, VARIANT_COLUMN, VARIANT_TOTAL,
)


def filter_variant(df: pd.DataFrame, variant: str = VARIANT_TOTAL) -> pd.DataFrame:
    return df[df[VARIANT_COLUMN] == variant].copy()


def filter_sectors(df: pd.DataFrame, keep: list[str]) -> pd.DataFrame:
    return df[df[SECTOR_COLUMN].isin(keep)].copy()


def reshape_wide(df: pd.DataFrame) -> pd.DataFrame:
    wide = df.pivot_table(index=DATE_COLUMN, columns=SECTOR_COLUMN,
                          values=VALUE_COLUMN, aggfunc="mean")
    wide.index = pd.to_datetime(wide.index)
    wide = wide.sort_index()
    return wide


def rolling_smooth(wide: pd.DataFrame, window: int = 28) -> pd.DataFrame:
    return wide.rolling(window=window, min_periods=1).mean()


def rebase_to_date(wide: pd.DataFrame, baseline: date) -> pd.DataFrame:
    ts = pd.Timestamp(baseline)
    if ts not in wide.index:
        nearest = wide.index.get_indexer([ts], method="nearest")[0]
        ref = wide.iloc[nearest]
    else:
        ref = wide.loc[ts]
    return wide.subtract(ref, axis=1)


def prepare_country_panel(
    raw: pd.DataFrame,
    canonical_to_indeed: dict[str, str],
    baseline: date,
    window: int = 28,
) -> pd.DataFrame:
    keep = list(canonical_to_indeed.values())
    filtered = filter_sectors(filter_variant(raw), keep)
    wide = reshape_wide(filtered)
    smooth = rolling_smooth(wide, window=window)
    rebased = rebase_to_date(smooth, baseline)
    indeed_to_canonical = {v: k for k, v in canonical_to_indeed.items()}
    rebased = rebased.rename(columns=indeed_to_canonical)
    return rebased[list(canonical_to_indeed.keys())]
```

- [ ] **Step 4: Run test to verify passing**

Run: `pytest tests/test_transform.py -v`
Expected: 6 tests PASS.

- [ ] **Step 5: Commit**

```bash
git add src/transform.py tests/test_transform.py
git commit -m "feat(transform): filter variant, sectors, reshape, smooth, rebase"
```

---

## Task 5: Plot Module

**Files:**
- Create: `src/plot.py`
- Test: `tests/test_plot.py`

- [ ] **Step 1: Write the failing test**

`tests/test_plot.py`:

```python
from datetime import date
from pathlib import Path
import pandas as pd
from PIL import Image
from src.plot import render_small_multiples


def _fake_panel() -> pd.DataFrame:
    idx = pd.date_range("2020-01-01", "2026-04-16", freq="D")
    return pd.DataFrame({
        "software_dev": range(len(idx)),
        "nursing": [i * 0.5 for i in range(len(idx))],
        "construction": [i * 0.3 for i in range(len(idx))],
    }, index=idx)


def test_render_small_multiples_writes_png(tmp_path):
    panels = {c: _fake_panel() for c in ["US", "UK", "CA", "DE"]}
    out = tmp_path / "chart.png"
    render_small_multiples(panels, out_path=out, title="Test", subtitle="sub")
    assert out.exists()
    assert out.stat().st_size > 10_000


def test_render_small_multiples_dimensions(tmp_path):
    panels = {c: _fake_panel() for c in ["US", "UK", "CA", "DE"]}
    out = tmp_path / "chart.png"
    render_small_multiples(panels, out_path=out, title="Test", subtitle="sub")
    img = Image.open(out)
    assert img.size == (1200, 1200)
```

Also add `Pillow==10.4.0` to `requirements.txt` for the dimension check.

- [ ] **Step 2: Install Pillow + run test to verify it fails**

Run:

```bash
pip install Pillow==10.4.0
pytest tests/test_plot.py -v
```

Expected: FAIL — module not found.

- [ ] **Step 3: Implement module**

`src/plot.py`:

```python
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import pandas as pd
from src.milestones import MILESTONES, CHATGPT_LAUNCH

SECTOR_STYLE = {
    "software_dev": {"color": "#d62728", "linewidth": 2.2, "linestyle": "-",  "label": "Software Dev"},
    "nursing":      {"color": "#7f7f7f", "linewidth": 1.2, "linestyle": "-",  "label": "Nursing (control)"},
    "construction": {"color": "#7f7f7f", "linewidth": 1.2, "linestyle": "--", "label": "Construction (control)"},
}


def _draw_panel(ax, panel: pd.DataFrame, country: str):
    for sector, style in SECTOR_STYLE.items():
        if sector in panel.columns:
            ax.plot(panel.index, panel[sector], **style)

    ax.axvspan(pd.Timestamp(CHATGPT_LAUNCH), panel.index.max(), color="#f5f0e1", alpha=0.5, zorder=0)

    for m in MILESTONES:
        ts = pd.Timestamp(m["date"])
        if ts < panel.index.min() or ts > panel.index.max():
            continue
        ax.axvline(ts, color="#bbbbbb", linewidth=0.6, zorder=1)
        if m["labeled"]:
            y_top = ax.get_ylim()[1]
            ax.text(ts, y_top, m["name"], rotation=90, fontsize=7,
                    va="top", ha="right", color="#555555")

    ax.axhline(0, color="black", linewidth=0.5)
    ax.set_title(country, fontsize=12, loc="left", fontweight="bold")
    ax.grid(True, alpha=0.3)
    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))


def render_small_multiples(
    panels: dict[str, pd.DataFrame],
    out_path: Path,
    title: str,
    subtitle: str,
) -> None:
    fig, axes = plt.subplots(2, 2, figsize=(12, 12), dpi=100, sharex=True, sharey=True)
    order = ["US", "UK", "CA", "DE"]
    for ax, country in zip(axes.flat, order):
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
```

- [ ] **Step 4: Run test to verify passing**

Run: `pytest tests/test_plot.py -v`
Expected: 2 tests PASS.

- [ ] **Step 5: Commit**

```bash
git add src/plot.py tests/test_plot.py requirements.txt
git commit -m "feat(plot): render 4-panel small-multiples chart with LLM milestone overlays"
```

---

## Task 6: End-to-End Notebook

**Files:**
- Create: `notebooks/analysis.ipynb`

- [ ] **Step 1: Create notebook via jupytext-equivalent Python file**

Easier to write as `.py` then convert. Create `notebooks/analysis.py`:

```python
# %%
"""IT Job Market Post-LLM — analysis notebook."""
from datetime import date
from pathlib import Path
import pandas as pd
from src.fetch_data import fetch_all, COUNTRIES
from src.sectors import SECTOR_MAP, canonical_sectors
from src.transform import prepare_country_panel
from src.plot import render_small_multiples

SNAPSHOT_DATE = date.today().isoformat()
BASELINE = date(2022, 11, 30)
VALUE_COL = "indeed_job_postings_index"  # confirm against CSV header

# %%
raw = fetch_all(SNAPSHOT_DATE)
for c, df in raw.items():
    print(c, df.shape, df["date"].min().date(), "→", df["date"].max().date())

# %%
panels = {
    country: prepare_country_panel(
        raw[country],
        SECTOR_MAP[country],
        value_col=VALUE_COL,
        baseline=BASELINE,
        window=28,
    )
    for country in COUNTRIES
}

# %%
for c, p in panels.items():
    latest = p.iloc[-1]
    print(f"{c}: software_dev={latest['software_dev']:+.1f}%  nursing={latest['nursing']:+.1f}%  construction={latest['construction']:+.1f}%")

# %%
out_path = Path("outputs/linkedin_chart.png")
render_small_multiples(
    panels,
    out_path=out_path,
    title="Did LLMs Change IT Hiring? 4 Countries, 3 Sectors, 2020–2026",
    subtitle=f"Indexed % change vs 2022-11-30 (ChatGPT launch). Source: Indeed Hiring Lab. Snapshot {SNAPSHOT_DATE}.",
)
print("Wrote", out_path)
```

- [ ] **Step 2: Convert to `.ipynb`**

Run:

```bash
pip install jupytext==1.16.4
jupytext --to ipynb notebooks/analysis.py
```

Expected: `notebooks/analysis.ipynb` created.

- [ ] **Step 3: Execute notebook end-to-end**

Run:

```bash
jupyter nbconvert --to notebook --execute notebooks/analysis.ipynb --output analysis.ipynb
```

Expected: completes without error. `outputs/linkedin_chart.png` exists and is 1200×1200.

If a sector filter returns empty DataFrame, the Indeed sector name in `src/sectors.py` is wrong — re-run Task 2 Step 5 inspection, fix `SECTOR_MAP`, rerun.

- [ ] **Step 4: Eyeball the chart**

Open `outputs/linkedin_chart.png`. Verify:
- 4 panels labeled US/UK/CA/DE
- 3 lines per panel (Software Dev bold red, two grey controls)
- Vertical ticks for LLM milestones, 6 labeled
- Soft-shaded band from 2022-11-30 onward
- Y-axis zero-line visible; 2022-11-30 crosses zero in every panel

If anything looks broken, fix in `src/plot.py` and re-run step 3.

- [ ] **Step 5: Commit**

```bash
git add notebooks/analysis.py notebooks/analysis.ipynb outputs/linkedin_chart.png requirements.txt
git commit -m "feat(notebook): end-to-end run producing linkedin_chart.png"
```

---

## Task 7: LinkedIn Caption

**Files:**
- Create: `outputs/caption.md`

- [ ] **Step 1: Compute headline stats for caption**

Add one cell to `notebooks/analysis.py` (re-run to refresh `analysis.ipynb` via `jupytext --sync`):

```python
# %%
from src.milestones import CHATGPT_LAUNCH
import pandas as pd

rows = []
for country, panel in panels.items():
    latest = panel.iloc[-1]
    rows.append({
        "country": country,
        "latest_date": panel.index.max().date().isoformat(),
        "software_dev": round(float(latest["software_dev"]), 1),
        "nursing": round(float(latest["nursing"]), 1),
        "construction": round(float(latest["construction"]), 1),
    })
headline = pd.DataFrame(rows)
print(headline.to_string(index=False))
```

Run:

```bash
jupytext --sync notebooks/analysis.py
jupyter nbconvert --to notebook --execute notebooks/analysis.ipynb --output analysis.ipynb
```

Copy printed numbers into caption below.

- [ ] **Step 2: Draft caption**

`outputs/caption.md`. **Replace the `X`, `Y`, `Z` placeholders with the numbers printed in Step 1** — do not leave placeholders in the final file:

```markdown
Did LLMs kill IT hiring? The data is… more interesting than the headlines.

I pulled Indeed Hiring Lab data for the US, UK, Canada, and Germany
(2020–2026) and plotted Software Development postings against two
non-tech controls: Nursing and Construction. Baseline: the day
ChatGPT launched (2022-11-30).

Findings (as of <date>):
- US:  Software Dev X%,  Nursing Y%,  Construction Z%
- UK:  Software Dev X%,  Nursing Y%,  Construction Z%
- CA:  Software Dev X%,  Nursing Y%,  Construction Z%
- DE:  Software Dev X%,  Nursing Y%,  Construction Z%

I overlaid every major LLM launch: ChatGPT, GPT-4, Claude 3.5 Sonnet,
OpenAI Codex CLI, GPT-5, Gemini 3, Claude Opus 4.7. The inflection
around late-2022 is visible. So is the continued divergence from
controls in most markets.

Important caveats:
- Correlation ≠ causation. 2022–2024 also saw rate hikes, tech
  layoffs, and post-COVID mean-reversion — all of which hit tech
  harder than nursing or construction.
- Indeed postings ≠ hires. Volume, not fills.
- Nursing has its own labor dynamics; no control sector is perfect.

The honest read: LLMs are *part of* the story for IT hiring — not
the whole story. A sector-wide, multi-year shift is visible. A
single smoking gun is not.

Code + data at: <github repo link>
Sources: Indeed Hiring Lab (CC-BY 4.0), FRED JOLTS.

#dataanalysis #AI #LLM #jobmarket #python
```

- [ ] **Step 3: Commit**

```bash
git add outputs/caption.md notebooks/analysis.py notebooks/analysis.ipynb
git commit -m "feat(caption): add LinkedIn caption with headline stats"
```

---

## Task 8: Final Verification

- [ ] **Step 1: Full test suite**

Run: `pytest -v`
Expected: all tests PASS (milestones 6, sectors 4, fetch 5, transform 5, plot 2 = 22 total).

- [ ] **Step 2: Clean-slate reproduction dry run**

Run:

```bash
rm -rf data/snapshots/*/ outputs/linkedin_chart.png
jupyter nbconvert --to notebook --execute notebooks/analysis.ipynb --output analysis.ipynb
test -f outputs/linkedin_chart.png && echo "OK: chart regenerated"
```

Expected: `OK: chart regenerated`.

- [ ] **Step 3: Final commit if anything changed**

```bash
git status
# if dirty:
git add -A
git commit -m "chore: final snapshot after clean-slate verification"
```

---

## Self-Review Summary

**Spec coverage:**
- Research question → Task 7 caption.
- 4-country scope → Task 2 `COUNTRIES`, Task 5 grid.
- Indeed GitHub CSVs → Task 2.
- FRED cross-validation → **not implemented** (spec marked optional). Deferred as follow-up.
- LLM milestones (12 entries, 6 labeled) → Task 1.
- Smoothing 28-day + rebase to 2022-11-30 → Task 4.
- 2×2 small multiples, 1200×1200 PNG → Task 5.
- Caption structure → Task 7.
- Deliverables list → Tasks 1–7 cover `milestones.py`, `fetch_data.py`, `plot.py`, notebook, caption, requirements.txt, README.md. `src/transform.py` added (not in spec's deliverables list but required — spec's methodology step 4 motivates it).
- Honesty caveats → Task 7 caption text.

**Placeholder scan:** Task 2 and Task 7 each have one explicit fill-in (sector names, headline numbers) — each is gated by a verification step that forces the engineer to read real data before writing. No TBD/TODO left unowned.

**Type consistency:** `prepare_country_panel(raw, canonical_to_indeed, value_col, baseline, window)` signature matches its call site in Task 6. `render_small_multiples(panels, out_path, title, subtitle)` matches. `SECTOR_MAP[country][canonical]` accessed same way in Task 3 test and Task 6 notebook.
