from datetime import date
from pathlib import Path
import pandas as pd
from PIL import Image
from src.plot import render_small_multiples


def _fake_panel() -> pd.DataFrame:
    idx = pd.date_range("2020-01-01", "2026-04-16", freq="D")
    return pd.DataFrame({
        "software_dev": range(len(idx)),
        "nursing": [i * 0.5 for i in range(len(idx))],
        "retail": [i * 0.3 for i in range(len(idx))],
    }, index=idx)


def test_render_small_multiples_writes_png(tmp_path):
    panels = {c: _fake_panel() for c in ["US", "UK", "CA", "DE"]}
    out = tmp_path / "chart.png"
    render_small_multiples(panels, out_path=out, title="Test", subtitle="sub")
    assert out.exists()
    assert out.stat().st_size > 10_000


def test_render_small_multiples_dimensions(tmp_path):
    panels = {c: _fake_panel() for c in ["US", "UK", "CA", "DE"]}
    out = tmp_path / "chart.png"
    render_small_multiples(panels, out_path=out, title="Test", subtitle="sub")
    img = Image.open(out)
    assert img.size == (1200, 1200)
