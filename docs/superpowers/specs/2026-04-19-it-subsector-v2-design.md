# V2 — IT Sub-Sector Hero Chart + Trend/AI-Share Corroboration

**Date:** 2026-04-19
**Format:** Single LinkedIn follow-up post — one new chart + augmented caption
**Language:** Python 3 + Jupyter
**Depends on:** v1 project (same repo, same snapshot `data/snapshots/2026-04-19/`)

## Research Question

Did LLMs cause a *structural shift within IT*, or did all IT collapse uniformly
(= macro cause)? If Software Development collapses while IT Ops holds, that is
consistent with code-generation automation. If all IT sub-sectors fall together,
the story is macro/rates/layoffs, not LLMs.

Three simultaneous tests:
- **A (hero chart):** Within-IT divergence across 4 sub-sectors.
- **B (caption stat):** Post-ChatGPT SWE residual vs pre-ChatGPT linear trend.
- **D (caption stat):** AI-specific job share rising while SWE share falling.

## Scope

- **Geography:** same 4 countries (US, UK, CA, DE).
- **Time range:** 2020-01-01 → latest snapshot (2026-04-19).
- **Sectors (4 per panel):**
  - `Software Development` (LLM-exposed, code-gen automatable)
  - `IT Infrastructure, Operations & Support` (hardware/network, less exposed)
  - `IT Systems & Solutions` (enterprise integration, mixed)
  - `Data & Analytics` (analyst + ML-adjacent, mixed)
- All 4 sectors confirmed present in all 4 countries per `docs/sector_names.md`.

## Data Sources

### Primary: Indeed Hiring Lab (same repo as v1)

- Same CSVs already cached under `data/snapshots/2026-04-19/{US,UK,CA,DE}.csv`.
- No new fetch for A + B.
- Filter: `variable == "total postings"`.
- Rebase baseline: 2022-11-30 = 0 (same as v1).
- Smoothing: 28-day rolling mean (same as v1).

### AI share dataset (for stat D)

- **Attempt 1:** `hiring-lab/job_postings_tracker` repo — check for
  `ai_jobs_share_{cc}.csv` or similar file.
- **Attempt 2:** Hiring Lab publishes a dedicated AI exposure dataset in a
  sibling repo `hiring-lab/indeed_ai_impact` or similar — investigate.
- **Fallback:** if no machine-readable dataset exists, drop stat D from the
  caption. Do not scrape blog posts. Do not fabricate numbers.

### LLM milestones (reuse)

Reuse `src/milestones.py` — no changes.

## Methodology

### A — Hero chart pipeline

1. Load cached per-country CSVs from `data/snapshots/2026-04-19/`.
2. Filter `variable == "total postings"`.
3. Filter to 4 canonical sectors (software_dev, it_infra, it_systems,
   data_analytics).
4. Reshape long → wide by `display_name`.
5. 28-day rolling mean.
6. Rebase each column to 2022-11-30 = 0.
7. Render 2×2 small multiples, 4 lines per panel.

### B — Pre-ChatGPT trend residual

1. Take `software_dev` *smoothed but NOT rebased* series per country.
   (Rebasing destroys absolute index values needed for trend fit.)
2. Restrict to window `2020-03-01 → 2022-11-29` (skip Feb 2020 COVID shock
   start, stop day before ChatGPT launch).
3. Fit `OLS(value ~ days_since_2020_01_01)` via `numpy.polyfit(deg=1)`.
4. Extrapolate slope+intercept to 2026-03-27 (latest date in snapshot).
5. `residual = actual_value_on_latest − extrapolated_value_on_latest`.
6. Report one residual per country in caption.

### D — AI jobs share (contingent)

1. Probe `hiring-lab/job_postings_tracker` for `ai_jobs_share*` files.
2. If found, parse, compute `share_2022-11-30 → share_latest`.
3. If not found, omit from caption with a clear note in README that D was
   not pursued due to data unavailability.

## Chart Specification

- **Layout:** 2×2 small multiples, shared x-axis (2020-01 → latest),
  shared y-axis.
