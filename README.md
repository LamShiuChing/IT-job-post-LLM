# IT Job Market Post-LLM

LinkedIn data-analysis post: did LLM launches shift Software Development
job postings relative to non-IT sectors?

## Reproduce

```bash
# Git Bash on Windows
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
python -m src.fetch_data
jupyter notebook notebooks/analysis.ipynb
```

On native Windows, activate the venv with `.venv\Scripts\activate` (cmd) or
`.venv\Scripts\Activate.ps1` (PowerShell) instead. On macOS/Linux use
`source .venv/bin/activate`.

Hero chart writes to `outputs/linkedin_chart.png`.
Caption at `outputs/caption.md`.

## Data

- Indeed Hiring Lab: https://github.com/hiring-lab/job_postings_tracker (CC-BY 4.0)
- FRED (cross-validation): https://fred.stlouisfed.org/series/JTS5100JOL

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
