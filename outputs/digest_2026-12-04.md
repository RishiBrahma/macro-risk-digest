# Weekly Macro Risk Pulse — 2026-12-04

## AI Market Risk Synthesis

### Executive Takeaway
Global macro risk remains heavily skewed to the downside, underscored by the Nifty 50 locking into a categorical Stress Regime (100.0% probability) alongside elevated US implied volatility (87.2th percentile). Fixed income absorbed a severe front-end bear flattening driven by a +29.5 bps Level shift, tightening financial conditions while credit spreads remain historically tight. Concurrently, severe cross-asset correlation breakdowns—most notably between US and Indian equities—signal that standard diversification and hedging assumptions are actively failing.

---

### Chart-by-Chart Signal Breakdown
* **Chart 1 (Nifty 50 HMM Regime Timeline):** The index is locked in Regime 2 (Stress Regime) with 100.0% current state probability and a 92.4% next-day persistence probability, confirming that recent upward price action is a fragile bear-market bounce rather than a structural risk-on recovery.
* **Chart 2 (Volatility Dynamics):** US VIX (21.67; 87.2th percentile) and India VIX (15.06; 68.4th percentile) reflect asymmetric macro caution; while negative vol spreads (GARCH 5D below realized 20D by -8.22% for S&P 500 and -1.84% for Nifty) point to volatility mean-reversion, absolute hedging costs remain elevated.
* **Chart 3 (US Yield Curve & PCA):** A front-end-led selloff (+17.0 bps on 2Y, +18.0 bps on 5Y) drove a bear flattening (Slope: -4.0 bps), with PC1 (Level) driving 88.7% of total curve variance (+29.5 bps factor move); this sharp liquidity withdrawal contrasts sharply with tight US HY OAS (3.48%, 90.3rd percentile), signaling credit complacency.
* **Chart 4 (Cross-Asset Correlation Breakdown):** Three critical pairs breached the $\pm0.35$ dislocation threshold, highlighted by a collapse in Nifty 50 vs. S&P 500 rolling correlation to -0.49 (a -0.49 shift vs. 252D), alongside regime flips in USD/INR (+0.38 shift to +0.17) and Gold (-0.36 shift to -0.19), neutralizing standard macro hedges.

---

### Next Week's Risk Watchlist
1. **Nifty HMM Stress Persistence:** Monitor whether the next-day transition probability out of Stress Regime drops below 80.0%, indicating genuine volatility dampening.
2. **Rates Spillover to Credit:** Track whether the front-end yield surge (2Y at 4.86%, 5Y at 4.92%) triggers an overdue spread-widening shock in US HY OAS off its tight 90.3rd percentile base.
3. **Correlation Normalization:** Watch for mean-reversion in the Nifty vs. S&P 500 correlation (-0.49); failure to revert implies continued idiosyncratic emerging-market divergence and cross-border basis risk.

---

## 1. Market Regime Meter: RED — Stress Regime

Our 3-state Gaussian Hidden Markov Model (trained on Nifty 50 5-day returns and 10-day realized volatility) currently places Indian equities in **Stress Regime**.

* **State Probabilities:** Low-Vol Risk-On: `0.0%` | Elevated Caution: `0.0%` | Stress: `100.0%`
* **Next-Day Stress Transition Probability:** `92.4%`

![Nifty 50 Regime Timeline](charts/01_regime_timeline.png)

---

## 2. Volatility & Tail-Risk Snapshot

| Metric | Latest / Forecast | Baseline / 5Y Context | Spread / Signal |
| :--- | :---: | :---: | :---: |
| **Nifty 50 GARCH(1,1) 5D Vol** | 13.64% | 15.47% (20D Realized) | -1.84% |
| **S&P 500 GARCH(1,1) 5D Vol** | 19.55% | 27.76% (20D Realized) | -8.22% |
| **India VIX** | 15.06 | 68.4th 5Y Percentile | — |
| **US VIX** | 21.67 | 87.2th 5Y Percentile | — |

![Volatility Snapshot](charts/02_volatility_snapshot.png)

---

## 3. Rates & Credit Stress

Decomposing this week's US Treasury yield curve moves via Principal Component Analysis shows **Level** (`+29.5 bps`) was the primary driver.

* **Weekly Yield Moves (bps):** 2Y `+17.0` | 5Y `+18.0` | 10Y `+14.0` | 30Y `+9.0`
* **PCA Decomposition (bps):** Level `+29.5` | Slope `-4.0` | Curvature `+1.5`
* **US High-Yield Credit Spread (HY OAS):** `3.48%` (-20.0 bps WoW | `90.3th` 5Y percentile)
* **US Investment-Grade Spread (IG OAS):** `0.93%` (-4.0 bps WoW | `74.9th` 5Y percentile)

![US Yield Curve & PCA](charts/03_yield_curve_pca.png)

---

## 4. Cross-Asset Diversification Monitor

Tracking 30-day rolling correlations against their 1-year (252-day) baseline across Nifty 50, S&P 500, Gold, USD/INR, and Brent Crude:

- **NIFTY50 vs SP500:** 30D corr `-0.49` vs 252D `-0.01` (**-0.49 shift**)
- **NIFTY50 vs USD_INR:** 30D corr `+0.17` vs 252D `-0.22` (**+0.38 shift**)
- **NIFTY50 vs GOLD:** 30D corr `-0.19` vs 252D `+0.17` (**-0.36 shift**)

![Correlation Breakdown Heatmap](charts/04_correlation_heatmap.png)

---

*Disclaimer: This digest is generated for educational and quantitative risk-analytics purposes only. It does not constitute investment advice, securities recommendations, or SEBI-registered advisory services.*
