# src/ai_analyst.py

import json
import os
from pathlib import Path
from dotenv import load_dotenv
from PIL import Image
from google import genai


BASE_DIR = Path(__file__).resolve().parent.parent
OUT_DIR = BASE_DIR / "outputs"
CHART_DIR = OUT_DIR / "charts"

CHART_FILES = [
    "01_regime_timeline.png",
    "02_volatility_snapshot.png",
    "03_yield_curve_pca.png",
    "04_correlation_heatmap.png",
]


def load_api_key() -> str:
    env_path = BASE_DIR / ".env"
    load_dotenv(dotenv_path=env_path)
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found. Check your .env file or GitHub Secrets.")
    return api_key


def generate_ai_analysis(summary: dict, image_paths: list[Path]) -> str:
    client = genai.Client(api_key=load_api_key())

    prompt = f"""
You are a Senior Market Risk Manager writing a concise, institutional weekly risk briefing.
You are given 4 quantitative risk charts (attached in order: 1. Nifty 50 HMM Regime Timeline,
2. Volatility Snapshot, 3. US Yield Curve & PCA, 4. Cross-Asset Correlation Breakdown) along
with the exact underlying metrics in JSON below.

Exact Metrics (use these numbers so there are no chart-reading errors):
{json.dumps(summary, indent=2)}

Write a crisp, jargon-smart risk commentary in Markdown with exactly these 3 sections:
1. **Executive Takeaway:** 3 sharp sentences synthesizing the overall market risk posture this week.
2. **Chart-by-Chart Signal Breakdown:** One concise bullet per chart explaining what the visual pattern and numbers signal for portfolio risk.
3. **Next Week's Risk Watchlist:** 3 concrete triggers a risk manager should monitor next week.

Rules:
- Strictly analytical and risk-focused. Do NOT give buy/sell stock advice or price targets.
- Keep the entire response under 350 words.
"""

    opened_images = [Image.open(p) for p in image_paths]
    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=[prompt, *opened_images],
        )
        return response.text.strip()
    finally:
        for img in opened_images:
            img.close()


def inject_into_digest(ai_text: str, as_of_date: str) -> None:
    """Replaces the manual Executive Takeaway placeholder in the generated Markdown digest."""
    placeholder = (
        "> **Executive Takeaway:** *[Write 2–3 crisp sentences here on Sunday synthesizing "
        "what moved markets this week and what risk managers should watch next week.]*"
    )
    replacement = f"## AI Market Risk Synthesis\n\n{ai_text}"

    for filename in ["latest_digest.md", f"digest_{as_of_date}.md"]:
        path = OUT_DIR / filename
        if not path.exists():
            continue
        content = path.read_text(encoding="utf-8")
        if placeholder in content:
            updated = content.replace(placeholder, replacement)
            path.write_text(updated, encoding="utf-8")


def main():
    summary_path = OUT_DIR / "risk_summary.json"
    if not summary_path.exists():
        raise FileNotFoundError("risk_summary.json not found. Run models.py first.")

    image_paths = [CHART_DIR / name for name in CHART_FILES]
    missing = [p.name for p in image_paths if not p.exists()]
    if missing:
        raise FileNotFoundError(f"Missing chart(s): {missing}. Run charts.py first.")

    with open(summary_path, "r", encoding="utf-8") as f:
        summary = json.load(f)

    print("Sending 4 charts + risk_summary.json to Gemini for multimodal analysis...")
    ai_text = generate_ai_analysis(summary, image_paths)

    ai_path = OUT_DIR / "ai_analysis.md"
    ai_path.write_text(ai_text, encoding="utf-8")
    inject_into_digest(ai_text, summary["as_of_date"])

    print(f"\nSuccess! AI commentary saved to {ai_path} and injected into latest_digest.md.")
    print("\n--- Preview ---\n")
    print(ai_text)


if __name__ == "__main__":
    main()