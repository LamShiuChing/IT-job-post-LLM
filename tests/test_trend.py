from datetime import date
import numpy as np
import pandas as pd
import pytest

from src.trend import (
    fit_linear_trend,
    extrapolate_linear,
    pre_chatgpt_residual,
    TREND_WINDOW_START,
    TREND_WINDOW_END,
)


def test_trend_window_constants():
    assert TREND_WINDOW_START == date(2020, 3, 1)
    assert TREND_WINDOW_END == date(2022, 11, 29)


def _synthetic_series(slope_per_day: float, intercept: float) -> pd.Series:
    idx = pd.date_range("2020-01-01", "2026-03-27", freq="D")
    days = (idx - pd.Timestamp("2020-01-01")).days.to_numpy()
    values = intercept + slope_per_day * days
    return pd.Series(values, index=idx, name="software_dev")


def test_fit_linear_trend_recovers_slope_and_intercept():
    s = _synthetic_series(slope_per_day=0.1, intercept=5.0)
    slope, intercept = fit_linear_trend(
        s, window_start=TREND_WINDOW_START, window_end=TREND_WINDOW_END
    )
    assert slope == pytest.approx(0.1, rel=1e-6)
    assert intercept == pytest.approx(5.0, rel=1e-6)


def test_extrapolate_linear_returns_expected_value():
    slope, intercept = 0.1, 5.0
    value = extrapolate_linear(
        slope=slope,
        intercept=intercept,
        origin=date(2020, 1, 1),
        target=date(2021, 1, 1),
    )
    assert value == pytest.approx(5.0 + 0.1 * 366)


def test_pre_chatgpt_residual_on_perfect_linear_is_zero():
    s = _synthetic_series(slope_per_day=0.1, intercept=5.0)
    residual = pre_chatgpt_residual(s, target=date(2026, 3, 27))
    assert residual == pytest.approx(0.0, abs=1e-6)


def test_pre_chatgpt_residual_detects_break():
    s = _synthetic_series(slope_per_day=0.1, intercept=5.0).copy()
    post_idx = s.index >= pd.Timestamp("2022-12-01")
    s.loc[post_idx] = s.loc[post_idx] - 50.0
    residual = pre_chatgpt_residual(s, target=date(2026, 3, 27))
    assert residual == pytest.approx(-50.0, abs=1e-6)


def test_fit_linear_trend_rejects_empty_window():
    idx = pd.date_range("2023-01-01", "2023-12-31", freq="D")
    s = pd.Series(range(len(idx)), index=idx, dtype=float)
    with pytest.raises(ValueError, match="no data in trend window"):
        fit_linear_trend(
            s, window_start=TREND_WINDOW_START, window_end=TREND_WINDOW_END
        )
