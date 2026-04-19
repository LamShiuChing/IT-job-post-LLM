# IT Job Market Post-LLM

LinkedIn data-analysis post: did LLM launches shift Software Development
job postings relative to non-IT sectors?

## Reproduce

```bash
python -m venv .venv
source .venv/Scripts/activate   # Windows bash
pip install -r requirements.txt
python -m src.fetch_data
jupyter notebook notebooks/analysis.ipynb
```

Hero chart writes to `outputs/linkedin_chart.png`.
Caption at `outputs/caption.md`.

## Data

- Indeed Hiring Lab: https://github.com/hiring-lab/job_postings_tracker (CC-BY 4.0)
- FRED (cross-validation): https://fred.stlouisfed.org/series/JTS5100JOL
