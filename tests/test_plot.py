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


def test_render_it_subsector_multiples_writes_png(tmp_path):
    import pandas as pd
    from src.plot import render_it_subsector_multiples, IT_SUBSECTOR_STYLE

    assert set(IT_SUBSECTOR_STYLE.keys()) == {
        "software_dev", "it_infra", "it_systems", "data_analytics",
    }

    idx = pd.date_range("2020-01-01", "2026-03-27", freq="D")
    cols = list(IT_SUBSECTOR_STYLE.keys())
    panel = pd.DataFrame(
        {c: [float(i) for i in range(len(idx))] for c in cols},
        index=idx,
    )
    panels = {cc: panel.copy() for cc in ["US", "UK", "CA", "DE"]}
    out = tmp_path / "linkedin_chart_v2.png"

    render_it_subsector_multiples(
        panels,
        out_path=out,
        title="Within IT",
        subtitle="subtitle",
    )

    assert out.exists()
    assert out.stat().st_size > 50_000


def test_it_subsector_style_has_software_dev_bold_red():
    from src.plot import IT_SUBSECTOR_STYLE
    assert IT_SUBSECTOR_STYLE["software_dev"]["color"] == "#d62728"
    assert IT_SUBSECTOR_STYLE["software_dev"]["linewidth"] >= 2.0
