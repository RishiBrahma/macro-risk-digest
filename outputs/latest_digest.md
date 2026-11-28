# Weekly Macro Risk Pulse — 2026-11-27

> **Executive Takeaway:** *[Write 2–3 crisp sentences here on Sunday synthesizing what moved markets this week and what risk managers should watch next week.]*

---

## 1. Market Regime Meter: RED — Stress Regime

Our 3-state Gaussian Hidden Markov Model (trained on Nifty 50 5-day returns and 10-day realized volatility) currently places Indian equities in **Stress Regime**.

* **State Probabilities:** Low-Vol Risk-On: `0.2%` | Elevated Caution: `0.9%` | Stress: `98.9%`
* **Next-Day Stress Transition Probability:** `92.1%`

![Nifty 50 Regime Timeline](charts/01_regime_timeline.png)

---

## 2. Volatility & Tail-Risk Snapshot

| Metric | Latest / Forecast | Baseline / 5Y Context | Spread / Signal |
| :--- | :---: | :---: | :---: |
| **Nifty 50 GARCH(1,1) 5D Vol** | 14.8% | 17.06% (20D Realized) | -2.26% |
| **S&P 500 GARCH(1,1) 5D Vol** | 25.79% | 31.95% (20D Realized) | -6.16% |
| **India VIX** | 16.55 | 81.8th 5Y Percentile | — |
| **US VIX** | 23.81 | 91.6th 5Y Percentile | — |

![Volatility Snapshot](charts/02_volatility_snapshot.png)

---

## 3. Rates & Credit Stress

Decomposing this week's US Treasury yield curve moves via Principal Component Analysis shows **Level** (`-10.8 bps`) was the primary driver.

* **Weekly Yield Moves (bps):** 2Y `-2.0` | 5Y `-6.0` | 10Y `-7.0` | 30Y `-7.0`
* **PCA Decomposition (bps):** Level `-10.8` | Slope `-4.5` | Curvature `-1.0`
* **US High-Yield Credit Spread (HY OAS):** `3.77%` (+1.0 bps WoW | `96.5th` 5Y percentile)
* **US Investment-Grade Spread (IG OAS):** `0.99%` (+1.0 bps WoW | `87.1th` 5Y percentile)

![US Yield Curve & PCA](charts/03_yield_curve_pca.png)

---

## 4. Cross-Asset Diversification Monitor

Tracking 30-day rolling correlations against their 1-year (252-day) baseline across Nifty 50, S&P 500, Gold, USD/INR, and Brent Crude:

- **NIFTY50 vs SP500:** 30D corr `-0.52` vs 252D `-0.01` (**-0.51 shift**)

![Correlation Breakdown Heatmap](charts/04_correlation_heatmap.png)

---

*Disclaimer: This digest is generated for educational and quantitative risk-analytics purposes only. It does not constitute investment advice, securities recommendations, or SEBI-registered advisory services.*
