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
        except (pd.errors.ParserError, ValueError, UnicodeDecodeError):
            continue
        if df.empty:
            continue
        return df
    return None
