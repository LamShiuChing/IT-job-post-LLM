from unittest.mock import patch, MagicMock
import pandas as pd
import pytest

from src.ai_share import (
    AI_SHARE_CANDIDATE_URLS,
    probe_ai_share_dataset,
)


def test_candidate_urls_listed_in_order():
    assert len(AI_SHARE_CANDIDATE_URLS) >= 1
    for url in AI_SHARE_CANDIDATE_URLS:
        assert url.startswith("https://")


def test_probe_returns_none_when_all_404():
    def mock_get(url, timeout):
        resp = MagicMock()
        resp.status_code = 404
        resp.ok = False
        return resp

    with patch("src.ai_share.requests.get", side_effect=mock_get):
        result = probe_ai_share_dataset()

    assert result is None


def test_probe_returns_dataframe_on_first_success():
    csv_body = "date,ai_share\n2022-11-30,0.5\n2026-03-27,2.3\n"

    def mock_get(url, timeout):
        resp = MagicMock()
        if url == AI_SHARE_CANDIDATE_URLS[0]:
            resp.status_code = 200
            resp.ok = True
            resp.text = csv_body
        else:
            resp.status_code = 404
            resp.ok = False
        return resp

    with patch("src.ai_share.requests.get", side_effect=mock_get):
        result = probe_ai_share_dataset()

    assert isinstance(result, pd.DataFrame)
    assert "date" in result.columns
    assert "ai_share" in result.columns
    assert len(result) == 2


def test_probe_swallows_network_errors():
    import requests

    def mock_get(url, timeout):
        raise requests.exceptions.ConnectionError("simulated")

    with patch("src.ai_share.requests.get", side_effect=mock_get):
        result = probe_ai_share_dataset()

    assert result is None


@pytest.mark.network
def test_probe_runs_against_real_network():
    result = probe_ai_share_dataset()
    assert result is None or isinstance(result, pd.DataFrame)
