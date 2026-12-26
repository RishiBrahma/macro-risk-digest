# Weekly Macro Risk Pulse — 2026-12-24

## AI Market Risk Synthesis

### Executive Takeaway
Global cross-asset markets reflect an environment of subdued implied volatility masking underlying structural macro fragility and historically wide credit spreads. Domestically, the Nifty 50 has shifted into an "Elevated Caution" regime (61.9% state probability), accompanied by severe cross-asset correlation breakdowns—notably decoupling from the S&P 500 and flipping positive against USD/INR. Meanwhile, US sovereign yields experienced a pure parallel upward shift driven entirely by the Level factor (+7.0 bps), requiring tight portfolio duration controls despite benign short-term stress indicators.

---

### Chart-by-Chart Signal Breakdown
* **Chart 1 (Nifty 50 HMM Regime):** The Gaussian HMM places the index in **Elevated Caution** (61.9% probability) versus **Low-Vol Risk-On** (37.9%), while next-day transition risk to the **Stress Regime** remains contained at 5.1%, indicating an unstable consolidation rather than acute liquidation.
* **Chart 2 (Volatility Surface):** Both India VIX (12.66, 30.1 percentile) and US VIX (14.82, 22.9 percentile) sit in the lower quartile of 5-year distributions; however, a negative GARCH-to-realized vol spread in the S&P 500 (-2.48%) points to an underpricing of realized equity turbulence.
* **Chart 3 (US Yield Curve & PCA):** A 3–4 bps rise across the US term structure was almost exclusively driven by a parallel Level shift (+7.0 bps; PC1 explains 88.8% of variance), leaving slope and curvature flat; despite weekly tightening, elevated credit spreads (HY OAS at the 92.2 percentile) flash late-cycle caution.
* **Chart 4 (Cross-Asset Correlations):** Macro hedging efficiency has deteriorated with 4 alert-level shifts (>|0.35|), headlined by Nifty 50 vs. USD/INR jumping +0.50 (30-day correlation flipping to +0.30 from -0.20) and Nifty 50 decoupling from the S&P 500 (-0.40 shift to -0.40).

---

### Next Week's Risk Watchlist
1. **HMM Transition to Stress:** An escalation in the Nifty 50 next-day stress transition probability above 15%, paired with India VIX crossing its median threshold (>15.0).
2. **Rates/Credit Divergence:** A renewed widening of US HY OAS above 3.75% alongside another parallel rate shock (PC1 Level > +10 bps), which would trigger re-pricing across risk assets.
3. **FX-Equity Beta Persistence:** Continued positive co-movement between Nifty 50 and USD/INR (30-day correlation holding > +0.25), which neutralizes standard unhedged currency diversification benefits.

---

## 1. Market Regime Meter: AMBER — Elevated Caution

Our 3-state Gaussian Hidden Markov Model (trained on Nifty 50 5-day returns and 10-day realized volatility) currently places Indian equities in **Elevated Caution**.

* **State Probabilities:** Low-Vol Risk-On: `37.9%` | Elevated Caution: `61.9%` | Stress: `0.2%`
* **Next-Day Stress Transition Probability:** `5.1%`

![Nifty 50 Regime Timeline](charts/01_regime_timeline.png)

---

## 2. Volatility & Tail-Risk Snapshot

| Metric | Latest / Forecast | Baseline / 5Y Context | Spread / Signal |
| :--- | :---: | :---: | :---: |
| **Nifty 50 GARCH(1,1) 5D Vol** | 12.43% | 12.51% (20D Realized) | -0.07% |
| **S&P 500 GARCH(1,1) 5D Vol** | 18.58% | 21.07% (20D Realized) | -2.48% |
| **India VIX** | 12.66 | 30.1th 5Y Percentile | — |
| **US VIX** | 14.82 | 22.9th 5Y Percentile | — |

![Volatility Snapshot](charts/02_volatility_snapshot.png)

---

## 3. Rates & Credit Stress

Decomposing this week's US Treasury yield curve moves via Principal Component Analysis shows **Level** (`+7.0 bps`) was the primary driver.

* **Weekly Yield Moves (bps):** 2Y `+4.0` | 5Y `+4.0` | 10Y `+3.0` | 30Y `+3.0`
* **PCA Decomposition (bps):** Level `+7.0` | Slope `-0.4` | Curvature `-0.3`
* **US High-Yield Credit Spread (HY OAS):** `3.55%` (-16.0 bps WoW | `92.2th` 5Y percentile)
* **US Investment-Grade Spread (IG OAS):** `0.96%` (-3.0 bps WoW | `82.7th` 5Y percentile)

![US Yield Curve & PCA](charts/03_yield_curve_pca.png)

---

## 4. Cross-Asset Diversification Monitor

Tracking 30-day rolling correlations against their 1-year (252-day) baseline across Nifty 50, S&P 500, Gold, USD/INR, and Brent Crude:

- **NIFTY50 vs USD_INR:** 30D corr `+0.30` vs 252D `-0.20` (**+0.50 shift**)
- **NIFTY50 vs GOLD:** 30D corr `-0.25` vs 252D `+0.18` (**-0.43 shift**)
- **NIFTY50 vs SP500:** 30D corr `-0.40` vs 252D `-0.00` (**-0.40 shift**)
- **SP500 vs BRENT_CRUDE:** 30D corr `+0.03` vs 252D `-0.32` (**+0.35 shift**)

![Correlation Breakdown Heatmap](charts/04_correlation_heatmap.png)

---

*Disclaimer: This digest is generated for educational and quantitative risk-analytics purposes only. It does not constitute investment advice, securities recommendations, or SEBI-registered advisory services.*
