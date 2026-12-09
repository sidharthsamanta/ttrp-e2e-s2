import json
from pathlib import Path
import pandas as pd

def shortlist(scores):
    return scores.sort_values(["p_buy", "Customer_ID"], ascending=[False, True]).head(40)


def main():
    scores = pd.read_csv("reports/scores.csv")
    decision = json.loads(Path("reports/calibration_choice.json").read_text())
    choices = shortlist(scores)
    choices.to_csv("reports/call_list.csv", index=False)
    Path("reports/call_list.md").write_text(
        f"# January call list\n\nCalls: {len(choices)}. Expected buyers: {choices['p_buy'].sum():.2f}.\n"
        f"Validation Brier was {decision['uncalibrated']['brier']:.6f} without calibration and "
        f"{decision['calibrated']['brier']:.6f} with calibration. Calibration selected: {decision['use_calibration']}.\n")


if __name__ == "__main__":
    main()
