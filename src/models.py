# src/models.py

import json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import percentileofscore
from arch import arch_model
from hmmlearn.hmm import GaussianHMM
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "market_data.parquet"
OUT_DIR = BASE_DIR / "outputs"


def run_garch_volatility(df: pd.DataFrame) -> dict:
    """Model 1: GARCH(1,1) Student-t 5-day volatility forecast + VIX percentiles."""
    results = {}

    for asset in ["NIFTY50", "SP500"]:
        # Multiply log returns by 100 for numerical stability in the GARCH optimizer
        log_ret_pct = np.log(df[asset] / df[asset].shift(1)).dropna() * 100

        model = arch_model(log_ret_pct, vol="Garch", p=1, q=1, dist="t")
        fit = model.fit(disp="off")

        # 5-day ahead average daily variance, annualized
        fcast = fit.forecast(horizon=5)
        fcast_vol_ann = float(np.sqrt(fcast.variance.iloc[-1].mean() * 252))

        # 20-day realized annualized volatility for comparison
        realized_vol_20d = float(log_ret_pct.tail(20).std() * np.sqrt(252))

        results[asset] = {
            "garch_5d_forecast_vol_pct": round(fcast_vol_ann, 2),
            "realized_20d_vol_pct": round(realized_vol_20d, 2),
            "vol_spread_pct": round(fcast_vol_ann - realized_vol_20d, 2),
        }

    # Add 5-year percentile ranks for India VIX and US VIX
    for vix_col in ["INDIA_VIX", "US_VIX"]:
        current_val = float(df[vix_col].iloc[-1])
        pct_rank = float(percentileofscore(df[vix_col].dropna(), current_val))
        results[vix_col] = {
            "latest": round(current_val, 2),
            "percentile_5y": round(pct_rank, 1),
        }

    return results


def run_hmm_regime(df: pd.DataFrame, asset: str = "NIFTY50") -> tuple[dict, pd.DataFrame]:
    """Model 2: 3-state Gaussian HMM classifying Calm, Caution, and Stress regimes."""
    log_ret = np.log(df[asset] / df[asset].shift(1))

    features = pd.DataFrame(index=df.index)
    features["ret_5d"] = log_ret.rolling(5).sum()
    features["vol_10d"] = log_ret.rolling(10).std() * np.sqrt(252)
    features = features.dropna()

    # Standardize features so returns and volatility are on the same scale
    scaler = StandardScaler()
    X = scaler.fit_transform(features[["ret_5d", "vol_10d"]])

    hmm = GaussianHMM(n_components=3, covariance_type="full", n_iter=300, random_state=42)
    hmm.fit(X)

    raw_states = hmm.predict(X)
    probs = hmm.predict_proba(X)

    # Sort states by mean volatility: 0 = Calm, 1 = Caution, 2 = Stress
    features["raw_state"] = raw_states
    vol_order = features.groupby("raw_state")["vol_10d"].mean().sort_values().index.tolist()
    state_map = {old_idx: new_idx for new_idx, old_idx in enumerate(vol_order)}
    label_map = {0: "Low-Vol Risk-On", 1: "Elevated Caution", 2: "Stress Regime"}

    features["regime_id"] = features["raw_state"].map(state_map)
    features["regime_label"] = features["regime_id"].map(label_map)
    features["price"] = df.loc[features.index, asset]

    # Latest regime and posterior probabilities
    latest_raw = raw_states[-1]
    latest_id = state_map[latest_raw]
    latest_probs = {
        label_map[state_map[i]]: round(float(probs[-1, i]) * 100, 1)
        for i in range(3)
    }

    # Probability of transitioning to Stress tomorrow from current state
    stress_raw_idx = vol_order[2]
    prob_to_stress = round(float(hmm.transmat_[latest_raw, stress_raw_idx]) * 100, 1)

    summary = {
        "asset": asset,
        "current_regime": label_map[latest_id],
        "regime_id": int(latest_id),
        "state_probabilities_pct": latest_probs,
        "next_day_prob_to_stress_pct": prob_to_stress,
    }

    return summary, features[["price", "ret_5d", "vol_10d", "regime_id", "regime_label"]]