- **Panels:** US (TL), UK (TR), CA (BL), DE (BR).
- **Lines per panel:** 4
  - `software_dev` — `#d62728` solid, lw 2.4, zorder 5
  - `it_infra` — `#1f77b4` solid, lw 1.6, zorder 3
  - `it_systems` — `#ff7f0e` solid, lw 1.6, zorder 3
  - `data_analytics` — `#2ca02c` solid, lw 1.6, zorder 3
- **Y-axis:** "Δ vs 2022-11-30 (index points)".
- **LLM markers:** same 12 ticks as v1, same 6 labeled.
- **Shaded band:** post-2022-11-30 soft background (same as v1).
- **Title:** "Within IT: What Collapsed and What Didn't (2020–2026)"
- **Subtitle:** "Indeed Hiring Lab · Δ vs ChatGPT launch · snapshot 2026-04-19"
- **Dimensions:** 1200×1200 px PNG, 100 DPI, figsize (12, 12).
- **Legend:** single legend outside grid, top-center or in a blank sub-area,
  not per-panel.

## Caption Addendum Structure

Appended as a new section at the bottom of `outputs/caption.md`:

```
---

Update — digging deeper (v2):

Is it LLMs, or is it macro? Test: split IT into 4 sub-sectors.
If Software Dev craters while IT Ops holds, code-gen automation
looks like part of the story. If all of IT falls equally,
blame rates and layoffs, not Claude.

[Findings per country — filled in after chart generation]

Stat B — where Software Dev would be without ChatGPT:
- US: <X> pts below pre-ChatGPT trendline
- UK: <X> pts below
- CA: <X> pts below
- DE: <X> pts below

Stat D (if AI-share data available):
- AI-specific job share moved from <X>% → <Y>% of IT postings
  same window. Evidence of shift, not only shrinkage.
- If unavailable: this line omitted.

Same caveats apply: postings ≠ hires; macro confounded; Indeed
taxonomy may drift. Code + data: <repo url>.
```

## Deliverables

1. `src/sectors.py` — extend `SECTOR_MAP` with 3 new canonical keys.
2. `src/trend.py` — new: `fit_linear_trend`, `extrapolate`, `residual`.
3. `src/ai_share.py` — new (probe-and-fail-soft): `try_fetch_ai_share`
   returns `pd.DataFrame | None`.
4. `src/plot.py` — add `render_it_subsector_multiples()`.
5. `tests/` — new test files for trend + ai_share + extended sectors + plot.
6. `notebooks/analysis_v2.py` — jupytext-paired v2 notebook.
7. `notebooks/analysis_v2.ipynb` — executed.
8. `outputs/linkedin_chart_v2.png` — 1200×1200 PNG.
9. `outputs/caption.md` — appended v2 section with real numbers.
10. `README.md` — short v2 section referencing new chart.

## Honesty / Limitations (v2-specific)

- Sub-sector taxonomy may not be perfectly comparable across countries.
- Linear trend from 30 months is fragile — COVID shock baseline bias
  possible. Must report confidence visually or in caption.
- AI-share dataset availability is unverified at spec time — fallback path
  must be clean.
- Correlation still ≠ causation. v2 narrows the hypothesis, does not prove it.

## Out of Scope

- FRED JOLTS (C) — skipped.
- Role-level (junior vs senior, SWE vs DevOps inside Software Dev).
- Wage/salary data.
- Non-linear trend fits (polynomial, state-space).
- Causal inference (DiD, synthetic control).
- New countries, new chart types beyond 2×2 small multiples.

## Repo Changes Summary

```
IT job market post LLM/
├── src/
│   ├── sectors.py           (modified: 3 new canonical keys)
│   ├── trend.py             (new)
│   ├── ai_share.py          (new)
│   └── plot.py              (modified: new render fn)
├── tests/
│   ├── test_sectors.py      (modified)
│   ├── test_trend.py        (new)
│   ├── test_ai_share.py     (new)
│   └── test_plot.py         (modified)
├── notebooks/
│   ├── analysis_v2.py       (new)
│   └── analysis_v2.ipynb    (new)
└── outputs/
    ├── linkedin_chart_v2.png (new)
    └── caption.md            (modified: v2 section appended)
```
