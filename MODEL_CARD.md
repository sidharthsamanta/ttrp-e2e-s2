# Repeat-purchase model card

Ranks existing synthetic wholesale customers by the probability of placing a fulfilled order in the next month. Use it to prioritise a manual call list. It cannot estimate the effect of calls, predict for new customers without history, or support targeting real customers.

The source is the seeded 2025 order export. Training uses earlier snapshots, validation is the penultimate month, and the final labelled month is sealed until the choice is frozen. Prior orders are limited to data available before the forecast.

| Split | Candidate | Brier | Log loss | ROC AUC |
|---|---|---:|---:|---:|
| Validation | tree | 0.1842 | 0.7740 | 0.7211 |
| Validation | baseline | 0.2101 | 0.6113 | 0.5000 |
| Sealed 2025-12 | frozen model | 0.1973 | 0.5808 | 0.6675 |
| Sealed 2025-12 | baseline | 0.2150 | 0.6220 | 0.5000 |

Sealed sample size 233. The single synthetic year limits what this tells us about drift and seasonality. Monitor new customer mix and changes in order coverage.

Run `make raw data split baseline train score` and then `make serve`. POST /score takes a JSON object with a `customers` list. It returns customer probabilities from reports/scores.csv. The service tests and GitHub Actions deploy check compare the returned probabilities against that file.

## Sealed-month calibration (2025-12)

The prediction run used the same frozen model and same sealed dataset as the metrics above. Empty bands have no observed or predicted mean.

| Probability band | Rows | Mean predicted probability | Observed purchase share |
|---|---:|---:|---:|
| (-0.001, 0.2] | 0 | — | — |
| (0.2, 0.4] | 3 | 0.3576 | 0.0000 |
| (0.4, 0.6] | 40 | 0.5242 | 0.6000 |
| (0.6, 0.8] | 100 | 0.7113 | 0.6300 |
| (0.8, 1.0] | 90 | 0.8300 | 0.8222 |
