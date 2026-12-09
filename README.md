# Which customers will order again next month?

A wholesale shop wants to know which past customers will order again next month, so the sales team can call the right people.

<!-- ttrp-story 49e475c7a718 -->

## My story

### Build the repeat-purchase dataset from the order export

The shop's sales team calls past customers every month, but they choose whom to call from memory. I took the raw order export, kept each order's latest status, and built one clean row per customer and month. Every later step works from this one table.

### Split by time and set a baseline

I split the months in time order: older months to learn from, one month to choose with, and the last month sealed for one final test. I set a baseline that gives every customer the same chance. Any model now has to beat it.

### Try a decision tree and choose a model

I trained a decision tree and checked whether its chances were honest, month by month. I compared it with the baseline on the validation month and wrote down which one to keep and why.

### Score next month's customers with a batch job

I saved the chosen model and wrote a batch job that scores every customer for the coming month. It runs with one command and gives the same file every time. This was my first deployment step: the model now does real work outside a notebook.

### Calibrate the chances and choose the call list

I checked whether a 30% chance really meant about 3 in 10 customers ordering, and calibrated the model where it did not. Then I made a call list for 40 calls and showed how many orders the team can expect from it.

### Serve the scores over HTTP

I put the model behind a small web service. It has a health check, answers score requests in JSON, and rejects bad requests with a clear message. Its answers match the batch file exactly.

### Test once and write the model card

At the end, I froze the chosen model and scored it once on the sealed last month. I wrote a model card: what it is for, what data it uses, how well it did, where it can go wrong, and how to run the service.

## What I built

| Backlog | Branch | Commit |
| --- | --- | --- |
| Build the repeat-purchase dataset from the order export | `main` | [e90bd76](https://github.com/sidharthsamanta/ttrp-e2e-s2/commit/e90bd76b33b8082e21e1de1af21faf5958db3a48) |
| Split by time and set a baseline | `e2e-time-split` | [374458a](https://github.com/sidharthsamanta/ttrp-e2e-s2/commit/374458a915bf9aaf4a63bc64ff939214f139cf8d) |
| Try a decision tree and choose a model | `e2e-model-tree` | [d10cc98](https://github.com/sidharthsamanta/ttrp-e2e-s2/commit/d10cc98cfe98492252f57dc0d5282fc845f53f3a) |
| Score next month's customers with a batch job | `e2e-batch-reviewed` | [9278228](https://github.com/sidharthsamanta/ttrp-e2e-s2/commit/9278228b5e56e02c5a85478e93f3010ec1c5e983) |
| Calibrate the chances and choose the call list | `e2e-calibration` | [eee2378](https://github.com/sidharthsamanta/ttrp-e2e-s2/commit/eee2378f9a3631c892cabaa4157db168dbdee31a) |
| Serve the scores over HTTP | `e2e-service-reviewed` | [8ab4903](https://github.com/sidharthsamanta/ttrp-e2e-s2/commit/8ab4903cd3a30a44323efba94e2d0508100b5408) |

## How to run

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python .ttrp/make_data.py
make data split baseline train score test
make serve                       # then open http://127.0.0.1:8000/health
```

---
Made during a TTRP Tech Residency. My data came from my own seed (7), so my numbers are my own.

