from pathlib import Path
import pandas as pd
import requests

COUNTRIES = ["US", "UK", "CA", "DE"]

# Real Indeed CSV schema (discovered 2026-04-19).
DATE_COLUMN = "date"
SECTOR_COLUMN = "display_name"
VALUE_COLUMN = "indeed_job_postings_index"
VARIANT_COLUMN = "variable"
VARIANT_TOTAL = "total postings"
VARIANT_NEW = "new postings"

_COUNTRY_TO_REPO_CODE = {"US": "US", "UK": "GB", "CA": "CA", "DE": "DE"}

_BASE = "https://raw.githubusercontent.com/hiring-lab/job_postings_tracker/master"


def raw_url(country: str) -> str:
    code = _COUNTRY_TO_REPO_CODE[country]
    return f"{_BASE}/{code}/job_postings_by_sector_{code}.csv"


def snapshot_path(snapshot_date: str, country: str) -> Path:
    return Path(f"data/snapshots/{snapshot_date}/job_postings_by_sector_{country}.csv")


def fetch_sector_postings(country: str, snapshot_date: str) -> pd.DataFrame:
    path = snapshot_path(snapshot_date, country)
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        resp = requests.get(raw_url(country), timeout=30)
        resp.raise_for_status()
        path.write_bytes(resp.content)
    df = pd.read_csv(path, parse_dates=[DATE_COLUMN])
    return df


def fetch_all(snapshot_date: str) -> dict[str, pd.DataFrame]:
    return {c: fetch_sector_postings(c, snapshot_date) for c in COUNTRIES}


if __name__ == "__main__":
    from datetime import date
    today = date.today().isoformat()
    data = fetch_all(today)
    for country, df in data.items():
        sectors = sorted(df[SECTOR_COLUMN].unique())
        print(f"{country}: {len(df)} rows, columns={list(df.columns)}")
        print(f"  sectors ({len(sectors)}): {sectors}")
