# Weekly Macro Risk Pulse — 2026-12-11

## AI Market Risk Synthesis

### Executive Takeaway
Global risk posture is deteriorating rapidly under the surface as US high-yield spreads spike to the 97.3rd percentile alongside elevated US equity volatility (VIX at the 89.8th percentile). While the Nifty 50 has nominally rallied, its underlying regime dynamics indicate a 99.9% conditional probability of transitioning into the Stress Regime, exposing long positions to imminent tail risk. Compounding this fragility, historical cross-asset relationships have broken down, severely impairing traditional diversification and portfolio hedges.

### Chart-by-Chart Signal Breakdown
* **Chart 1 (Nifty 50 Regime Timeline):** Although currently mapped to *Elevated Caution* (59.4% probability), the model flags an alarming 99.9% probability of shifting into the *Stress Regime* (35.2% state mass) on the next trading day, indicating severe structural fragility beneath the surface rally.
* **Chart 2 (Volatility Snapshot):** GARCH(1,1) 5-day forecasts (Nifty: 12.87%; S&P 500: 20.67%) remain deeply inverted below 20-day realized volatility (15.91% and 27.85%), while US VIX (23.25, 89.8th percentile) signals elevated global macro anxiety that India VIX (14.85, 66.6th percentile) has yet to fully price in.
* **Chart 3 (US Yield Curve & PCA):** A downward curve shift led by the Level factor (-11.4 bps; 88.8% variance explained) and Slope flattening (-5.3 bps; 10Y fell -8 bps vs. 2Y down -1 bp) coincided with severe credit deterioration, as US HY OAS widened +21 bps to 3.76% (97.3rd percentile).
* **Chart 4 (Correlation Breakdown):** Two pairs breached the ±0.35 shift alert: Nifty vs. S&P 500 decoupled into negative territory (30D correlation of -0.39 vs. 0.00 252D; -0.39 shift), and Nifty vs. USD/INR flipped positive (from -0.20 to +0.20; +0.40 shift), nullifying standard FX-equity diversification benefits.

### Next Week's Risk Watchlist
1. **HMM Transition to Stress:** Monitor for index confirmation of the 99.9% probability flip into the *Stress Regime*, accompanied by an India VIX spike toward its 80th percentile.
2. **High-Yield Spread Contagion:** Track whether US HY OAS pushes past 4.00% after this week's +21 bps widening, signaling forced liquidations and credit-driven equity de-risking.
3. **FX-Equity Correlation Persistence:** Gauge if the positive Nifty/USD_INR correlation (+0.20) persists, requiring re-estimation of beta and unhedged INR cross-asset exposure limits.

---

## 1. Market Regime Meter: AMBER — Elevated Caution

Our 3-state Gaussian Hidden Markov Model (trained on Nifty 50 5-day returns and 10-day realized volatility) currently places Indian equities in **Elevated Caution**.

* **State Probabilities:** Low-Vol Risk-On: `5.4%` | Elevated Caution: `59.4%` | Stress: `35.2%`
* **Next-Day Stress Transition Probability:** `99.9%`

![Nifty 50 Regime Timeline](charts/01_regime_timeline.png)

---

## 2. Volatility & Tail-Risk Snapshot

| Metric | Latest / Forecast | Baseline / 5Y Context | Spread / Signal |
| :--- | :---: | :---: | :---: |
| **Nifty 50 GARCH(1,1) 5D Vol** | 12.87% | 15.91% (20D Realized) | -3.04% |
| **S&P 500 GARCH(1,1) 5D Vol** | 20.67% | 27.85% (20D Realized) | -7.18% |
| **India VIX** | 14.85 | 66.6th 5Y Percentile | — |
| **US VIX** | 23.25 | 89.8th 5Y Percentile | — |

![Volatility Snapshot](charts/02_volatility_snapshot.png)

---

## 3. Rates & Credit Stress

Decomposing this week's US Treasury yield curve moves via Principal Component Analysis shows **Level** (`-11.4 bps`) was the primary driver.

* **Weekly Yield Moves (bps):** 2Y `-1.0` | 5Y `-7.0` | 10Y `-8.0` | 30Y `-7.0`
* **PCA Decomposition (bps):** Level `-11.4` | Slope `-5.3` | Curvature `-2.4`
* **US High-Yield Credit Spread (HY OAS):** `3.76%` (+21.0 bps WoW | `97.3th` 5Y percentile)
* **US Investment-Grade Spread (IG OAS):** `0.97%` (+3.0 bps WoW | `84.9th` 5Y percentile)

![US Yield Curve & PCA](charts/03_yield_curve_pca.png)

---

## 4. Cross-Asset Diversification Monitor

Tracking 30-day rolling correlations against their 1-year (252-day) baseline across Nifty 50, S&P 500, Gold, USD/INR, and Brent Crude:

- **NIFTY50 vs USD_INR:** 30D corr `+0.20` vs 252D `-0.20` (**+0.40 shift**)
- **NIFTY50 vs SP500:** 30D corr `-0.39` vs 252D `+0.00` (**-0.39 shift**)

![Correlation Breakdown Heatmap](charts/04_correlation_heatmap.png)

---

*Disclaimer: This digest is generated for educational and quantitative risk-analytics purposes only. It does not constitute investment advice, securities recommendations, or SEBI-registered advisory services.*
