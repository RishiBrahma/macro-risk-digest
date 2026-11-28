# Automated Macro & Regime-Shift Risk Monitor

An end-to-end automated market risk pipeline built in Python and scheduled via GitHub Actions. Every Friday after US market close, the system ingests global and Indian macro series, runs four quantitative risk models, renders institutional-grade visuals, and drafts a weekly risk briefing.

## Risk Models Implemented
* **Fat-Tail Volatility Forecasting (`arch`):** Student-t `GARCH(1,1)` 5-day ahead annualized volatility forecast for Nifty 50 and S&P 500 vs. 20-day realized volatility, paired with 5-year VIX percentile ranks.
* **Market Regime Detection (`hmmlearn`):** 3-state `GaussianHMM` trained on rolling 5-day log returns and 10-day realized volatility to classify markets into *Low-Vol Risk-On*, *Elevated Caution*, or *Stress Regime*, along with next-day stress transition probabilities.
* **Yield Curve Decomposition (`scikit-learn`):** Principal Component Analysis (PCA) on daily US Treasury yield changes (2Y, 5Y, 10Y, 30Y) separating weekly moves into **Level (PC1)**, **Slope (PC2)**, and **Curvature (PC3)** alongside US HY/IG credit spread (OAS) stress.
* **Cross-Asset Correlation Breakdown:** Tracks 30-day vs. 252-day rolling correlations across Nifty 50, S&P 500, Gold, USD/INR, and Brent Crude, flagging diversification breakdowns exceeding `±0.35`.

## Latest Automated Outputs
*Read the full auto-generated briefing here: [Latest Weekly Risk Digest](outputs/latest_digest.md)*

![Nifty 50 Regime Timeline](outputs/charts/01_regime_timeline.png)
![Volatility Snapshot](outputs/charts/02_volatility_snapshot.png)
![US Yield Curve PCA](outputs/charts/03_yield_curve_pca.png)
![Correlation Breakdown Heatmap](outputs/charts/04_correlation_heatmap.png)

## Architecture & Data Governance
`FRED API & Yahoo Finance` → `src/ingest.py` (calendar alignment, forward-fill, staleness & >20% outlier checks) → `data/market_data.parquet` → `src/models.py` → `src/charts.py` & `src/report_gen.py` → `GitHub Actions` (automated weekly commit).

## Model Limitations & Roadmap
* **Look-ahead / Refit Risk:** The HMM is refit on the full 5-year rolling window each week; state boundaries can shift slightly during extreme macro shocks.
* **Data Proxies:** India sovereign yields are excluded from v1 due to Yahoo Finance feed reliability; planned for v2 via RBI DBIE feeds.
* **Disclaimer:** Built strictly for quantitative risk analytics and educational purposes. Not investment advice.