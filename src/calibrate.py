"""Compare uncalibrated and time-fold calibrated estimates for the call list."""
import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.calibration import CalibratedClassifierCV
from sklearn.model_selection import TimeSeriesSplit

from src.train import FEATURES, TARGET, calibration, metrics, fit


def folds(train):
    months = sorted(train.forecast_month.unique())
    for prior, after in TimeSeriesSplit(n_splits=3).split(months):
        yield (np.flatnonzero(train.forecast_month.isin([months[i] for i in prior])),
               np.flatnonzero(train.forecast_month.isin([months[i] for i in after])))


def main():
    train = pd.read_parquet("data/splits/train.parquet")
    validation = pd.read_parquet("data/splits/validation.parquet")
    settings = json.loads(Path("config/tree.json").read_text())
    uncalibrated, original, p = fit(train, validation, "tree", settings)
    calibrated = CalibratedClassifierCV(uncalibrated, method="sigmoid", cv=list(folds(train)), ensemble=True)
    calibrated.fit(train[FEATURES], train[TARGET])
    probs = calibrated.predict_proba(validation[FEATURES])[:, 1]
    corrected = metrics(validation[TARGET], probs)
    chosen = bool(corrected["brier"] < original["brier"])
    calibration(validation[TARGET], probs, n=10).to_csv("reports/calibration_10.csv")
    if chosen:
        joblib.dump(calibrated, "models/model.joblib")
    Path("reports/calibration_choice.json").write_text(json.dumps(
        {"uncalibrated": original, "calibrated": corrected, "use_calibration": chosen}, indent=2)+"\n")


if __name__ == "__main__":
    main()
