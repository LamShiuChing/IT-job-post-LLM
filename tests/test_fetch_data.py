from pathlib import Path
import pandas as pd
import pytest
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
    assert url.endswith("/US/job_postings_by_sector_US.csv")


def test_raw_url_for_uk():
    url = raw_url("UK")
    assert url.endswith("/GB/job_postings_by_sector_GB.csv")


def test_snapshot_path_isolates_by_date(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    p = snapshot_path("2026-04-19", "US")
    assert p == Path("data/snapshots/2026-04-19/job_postings_by_sector_US.csv")


@pytest.mark.network
def test_fetch_sector_postings_returns_dataframe_with_expected_columns(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    df = fetch_sector_postings("US", snapshot_date="2026-04-19")
    assert isinstance(df, pd.DataFrame)
    assert "date" in df.columns
    assert len(df) > 0
