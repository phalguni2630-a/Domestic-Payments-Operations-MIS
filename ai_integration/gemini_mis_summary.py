
import os
import json
from pathlib import Path

from dotenv import load_dotenv
from google import genai


# 1. DEFINE PROJECT PATHS

PROJECT_DIR = Path(__file__).resolve().parent.parent
AI_FOLDER = Path(__file__).resolve().parent

METRICS_FILE = AI_FOLDER / "mis_metrics.json"
OUTPUT_FILE = AI_FOLDER / "gemini_mis_summary.txt"
ENV_FILE = PROJECT_DIR / ".env"



# 2. LOAD API KEY


load_dotenv(ENV_FILE)

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "Gemini API key not found. "
        "Check that GEMINI_API_KEY is configured in the project .env file."
    )



# 3. LOAD VERIFIED MIS METRICS


if not METRICS_FILE.exists():
    raise FileNotFoundError(
        f"MIS metrics file not found: {METRICS_FILE}"
    )

with open(METRICS_FILE, "r", encoding="utf-8") as file:
    metrics = json.load(file)

if not isinstance(metrics, dict) or not metrics:
    raise ValueError("MIS metrics JSON is empty or invalid.")



# 4. INITIALIZE GEMINI CLIENT


client = genai.Client(api_key=api_key)

# Keep the model that worked in your previous executions.
MODEL_NAME = "gemini-3.5-flash"



# 5. PREPARE MIS SUMMARY PROMPT


prompt = f"""
You are assisting a domestic payments operations MIS analyst.

Prepare a professional management summary using ONLY
the verified aggregated MIS metrics provided below.

Instructions:

1. Summarize overall transaction performance.
2. Compare success rates across payment rails.
3. Highlight important processing exceptions.
4. Highlight major data-quality exceptions.
5. Provide three practical operational follow-up actions.
6. Do not invent figures, causes, SLAs or business explanations.
7. Do not claim that identified data defects have a confirmed root cause.
8. Do not recommend automatically clearing pending transactions.
9. Describe ACH results only as observations from this synthetic dataset.
10. Clearly disclose that all records and metrics are synthetic.
11. Use a professional banking operations tone.
12. Keep the summary between 150 and 200 words.

Important:
- A pending transaction requires review, not automatic clearance.
- Exception counts may overlap.
- Processing targets are illustrative, not official banking SLAs.
- Distinguish observed results from suggested operational actions.

Verified MIS metrics:

{json.dumps(metrics, indent=2)}
"""



# 6. GENERATE SUMMARY USING GEMINI


try:
    print("Sending MIS metrics to Gemini...")

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    summary = response.text

    if not summary or not summary.strip():
        raise ValueError("Gemini returned an empty summary.")

except Exception as error:
    print("\nGemini API request failed.")
    print("Error:", error)
    raise



# 7. SAVE GENERATED SUMMARY


try:
    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        file.write(summary.strip())

    print("\n----------------------------------------")
    print("GEMINI MIS SUMMARY")
    print("----------------------------------------\n")

    print(summary)

    print("\n----------------------------------------")
    print("Summary generated and saved successfully.")
    print(f"Output file: {OUTPUT_FILE}")
    print("----------------------------------------")

except OSError as error:
    print("Could not save the generated summary.")
    print("Error:", error)
    raise
