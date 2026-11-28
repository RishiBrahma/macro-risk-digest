# Weekly Macro Risk Pulse — 2026-11-27

## AI Market Risk Synthesis

### 1. Executive Takeaway

Global market risk posture is defined by acute cross-asset fragility, with the Nifty 50 locked deep inside an HMM Stress Regime (98.9% probability) alongside US and Indian implied volatilities holding above their 90th and 80th five-year percentiles, respectively. A bull-flattening US yield curve led by parallel level compression (-10.8 bps), juxtaposed against US High Yield OAS hovering at its 96.5th percentile, points to macroeconomic defensive positioning rather than benign easing. Crucially, a violent correlation breakdown between the S&P 500 and Nifty 50 (-0.51 shift to -0.52) invalidates standard multi-asset diversification assumptions, exposing global equity books to unexpected basis risk.

---

### 2. Chart-by-Chart Signal Breakdown

* **Nifty 50 Regime Timeline:** The 3-state HMM indicates persistent tail risk with a 98.9% probability of remaining in the Stress Regime (and a 92.1% next-day persistence expectation), signaling that recent index velocity masks severe underlying regime instability.
* **Volatility Snapshot:** Both US VIX (23.81; 91.6th percentile) and India VIX (16.55; 81.8th percentile) remain structurally elevated, while negative 20-day realized vs. 5-day GARCH spreads (-6.16% for S&P 500, -2.26% for Nifty) confirm that realized volatility is cooling faster than options pricing dictates.
* **US Yield Curve & PCA:** A downward curve shift led by the back end (10Y/30Y down 7 bps) was 88.8% driven by PC1 Level (-10.8 bps), while tight-to-historical credit spreads (HY OAS at 3.77%, IG OAS at 0.99%, both in top-decile percentiles) heighten vulnerability to sudden duration-spread decompression shocks.
* **Cross-Asset Correlation Breakdown:** A severe correlation alert triggered between the Nifty 50 and S&P 500, swinging from a neutral 1-year baseline (-0.01) to an inverted 30-day print (-0.52), disrupting conventional global risk-beta hedging.

---

### 3. Next Week's Risk Watchlist

1. **Nifty HMM De-escalation:** Watch for the next-day probability to transition into *Elevated Caution* (currently 0.9%) or *Stress* dropping below 80% before adjusting gross equity exposure.
2. **Credit Spread Breakout:** Monitor US HY OAS at 3.77%; any breach above 4.00% will confirm credit contagion and broad-based market deleveraging.
3. **Cross-Border Equity Beta Re-convergence:** Track the 30-day Nifty/S&P correlation for mean reversion toward zero to re-establish reliable international portfolio hedges.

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
