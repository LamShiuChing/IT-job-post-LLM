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
        for sector, value in [
            ("Software Development", 10.0),
            ("Nursing", 5.0),
            ("Retail", 2.0),
            ("Accounting", 1.0),  # extra sector — should be filtered out
        ]:
            rows.append({
                "date": d, "jobcountry": "US",
                "display_name": sector,
                "indeed_job_postings_index": value,
                "variable": "total postings",
            })
            rows.append({
                "date": d, "jobcountry": "US",
                "display_name": sector,
                "indeed_job_postings_index": value * 0.1,
                "variable": "new postings",
            })
    return pd.DataFrame(rows)


def test_filter_variant_keeps_only_total_postings(raw_df):
    out = filter_variant(raw_df, "total postings")
    assert (out["variable"] == "total postings").all()
    assert len(out) == len(raw_df) // 2


def test_filter_sectors_keeps_only_three(raw_df):
    keep = ["Software Development", "Nursing", "Retail"]
    filtered = filter_variant(raw_df, "total postings")
    out = filter_sectors(filtered, keep)
    assert set(out["display_name"].unique()) == set(keep)


def test_reshape_wide_produces_one_column_per_sector(raw_df):
    keep = ["Software Development", "Nursing", "Retail"]
    filtered = filter_variant(raw_df, "total postings")
    wide = reshape_wide(filter_sectors(filtered, keep))
    assert set(wide.columns) == set(keep)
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
    canonical_to_indeed = {
        "software_dev": "Software Development",
        "nursing": "Nursing",
        "retail": "Retail",
    }
    panel = prepare_country_panel(
        raw_df,
        canonical_to_indeed,
        baseline=date(2022, 11, 30),
        window=28,
    )
    assert set(panel.columns) == {"software_dev", "nursing", "retail"}
    assert panel.loc["2022-11-30"].abs().max() < 1e-9
    assert list(panel.columns) == ["software_dev", "nursing", "retail"]
