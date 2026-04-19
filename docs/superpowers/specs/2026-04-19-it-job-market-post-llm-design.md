# IT Job Market Post-LLM — Design Spec

**Date:** 2026-04-19
**Format:** LinkedIn hero chart + caption
**Language:** Python 3 + Jupyter

## Research Question

Did LLM launches (ChatGPT, GPT-4, Claude, Gemini, OpenAI Codex) shift IT
job postings relative to non-IT sectors across major markets?

## Scope

- **Geography:** 4 countries — US, UK, Canada, Germany.
- **Time range:** 2020-01-01 → latest available (daily Indeed data).
- **Sectors:** Software Development (IT proxy) + 2 non-IT controls
  (Nursing, Construction). Controls chosen for low LLM exposure.

## Data Sources

### Primary: Indeed Hiring Lab GitHub

- Repo: https://github.com/hiring-lab/job_postings_tracker
- Files: `{US,UK,CA,DE}/job_postings_by_sector_{cc}.csv`
- Raw URL pattern:
  `https://raw.githubusercontent.com/hiring-lab/job_postings_tracker/master/{country}/job_postings_by_sector_{cc}.csv`
- Index: % change vs 2020-02-01, 7-day trailing avg, seasonally adjusted.
- Update: daily, weekly refresh cadence.
- License: CC-BY 4.0.

### Cross-validation: FRED

- `IHLIDXUSTPSOFTDEVE` — Indeed Software Dev index, US.
- `JTS5100JOL` — JOLTS Information sector, monthly.

### LLM Milestone Dates (hardcoded)

| Date | Model | Labeled on chart |
|---|---|---|
| 2022-11-30 | ChatGPT | yes |
| 2023-03-14 | GPT-4 | yes |
| 2023-07-11 | Claude 2 | no |
| 2023-12-06 | Gemini 1.0 | no |
| 2024-05-13 | GPT-4o | no |
| 2024-06-20 | Claude 3.5 Sonnet | yes |
| 2025-04-16 | OpenAI Codex CLI | yes |
| 2025-08-07 | GPT-5 | yes |
| 2025-10-15 | Claude Haiku 4.5 | no |
| 2025-11-18 | Gemini 3 | no |
| 2026-02-17 | Claude Sonnet 4.6 | no |
| 2026-04-16 | Claude Opus 4.7 | yes |

All 12 shown as light vertical ticks. 6 labeled to avoid clutter.

## Methodology

1. Fetch 4 country CSVs via pandas `read_csv` from GitHub raw URLs.
2. Filter to 3 sectors: Software Development, Nursing, Construction.
3. Reshape long → wide, parse date index.
4. Apply 28-day rolling mean for readability.
5. Rebase series to 2022-11-30 = 0 (ChatGPT launch baseline).
6. Cross-check US Software Dev vs FRED JOLTS Information monthly.
7. Note confounders in caption: macro rates, post-COVID mean-reversion,
   tech layoffs cycle, sector classification changes.

## Chart Specification

- **Layout:** 2×2 small multiples grid, shared x-axis, shared y-axis.
- **Panels:** US (top-left), UK (top-right), Canada (bottom-left),
  Germany (bottom-right).
- **Lines per panel:** 3
  - Software Development — bold, brand color (e.g. #d62728 red)
  - Nursing — solid grey
  - Construction — dashed grey
- **Y-axis:** % change vs 2022-11-30 baseline.
- **X-axis:** 2020-01 → latest date.
- **LLM markers:** 12 vertical light grey ticks. 6 with rotated text
  labels.
- **Shaded band:** post-2022-11-30 soft background highlight.
- **Title:** "Did LLMs Change IT Hiring? 4 Countries, 3 Sectors,
  2020-2026"
- **Subtitle:** data source + date snapshot.
- **Library:** matplotlib.
- **Dimensions:** 1200×1200 px, PNG, 150 DPI, LinkedIn square format.

## Caption Structure (~1500 chars)

1. **Hook** — 1-line provocative stat.
2. **What chart shows** — 2 sentences.
3. **Finding per country** — 3–4 lines.
4. **Caveats** — 2 lines, correlation ≠ causation, name confounders.
5. **Takeaway** — 1 line.
6. **Sources + link** to GitHub repo.
7. **Hashtags:** `#dataanalysis #AI #LLM #jobmarket #python`

## Deliverables

1. `notebooks/analysis.ipynb` — exploratory workflow.
2. `src/fetch_data.py` — reproducible data pull, cache to
   `data/snapshots/YYYY-MM-DD/`.
3. `src/plot.py` — chart generator, takes snapshot dir as arg.
4. `src/milestones.py` — LLM milestone list, single source of truth.
5. `outputs/linkedin_chart.png` — hero chart.
6. `outputs/caption.md` — LinkedIn caption.
7. `requirements.txt` — pinned deps (pandas, matplotlib, requests).
8. `README.md` — reproduction steps.

## Repo Structure

```
IT job market post LLM/
├── notebooks/analysis.ipynb
├── src/
│   ├── fetch_data.py
│   ├── plot.py
│   └── milestones.py
├── data/snapshots/YYYY-MM-DD/
├── outputs/
│   ├── linkedin_chart.png
│   └── caption.md
├── requirements.txt
└── README.md
```

## Honesty / Limitations

- Indeed index = posting volume, not hires. Posting ≠ job filled.
- Control sectors imperfect. Nursing has its own labor crunch.
- Correlation only. No causal inference.
- Tech layoffs 2022-2024 predate some LLM milestones → confounded.
- Post-COVID mean-reversion inflated 2021 baseline.
- Sector taxonomy may shift between countries; use Indeed's own.

## Out of Scope

- Wage data.
- Role-level breakdown (SWE vs data vs DevOps) — possible follow-up.
- Causal econometrics (DiD, synthetic control) — possible follow-up.
- Scraping job boards directly.
- Non-Indeed geographies.
