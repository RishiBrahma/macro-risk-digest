# src/report_gen.py

import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
OUT_DIR = BASE_DIR / "outputs"


def build_digest_markdown(summary: dict) -> str:
    as_of = summary["as_of_date"]
    reg = summary["regime"]
    vol = summary["volatility"]
    rc = summary["rates_and_credit"]
    corr = summary["correlations"]

    # Traffic-light badge for the Regime Meter
    badges = {
        0: "GREEN — Low-Vol Risk-On",
        1: "AMBER — Elevated Caution",
        2: "RED — Stress Regime",
    }
    regime_badge = badges.get(reg["regime_id"], reg["current_regime"])

    # Format correlation alerts cleanly
    if corr["alert_count"] > 0:
        corr_lines = [
            f"- **{item['pair']}:** 30D corr `{item['corr_30d']:+.2f}` vs 252D `{item['corr_252d']:+.2f}` (**{item['shift']:+.2f} shift**)"
            for item in corr["alerts"]
        ]
        corr_section = "\n".join(corr_lines)
    else:
        top_lines = [
            f"- **{item['pair']}:** 30D `{item['corr_30d']:+.2f}` vs 252D `{item['corr_252d']:+.2f}` (shift `{item['shift']:+.2f}`)"
            for item in corr["top_3_shifts"]
        ]
        corr_section = (
            f"No asset pairs crossed the `±{corr['threshold']}` breakdown threshold this week. "
            "Largest observed shifts:\n" + "\n".join(top_lines)
        )

    # Identify dominant PCA driver
    pca_drivers = rc["weekly_pca_drivers_bps"]
    dominant_factor = max(pca_drivers, key=lambda k: abs(pca_drivers[k]))

    md = f"""# Weekly Macro Risk Pulse — {as_of}

> **Executive Takeaway:** *[Write 2–3 crisp sentences here on Sunday synthesizing what moved markets this week and what risk managers should watch next week.]*

---

## 1. Market Regime Meter: {regime_badge}

Our 3-state Gaussian Hidden Markov Model (trained on Nifty 50 5-day returns and 10-day realized volatility) currently places Indian equities in **{reg['current_regime']}**.

* **State Probabilities:** Low-Vol Risk-On: `{reg['state_probabilities_pct']['Low-Vol Risk-On']}%` | Elevated Caution: `{reg['state_probabilities_pct']['Elevated Caution']}%` | Stress: `{reg['state_probabilities_pct']['Stress Regime']}%`
* **Next-Day Stress Transition Probability:** `{reg['next_day_prob_to_stress_pct']}%`

![Nifty 50 Regime Timeline](charts/01_regime_timeline.png)

---

## 2. Volatility & Tail-Risk Snapshot

| Metric | Latest / Forecast | Baseline / 5Y Context | Spread / Signal |
| :--- | :---: | :---: | :---: |
| **Nifty 50 GARCH(1,1) 5D Vol** | {vol['NIFTY50']['garch_5d_forecast_vol_pct']}% | {vol['NIFTY50']['realized_20d_vol_pct']}% (20D Realized) | {vol['NIFTY50']['vol_spread_pct']:+.2f}% |
| **S&P 500 GARCH(1,1) 5D Vol** | {vol['SP500']['garch_5d_forecast_vol_pct']}% | {vol['SP500']['realized_20d_vol_pct']}% (20D Realized) | {vol['SP500']['vol_spread_pct']:+.2f}% |
| **India VIX** | {vol['INDIA_VIX']['latest']} | {vol['INDIA_VIX']['percentile_5y']}th 5Y Percentile | — |
| **US VIX** | {vol['US_VIX']['latest']} | {vol['US_VIX']['percentile_5y']}th 5Y Percentile | — |

![Volatility Snapshot](charts/02_volatility_snapshot.png)

---

## 3. Rates & Credit Stress

Decomposing this week's US Treasury yield curve moves via Principal Component Analysis shows **{dominant_factor}** (`{pca_drivers[dominant_factor]:+.1f} bps`) was the primary driver.

* **Weekly Yield Moves (bps):** 2Y `{rc['weekly_yield_move_bps']['US_2Y']:+.1f}` | 5Y `{rc['weekly_yield_move_bps']['US_5Y']:+.1f}` | 10Y `{rc['weekly_yield_move_bps']['US_10Y']:+.1f}` | 30Y `{rc['weekly_yield_move_bps']['US_30Y']:+.1f}`
* **PCA Decomposition (bps):** Level `{pca_drivers['Level']:+.1f}` | Slope `{pca_drivers['Slope']:+.1f}` | Curvature `{pca_drivers['Curvature']:+.1f}`
* **US High-Yield Credit Spread (HY OAS):** `{rc['credit_spreads']['US_HY_OAS']['latest_pct']}%` ({rc['credit_spreads']['US_HY_OAS']['weekly_change_bps']:+.1f} bps WoW | `{rc['credit_spreads']['US_HY_OAS']['percentile_5y']}th` 5Y percentile)
* **US Investment-Grade Spread (IG OAS):** `{rc['credit_spreads']['US_IG_OAS']['latest_pct']}%` ({rc['credit_spreads']['US_IG_OAS']['weekly_change_bps']:+.1f} bps WoW | `{rc['credit_spreads']['US_IG_OAS']['percentile_5y']}th` 5Y percentile)

![US Yield Curve & PCA](charts/03_yield_curve_pca.png)

---

## 4. Cross-Asset Diversification Monitor

Tracking 30-day rolling correlations against their 1-year (252-day) baseline across Nifty 50, S&P 500, Gold, USD/INR, and Brent Crude:

{corr_section}

![Correlation Breakdown Heatmap](charts/04_correlation_heatmap.png)

---

*Disclaimer: This digest is generated for educational and quantitative risk-analytics purposes only. It does not constitute investment advice, securities recommendations, or SEBI-registered advisory services.*
"""
    return md


def main():
    summary_path = OUT_DIR / "risk_summary.json"
    if not summary_path.exists():
        raise FileNotFoundError("risk_summary.json not found. Run src/models.py first.")

    with open(summary_path, "r") as f:
        summary = json.load(f)

    md_content = build_digest_markdown(summary)
    as_of = summary["as_of_date"]

    dated_path = OUT_DIR / f"digest_{as_of}.md"
    latest_path = OUT_DIR / "latest_digest.md"

    dated_path.write_text(md_content, encoding="utf-8")
    latest_path.write_text(md_content, encoding="utf-8")

    print(f"Success! Weekly newsletter draft saved to:\n  - {dated_path}\n  - {latest_path}")


if __name__ == "__main__":
    main()