def run_yield_curve_pca(df: pd.DataFrame) -> dict:
    """Model 3: PCA on daily US Treasury yield changes (Level, Slope, Curvature) + Credit OAS."""
    yield_cols = ["US_2Y", "US_5Y", "US_10Y", "US_30Y"]
    dy_bps = df[yield_cols].diff().dropna() * 100  # Daily change in basis points

    pca = PCA(n_components=3)
    pca.fit(dy_bps)

    # Ensure consistent sign orientation (PC1 positive average; PC2 steepening = +)
    components = pca.components_.copy()
    if components[0].mean() < 0:
        components[0] = -components[0]
    if (components[1, -1] - components[1, 0]) < 0:
        components[1] = -components[1]

    # Weekly (5-trading-day) yield change in bps projected onto Level, Slope, Curvature
    weekly_move_bps = (df[yield_cols].iloc[-1] - df[yield_cols].iloc[-6]) * 100
    factor_scores = components @ weekly_move_bps.values

    # Credit spread levels and 5-year percentiles
    credit = {}
    for col in ["US_HY_OAS", "US_IG_OAS"]:
        latest = float(df[col].iloc[-1])
        pct = float(percentileofscore(df[col].dropna(), latest))
        credit[col] = {
            "latest_pct": round(latest, 2),
            "weekly_change_bps": round(float((df[col].iloc[-1] - df[col].iloc[-6]) * 100), 1),
            "percentile_5y": round(pct, 1),
        }

    return {
        "variance_explained_pct": {
            "Level_PC1": round(float(pca.explained_variance_ratio_[0] * 100), 1),
            "Slope_PC2": round(float(pca.explained_variance_ratio_[1] * 100), 1),
            "Curvature_PC3": round(float(pca.explained_variance_ratio_[2] * 100), 1),
        },
        "weekly_yield_move_bps": {k: round(float(v), 1) for k, v in weekly_move_bps.items()},
        "weekly_pca_drivers_bps": {
            "Level": round(float(factor_scores[0]), 1),
            "Slope": round(float(factor_scores[1]), 1),
            "Curvature": round(float(factor_scores[2]), 1),
        },
        "credit_spreads": credit,
    }


def run_correlation_monitor(df: pd.DataFrame) -> tuple[dict, pd.DataFrame]:
    """Model 4: 30-day vs 252-day rolling correlation breakdown across asset classes."""
    assets = ["NIFTY50", "SP500", "GOLD", "USD_INR", "BRENT_CRUDE"]
    returns = np.log(df[assets] / df[assets].shift(1)).dropna()

    corr_30d = returns.tail(30).corr()
    corr_252d = returns.tail(252).corr()
    corr_diff = corr_30d - corr_252d

    alerts = []
    all_pairs = []

    for i in range(len(assets)):
        for j in range(i + 1, len(assets)):
            a1, a2 = assets[i], assets[j]
            diff_val = float(corr_diff.loc[a1, a2])
            pair_info = {
                "pair": f"{a1} vs {a2}",
                "corr_30d": round(float(corr_30d.loc[a1, a2]), 2),
                "corr_252d": round(float(corr_252d.loc[a1, a2]), 2),
                "shift": round(diff_val, 2),
            }
            all_pairs.append(pair_info)
            if abs(diff_val) >= 0.35:
                alerts.append(pair_info)

    # Sort by largest absolute shift
    all_pairs.sort(key=lambda x: abs(x["shift"]), reverse=True)
    alerts.sort(key=lambda x: abs(x["shift"]), reverse=True)

    summary = {
        "threshold": 0.35,
        "alert_count": len(alerts),
        "alerts": alerts,
        "top_3_shifts": all_pairs[:3],
    }

    return summary, corr_diff


def main():
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Data not found at {DATA_PATH}. Run src/ingest.py first.")

    df = pd.read_parquet(DATA_PATH)
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    print("Running Model 1: GARCH(1,1) Volatility & VIX Percentiles...")
    vol_summary = run_garch_volatility(df)

    print("Running Model 2: 3-State HMM Regime Classifier...")
    regime_summary, regime_df = run_hmm_regime(df, asset="NIFTY50")

    print("Running Model 3: Yield Curve PCA & Credit Spreads...")
    rates_summary = run_yield_curve_pca(df)

    print("Running Model 4: Cross-Asset Correlation Monitor...")
    corr_summary, corr_diff_df = run_correlation_monitor(df)

    # Bundle everything into one master JSON file for Step 3
    risk_summary = {
        "as_of_date": str(df.index.max().date()),
        "volatility": vol_summary,
        "regime": regime_summary,
        "rates_and_credit": rates_summary,
        "correlations": corr_summary,
    }

    with open(OUT_DIR / "risk_summary.json", "w") as f:
        json.dump(risk_summary, f, indent=2)

    # Save supporting tables for charting in Step 3
    regime_df.to_parquet(OUT_DIR / "regime_history.parquet")
    corr_diff_df.to_csv(OUT_DIR / "corr_diff.csv")

    print("\n=== WEEKLY RISK ENGINE COMPLETE ===")
    print(f"As of Date       : {risk_summary['as_of_date']}")
    print(f"Nifty 50 Regime  : {regime_summary['current_regime']} (Probabilities: {regime_summary['state_probabilities_pct']})")
    print(f"Nifty GARCH Vol  : {vol_summary['NIFTY50']['garch_5d_forecast_vol_pct']}% vs 20D Realized {vol_summary['NIFTY50']['realized_20d_vol_pct']}%")
    print(f"India VIX        : {vol_summary['INDIA_VIX']['latest']} ({vol_summary['INDIA_VIX']['percentile_5y']}th 5Y percentile)")
    print(f"US Yield PCA     : Level={rates_summary['weekly_pca_drivers_bps']['Level']} bps | Slope={rates_summary['weekly_pca_drivers_bps']['Slope']} bps")
    print(f"Correlation Flags: {corr_summary['alert_count']} pair(s) crossed +/-0.35 shift")
    print(f"\nSaved outputs to: {OUT_DIR}")


if __name__ == "__main__":
    main()