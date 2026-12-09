"""Serve the exact probabilities produced by the batch output."""
import csv
import io
import json
from functools import lru_cache
from pathlib import Path

from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse, Response
from pydantic import BaseModel, Field

app = FastAPI()


class ScoreRequest(BaseModel):
    customers: list[str] = Field(min_length=1, max_length=100)


@lru_cache
def scores():
    with Path("reports/scores.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))
    return {row["Customer_ID"]: float(row["p_buy"]) for row in rows}


@app.get("/health")
def health():
    return {"ok": True}


@app.get("/model")
def model_record():
    metadata = json.loads(Path("reports/run.json").read_text())
    return {key: metadata[key] for key in ("model_sha256", "data_sha")}


@app.post("/score")
def score(query: ScoreRequest):
    rows = scores()
    for customer in query.customers:
        if customer not in rows:
            return JSONResponse({"error": f"Unknown customer: {customer}"}, status_code=404)
    return {"forecast_month": "2026-01", "scores": [
        {"Customer_ID": customer, "p_buy": rows[customer]} for customer in query.customers]}

@app.post("/score/csv")
async def score_csv(file: UploadFile = File(...)):
    limit = 1024 * 1024
    data = await file.read(limit + 1)
    if len(data) > limit:
        return JSONResponse({"error": "CSV exceeds 1 MB"}, status_code=413)
    try:
        reader = csv.DictReader(io.StringIO(data.decode("utf-8-sig")))
        if not reader.fieldnames or "Customer_ID" not in reader.fieldnames:
            return JSONResponse({"error": "CSV must include Customer_ID"}, status_code=422)
        rows = list(reader)
    except (UnicodeDecodeError, csv.Error):
        return JSONResponse({"error": "Invalid CSV"}, status_code=422)
    probabilities = scores()
    out = io.StringIO(newline="")
    writer = csv.writer(out)
    writer.writerow(["Customer_ID", "p_buy"])
    for row in rows:
        cid = row["Customer_ID"]
        if cid not in probabilities:
            return JSONResponse({"error": f"Unknown customer: {cid}"}, status_code=404)
        writer.writerow([cid, probabilities[cid]])
    return Response(out.getvalue(), media_type="text/csv")
