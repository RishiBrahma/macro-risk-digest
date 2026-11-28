# src/charts.py

import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")  # Headless mode (needed for cloud automation in Step 4)

import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import seaborn as sns
import numpy as np
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "market_data.parquet"
OUT_DIR = BASE_DIR / "outputs"
CHART_DIR = OUT_DIR / "charts"

# Institutional color palette
NAVY = "#1B365D"
SLATE = "#5B6770"
TEAL = "#2A9D8F"
AMBER = "#E9A825"
CRIMSON = "#C0392B"
LIGHT_GRAY = "#E5E7EB"


def apply_style():
    """Applies a clean, publication-grade theme across all charts."""
    plt.rcParams.update({
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "axes.edgecolor": "#CCCCCC",
        "axes.grid": True,
        "grid.color": LIGHT_GRAY,
        "grid.linestyle": "--",
        "grid.alpha": 0.7,
        "font.sans-serif": ["DejaVu Sans", "Arial"],
        "axes.titlesize": 13,
        "axes.titleweight": "bold",
        "axes.labelsize": 10,
        "xtick.labelsize": 9,
        "ytick.labelsize": 9,
    })


def add_footer(fig, as_of_date: str, source_text: str):
    """Adds a clean institutional source footer to the bottom of each figure."""
    fig.text(
        0.01, 0.01,
        f"As of {as_of_date} | Source: {source_text} | Macro Risk Digest",
        fontsize=8, color=SLATE, style="italic"
    )


def plot_regime_timeline(regime_df: pd.DataFrame, as_of_date: str):
    """Chart 1: Nifty 50 price overlaid with HMM Volatility Regimes (last 2 years)."""
    recent = regime_df.tail(504).copy()  # ~2 years of trading days

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(recent.index, recent["price"], color=NAVY, linewidth=1.8, label="Nifty 50")

    y_min, y_max = recent["price"].min() * 0.96, recent["price"].max() * 1.04
    ax.set_ylim(y_min, y_max)

    regime_styles = [
        (0, TEAL, "Low-Vol Risk-On"),
        (1, AMBER, "Elevated Caution"),
        (2, CRIMSON, "Stress Regime"),
    ]
    for rid, color, label in regime_styles:
        ax.fill_between(
            recent.index, y_min, y_max,
            where=(recent["regime_id"] == rid),
            color=color, alpha=0.18, label=label, step="mid"
        )

    ax.set_title("Nifty 50 Market Regime Timeline (3-State Gaussian HMM)", loc="left", pad=12)
    ax.set_ylabel("Index Level")
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b '%y"))
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(loc="upper left", frameon=True, facecolor="white", edgecolor=LIGHT_GRAY, ncol=4, fontsize=8.5)

    add_footer(fig, as_of_date, "Yahoo Finance, Internal HMM Model")
    plt.tight_layout(rect=[0, 0.04, 1, 1])
    fig.savefig(CHART_DIR / "01_regime_timeline.png", dpi=300)
    plt.close(fig)


def plot_volatility_snapshot(summary: dict, as_of_date: str):
    """Chart 2: GARCH 5D Forecast vs 20D Realized Vol + VIX 5Y Percentiles."""
    vol = summary["volatility"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.6))

    # Left panel: GARCH vs Realized Vol
    assets = ["NIFTY50", "SP500"]
    labels = ["Nifty 50", "S&P 500"]
    garch_vals = [vol[a]["garch_5d_forecast_vol_pct"] for a in assets]
    real_vals = [vol[a]["realized_20d_vol_pct"] for a in assets]

    x = np.arange(len(labels))
    width = 0.34
    bars1 = ax1.bar(x - width / 2, real_vals, width, label="20D Realized Vol", color=SLATE, alpha=0.85)
    bars2 = ax1.bar(x + width / 2, garch_vals, width, label="5D GARCH(1,1) Forecast", color=NAVY)

    for bars in (bars1, bars2):
        for bar in bars:
            h = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width() / 2, h + 0.3, f"{h:.1f}%", ha="center", va="bottom", fontsize=9)

    ax1.set_title("Annualized Volatility: Realized vs GARCH", loc="left", pad=10)
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels)
    ax1.set_ylabel("Annualized Volatility (%)")
    ax1.set_ylim(0, max(garch_vals + real_vals) * 1.25)
    ax1.spines[["top", "right"]].set_visible(False)
    ax1.legend(frameon=False, fontsize=8.5)

    # Right panel: VIX 5-Year Percentiles
    vix_labels = [
        f"India VIX\n({vol['INDIA_VIX']['latest']})",
        f"US VIX\n({vol['US_VIX']['latest']})"
    ]
    pcts = [vol["INDIA_VIX"]["percentile_5y"], vol["US_VIX"]["percentile_5y"]]
    bar_colors = [CRIMSON if p >= 75 else (AMBER if p >= 50 else TEAL) for p in pcts]

    ax2.barh(vix_labels, [100, 100], color=LIGHT_GRAY, height=0.45)
    ax2.barh(vix_labels, pcts, color=bar_colors, height=0.45)
    for idx, p in enumerate(pcts):
        ax2.text(min(p + 2, 92), idx, f"{p:.0f}th pct", va="center", fontweight="bold", fontsize=9.5, color=NAVY)

    ax2.set_title("Implied Volatility: 5-Year Percentile Rank", loc="left", pad=10)
    ax2.set_xlim(0, 108)
    ax2.set_xlabel("Percentile (0 = 5Y Low, 100 = 5Y High)")
    ax2.spines[["top", "right"]].set_visible(False)

    add_footer(fig, as_of_date, "Yahoo Finance, Student-t GARCH(1,1)")
    plt.tight_layout(rect=[0, 0.05, 1, 1])
    fig.savefig(CHART_DIR / "02_volatility_snapshot.png", dpi=300)
    plt.close(fig)


