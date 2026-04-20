from datetime import date
import numpy as np
import pandas as pd


TREND_ORIGIN: date = date(2020, 1, 1)
TREND_WINDOW_START: date = date(2020, 3, 1)
TREND_WINDOW_END: date = date(2022, 11, 29)


def _days_since_origin(d: date, origin: date = TREND_ORIGIN) -> int:
    return (d - origin).days


def fit_linear_trend(
    series: pd.Series,
    window_start: date,
    window_end: date,
) -> tuple[float, float]:
    start = pd.Timestamp(window_start)
    end = pd.Timestamp(window_end)
    mask = (series.index >= start) & (series.index <= end)
    window = series.loc[mask].dropna()
    if window.empty:
        raise ValueError("no data in trend window")
    days = np.array(
        [(ts.date() - TREND_ORIGIN).days for ts in window.index],
        dtype=float,
    )
    slope, intercept = np.polyfit(days, window.to_numpy(dtype=float), deg=1)
    return float(slope), float(intercept)


def extrapolate_linear(
    slope: float,
    intercept: float,
    origin: date,
    target: date,
) -> float:
    return intercept + slope * (target - origin).days


def pre_chatgpt_residual(series: pd.Series, target: date) -> float:
    slope, intercept = fit_linear_trend(
        series,
        window_start=TREND_WINDOW_START,
        window_end=TREND_WINDOW_END,
    )
    extrapolated = extrapolate_linear(
        slope=slope,
        intercept=intercept,
        origin=TREND_ORIGIN,
        target=target,
    )
    target_ts = pd.Timestamp(target)
    if target_ts in series.index:
        actual = float(series.loc[target_ts])
    else:
        nearest = series.index.get_indexer([target_ts], method="nearest")[0]
        actual = float(series.iloc[nearest])
    return actual - extrapolated
