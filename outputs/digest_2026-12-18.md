# Weekly Macro Risk Pulse — 2026-12-18

## AI Market Risk Synthesis

### 1. Executive Takeaway
Emerging and developed markets exhibit diverging risk dynamics, with the Nifty 50 anchored in an "Elevated Caution" regime while US fixed income absorbs an aggressive bear-steepening shock driven by level factor shifts (+19.2 bps). Although forward-looking equity volatility forecasts are cooling below trailing realized levels across both regions, credit markets remain tightly stretched, with US High Yield OAS compressed at the 95.9th percentile. Concurrently, severe cross-asset correlation dislocations—highlighted by a sharp inversion between the Nifty and S&P 500 alongside a spike in equity-FX co-movement—materially impair standard multi-asset portfolio diversification.

### 2. Chart-by-Chart Signal Breakdown
* **Chart 1 (Nifty 50 HMM Regime):** The index resides in "Elevated Caution" (62.1% probability vs. 37.7% Risk-On), reflecting post-rebound vulnerability with an active 5.1% next-day conditional probability of transitioning into the Stress regime.
* **Chart 2 (Volatility Snapshot):** GARCH(1,1) 5-day forecasts indicate volatility compression relative to 20-day realized baselines for both Nifty (-3.21% spread) and the S&P 500 (-2.83% spread), while implied vol prints sit in median bands (India VIX at 55.4th percentile; US VIX at 60.4th percentile).
* **Chart 3 (US Yield Curve & PCA):** Rates exhibited a pronounced bear steepening led by the long end (30Y up +12.0 bps to 5.38%), with PCA attributing the move almost entirely to the Level factor (+19.2 bps, 88.8% variance explained) and Slope (+5.1 bps), tightening macro liquidity.
* **Chart 4 (Cross-Asset Correlation Breakdown):** Significant diversification breakdowns breached the 0.35 threshold: Nifty vs. USD/INR flipped positive (shift of +0.52 to 0.32), Nifty vs. Gold rotated negative (-0.42 shift to -0.25), and Nifty vs. S&P 500 decoupled completely (-0.36 shift to -0.36).

### 3. Next Week's Risk Watchlist
1. **HMM Transition to Stress:** Monitor if Nifty's daily transition probability into "Stress Regime" breaches 10% (from 5.1%), signalling systemic domestic de-risking.
2. **US 30Y Treasury Yield Threshold:** Track whether the US 30Y breaks above 5.40%, which would accelerate duration-driven multiple compression in equity books.
3. **Persistent FX-Equity Correlation:** Watch for sustained positive correlation (>0.30) between Nifty and USD/INR; continuation impairs unhedged foreign portfolio performance during equity drawdowns.

---

## 1. Market Regime Meter: AMBER — Elevated Caution

Our 3-state Gaussian Hidden Markov Model (trained on Nifty 50 5-day returns and 10-day realized volatility) currently places Indian equities in **Elevated Caution**.

* **State Probabilities:** Low-Vol Risk-On: `37.7%` | Elevated Caution: `62.1%` | Stress: `0.2%`
* **Next-Day Stress Transition Probability:** `5.1%`

![Nifty 50 Regime Timeline](charts/01_regime_timeline.png)

---

## 2. Volatility & Tail-Risk Snapshot

| Metric | Latest / Forecast | Baseline / 5Y Context | Spread / Signal |
| :--- | :---: | :---: | :---: |
| **Nifty 50 GARCH(1,1) 5D Vol** | 11.79% | 15.0% (20D Realized) | -3.21% |
| **S&P 500 GARCH(1,1) 5D Vol** | 23.53% | 26.36% (20D Realized) | -2.83% |
| **India VIX** | 14.16 | 55.4th 5Y Percentile | — |
| **US VIX** | 17.39 | 60.4th 5Y Percentile | — |

![Volatility Snapshot](charts/02_volatility_snapshot.png)

---

## 3. Rates & Credit Stress

Decomposing this week's US Treasury yield curve moves via Principal Component Analysis shows **Level** (`+19.2 bps`) was the primary driver.

* **Weekly Yield Moves (bps):** 2Y `+7.0` | 5Y `+9.0` | 10Y `+11.0` | 30Y `+12.0`
* **PCA Decomposition (bps):** Level `+19.2` | Slope `+5.1` | Curvature `-1.3`
* **US High-Yield Credit Spread (HY OAS):** `3.71%` (-9.0 bps WoW | `95.9th` 5Y percentile)
* **US Investment-Grade Spread (IG OAS):** `0.99%` (+0.0 bps WoW | `88.5th` 5Y percentile)

![US Yield Curve & PCA](charts/03_yield_curve_pca.png)

---

## 4. Cross-Asset Diversification Monitor

Tracking 30-day rolling correlations against their 1-year (252-day) baseline across Nifty 50, S&P 500, Gold, USD/INR, and Brent Crude:

- **NIFTY50 vs USD_INR:** 30D corr `+0.32` vs 252D `-0.20` (**+0.52 shift**)
- **NIFTY50 vs GOLD:** 30D corr `-0.25` vs 252D `+0.18` (**-0.42 shift**)
- **NIFTY50 vs SP500:** 30D corr `-0.36` vs 252D `-0.00` (**-0.36 shift**)

![Correlation Breakdown Heatmap](charts/04_correlation_heatmap.png)

---

*Disclaimer: This digest is generated for educational and quantitative risk-analytics purposes only. It does not constitute investment advice, securities recommendations, or SEBI-registered advisory services.*