def plot_yield_curve_pca(df: pd.DataFrame, summary: dict, as_of_date: str):
    """Chart 3: US Yield Curve (Latest vs 1W Ago) + Weekly PCA Factor Moves."""
    yield_cols = ["US_2Y", "US_5Y", "US_10Y", "US_30Y"]
    tenors = ["2Y", "5Y", "10Y", "30Y"]

    latest_curve = df[yield_cols].iloc[-1].values
    prev_curve = df[yield_cols].iloc[-6].values
    pca_drivers = summary["rates_and_credit"]["weekly_pca_drivers_bps"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.6))

    # Left panel: Yield Curve Shift
    ax1.plot(tenors, prev_curve, marker="o", linestyle="--", color=SLATE, linewidth=1.6, label="1 Week Ago")
    ax1.plot(tenors, latest_curve, marker="o", color=NAVY, linewidth=2.2, label="Latest")

    for i, val in enumerate(latest_curve):
        ax1.text(i, val + 0.06, f"{val:.2f}%", ha="center", fontsize=8.5, color=NAVY, fontweight="bold")

    ax1.set_title("US Treasury Yield Curve (1-Week Shift)", loc="left", pad=10)
    ax1.set_ylabel("Yield (%)")
    y_lo = min(latest_curve.min(), prev_curve.min()) - 0.3
    y_hi = max(latest_curve.max(), prev_curve.max()) + 0.35
    ax1.set_ylim(y_lo, y_hi)
    ax1.spines[["top", "right"]].set_visible(False)
    ax1.legend(frameon=False, fontsize=8.5)

    # Right panel: PCA Weekly Drivers
    factors = ["Level", "Slope", "Curvature"]
    scores = [pca_drivers[f] for f in factors]
    colors = [CRIMSON if s > 0 else TEAL for s in scores]

    bars = ax2.bar(factors, scores, color=colors, width=0.5)
    ax2.axhline(0, color=SLATE, linewidth=1)
    for bar, s in zip(bars, scores):
        offset = 0.8 if s >= 0 else -1.8
        ax2.text(bar.get_x() + bar.get_width() / 2, s + offset, f"{s:+.1f} bps", ha="center", fontsize=9, fontweight="bold")

    ax2.set_title("Weekly Rate Move by PCA Factor (bps)", loc="left", pad=10)
    ax2.set_ylabel("Factor Score (bps)")
    max_abs = max(abs(min(scores)), abs(max(scores)), 10)
    ax2.set_ylim(-max_abs * 1.35, max_abs * 1.35)
    ax2.spines[["top", "right"]].set_visible(False)

    add_footer(fig, as_of_date, "FRED (Federal Reserve Economic Data), Yield Curve PCA")
    plt.tight_layout(rect=[0, 0.05, 1, 1])
    fig.savefig(CHART_DIR / "03_yield_curve_pca.png", dpi=300)
    plt.close(fig)


def plot_correlation_heatmap(corr_diff: pd.DataFrame, as_of_date: str):
    """Chart 4: Cross-Asset Correlation Shift Heatmap (30D minus 252D)."""
    fig, ax = plt.subplots(figsize=(7.5, 5.8))

    # Mask upper triangle so the matrix isn't repetitive
    mask = np.triu(np.ones_like(corr_diff, dtype=bool), k=1)

    sns.heatmap(
        corr_diff,
        mask=mask,
        annot=True,
        fmt="+.2f",
        cmap="RdBu_r",
        center=0,
        vmin=-0.8,
        vmax=0.8,
        linewidths=0.8,
        linecolor="white",
        cbar_kws={"label": "Correlation Shift (30D minus 252D)"},
        ax=ax,
    )

    ax.set_title("Cross-Asset Correlation Breakdown (30D vs 252D)", loc="left", pad=14)
    plt.xticks(rotation=30, ha="right")
    plt.yticks(rotation=0)

    add_footer(fig, as_of_date, "Yahoo Finance Log Returns | Flag threshold: +/- 0.35")
    plt.tight_layout(rect=[0, 0.05, 1, 1])
    fig.savefig(CHART_DIR / "04_correlation_heatmap.png", dpi=300)
    plt.close(fig)


def main():
    CHART_DIR.mkdir(parents=True, exist_ok=True)
    apply_style()

    df = pd.read_parquet(DATA_PATH)
    regime_df = pd.read_parquet(OUT_DIR / "regime_history.parquet")
    corr_diff = pd.read_csv(OUT_DIR / "corr_diff.csv", index_col=0)
    with open(OUT_DIR / "risk_summary.json", "r") as f:
        summary = json.load(f)

    as_of = summary["as_of_date"]

    print("Generating Chart 1: Regime Timeline...")
    plot_regime_timeline(regime_df, as_of)

    print("Generating Chart 2: Volatility Snapshot...")
    plot_volatility_snapshot(summary, as_of)

    print("Generating Chart 3: Yield Curve PCA...")
    plot_yield_curve_pca(df, summary, as_of)

    print("Generating Chart 4: Correlation Shift Heatmap...")
    plot_correlation_heatmap(corr_diff, as_of)

    print(f"\nSuccess! 4 publication-grade charts saved to: {CHART_DIR}")


if __name__ == "__main__":
    main()