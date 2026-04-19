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
