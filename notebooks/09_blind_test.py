import sys
from pathlib import Path

import pandas as pd

# Make the project root importable so that "app.risk_engine" can be found
ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT))

from app.risk_engine import analyze

# Use the CSV name given on the command line (default: blind_test.csv)
csv_name = sys.argv[1] if len(sys.argv) > 1 else "blind_test.csv"
df = pd.read_csv(ROOT / "data" / csv_name, encoding="utf-8")

# Run the risk engine on every message (score 40 or more counts as scam)
rows = []
for _, row in df.iterrows():
    result = analyze(row["text"])
    predicted = "scam" if result["score"] >= 40 else "safe"
    rows.append({
        "expected": row["expected"],
        "predicted": predicted,
        "score": result["score"],
        "language": row["language"],
        "reasons": " | ".join(result["reasons"]),
        "text": row["text"],
    })

results = pd.DataFrame(rows)
results["correct"] = results["expected"] == results["predicted"]

# Save the full results for the report
(ROOT / "results").mkdir(exist_ok=True)
results.to_csv(ROOT / "results" / ("results_" + csv_name), index=False, encoding="utf-8")

# Print a short summary
print("Total messages:", len(results))
print("Correct:", int(results["correct"].sum()))
print("Missed scams:", int(((results["expected"] == "scam") & (results["predicted"] == "safe")).sum()))
print("False alarms:", int(((results["expected"] == "safe") & (results["predicted"] == "scam")).sum()))
print()

# Show every wrong prediction
print("=== WRONG PREDICTIONS ===")
for _, row in results[~results["correct"]].iterrows():
    print(f"Expected: {row['expected']} | Predicted: {row['predicted']} | Score: {row['score']}")
    print("Text:", row["text"])
    print("Reasons:", row["reasons"] if row["reasons"] else "(none)")
    print()