from datetime import date
import pandas as pd
from src.fetch_data import (
    DATE_COLUMN,
    SECTOR_COLUMN,
    VALUE_COLUMN,
    VARIANT_COLUMN,
    VARIANT_TOTAL,
)


def filter_variant(df: pd.DataFrame, variant: str = VARIANT_TOTAL) -> pd.DataFrame:
    return df[df[VARIANT_COLUMN] == variant].copy()


def filter_sectors(df: pd.DataFrame, keep: list[str]) -> pd.DataFrame:
    return df[df[SECTOR_COLUMN].isin(keep)].copy()


def reshape_wide(df: pd.DataFrame) -> pd.DataFrame:
    wide = df.pivot_table(
        index=DATE_COLUMN,
        columns=SECTOR_COLUMN,
        values=VALUE_COLUMN,
        aggfunc="mean",
    )
    wide.index = pd.to_datetime(wide.index)
    wide = wide.sort_index()
    wide.columns.name = None
    return wide


def rolling_smooth(wide: pd.DataFrame, window: int = 28) -> pd.DataFrame:
    return wide.rolling(window=window, min_periods=1).mean()


def rebase_to_date(wide: pd.DataFrame, baseline: date) -> pd.DataFrame:
    ts = pd.Timestamp(baseline)
    if ts in wide.index:
        ref = wide.loc[ts]
    else:
        nearest = wide.index.get_indexer([ts], method="nearest")[0]
        ref = wide.iloc[nearest]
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
