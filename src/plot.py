from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import pandas as pd
from src.milestones import MILESTONES, CHATGPT_LAUNCH


SECTOR_STYLE = {
    "software_dev": {"color": "#d62728", "linewidth": 2.2, "linestyle": "-",  "label": "Software Dev"},
    "nursing":      {"color": "#7f7f7f", "linewidth": 1.2, "linestyle": "-",  "label": "Nursing (control)"},
    "retail":       {"color": "#7f7f7f", "linewidth": 1.2, "linestyle": "--", "label": "Retail (control)"},
}

IT_SUBSECTOR_STYLE = {
    "software_dev":   {"color": "#d62728", "linewidth": 2.4, "linestyle": "-", "label": "Software Dev",      "zorder": 5},
    "it_infra":       {"color": "#1f77b4", "linewidth": 1.6, "linestyle": "-", "label": "IT Infra & Ops",    "zorder": 3},
    "it_systems":     {"color": "#ff7f0e", "linewidth": 1.6, "linestyle": "-", "label": "IT Systems",        "zorder": 3},
    "data_analytics": {"color": "#2ca02c", "linewidth": 1.6, "linestyle": "-", "label": "Data & Analytics",  "zorder": 3},
}

PANEL_ORDER = ["US", "UK", "CA", "DE"]


def _draw_milestones_and_baseline(ax, index_min, index_max) -> None:
    ax.axvspan(
        pd.Timestamp(CHATGPT_LAUNCH), index_max,
        color="#f5f0e1", alpha=0.5, zorder=0,
    )
    y_top = ax.get_ylim()[1]
    for m in MILESTONES:
        ts = pd.Timestamp(m["date"])
        if ts < index_min or ts > index_max:
            continue
        ax.axvline(ts, color="#bbbbbb", linewidth=0.6, zorder=1)
        if m["labeled"]:
            ax.text(
                ts, y_top, m["name"],
                rotation=90, fontsize=7,
                va="top", ha="right", color="#555555",
            )
    ax.axhline(0, color="black", linewidth=0.5)
    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))


def _draw_panel(ax, panel: pd.DataFrame, country: str) -> None:
    for sector, style in SECTOR_STYLE.items():
        if sector in panel.columns:
            ax.plot(panel.index, panel[sector], **style)
    _draw_milestones_and_baseline(ax, panel.index.min(), panel.index.max())
    ax.set_title(country, fontsize=12, loc="left", fontweight="bold")
    ax.grid(True, alpha=0.3)


def _draw_subsector_panel(ax, panel: pd.DataFrame, country: str) -> None:
    for sector, style in IT_SUBSECTOR_STYLE.items():
        if sector in panel.columns:
            ax.plot(panel.index, panel[sector], **style)
    _draw_milestones_and_baseline(ax, panel.index.min(), panel.index.max())
    ax.set_title(country, fontsize=12, loc="left", fontweight="bold")
    ax.grid(True, alpha=0.3)


def render_small_multiples(
    panels: dict[str, pd.DataFrame],
    out_path: Path,
    title: str,
    subtitle: str,
) -> None:
    fig, axes = plt.subplots(2, 2, figsize=(12, 12), dpi=100, sharex=True, sharey=True)
    for ax, country in zip(axes.flat, PANEL_ORDER):
        _draw_panel(ax, panels[country], country)
    handles, labels = axes.flat[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=3, frameon=False, fontsize=10)
    fig.suptitle(title, fontsize=16, fontweight="bold", y=0.98)
    fig.text(0.5, 0.945, subtitle, ha="center", fontsize=9, color="#555555")
    fig.supylabel("% change vs 2022-11-30 baseline", fontsize=10)
    fig.tight_layout(rect=[0.02, 0.05, 1, 0.93])
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=100)
    plt.close(fig)


def render_it_subsector_multiples(
    panels: dict[str, pd.DataFrame],
    out_path: Path,
    title: str,
    subtitle: str,
) -> None:
    fig, axes = plt.subplots(2, 2, figsize=(12, 12), dpi=100, sharex=True, sharey=True)
    for ax, country in zip(axes.flat, PANEL_ORDER):
        _draw_subsector_panel(ax, panels[country], country)
    handles, labels = axes.flat[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=4, frameon=False, fontsize=10)
    fig.suptitle(title, fontsize=16, fontweight="bold", y=0.98)
    fig.text(0.5, 0.945, subtitle, ha="center", fontsize=9, color="#555555")
    fig.supylabel("Δ vs 2022-11-30 (index points)", fontsize=10)
    fig.tight_layout(rect=[0.02, 0.05, 1, 0.93])
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=100)
    plt.close(fig)
