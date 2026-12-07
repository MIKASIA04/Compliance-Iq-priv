from fastapi import FastAPI, HTTPException

from ml_service.predict import router as prediction_router
from ml_service.model_loader import model

app = FastAPI(
    title="ComplianceIQ ML Service",
    description="Machine Learning Prediction Service",
    version="1.0.0",
)


@app.get("/")
def root():
    return {
        "service": "ComplianceIQ ML Service",
        "status": "running",
    }


@app.get("/health")
def health():
    """Verify the same authoritative inference path used by /predict."""
    sample = {
        "amount": 1000,
        "hour_of_day": 12,
        "tx_count_7d": 1,
        "kyc_verified": True,
    }
    try:
        result = model.predict(sample)
        if not isinstance(result, dict):
            raise RuntimeError("Inference returned a non-object response.")
        if not {"risk_level", "ml_probability", "flagged"}.issubset(result):
            raise RuntimeError("Inference returned an incomplete response.")
        probability = result["ml_probability"]
        if (
            isinstance(probability, bool)
            or not isinstance(probability, (int, float))
            or not 0 <= probability <= 1
        ):
            raise RuntimeError("Inference returned an invalid probability.")
        if result["risk_level"] not in {"HIGH", "MEDIUM", "LOW"}:
            raise RuntimeError("Inference returned an invalid risk level.")
        if not isinstance(result["flagged"], bool):
            raise RuntimeError("Inference returned an invalid flag.")
    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail="ML inference is unavailable.",
        ) from exc

    return {"status": "healthy", "inference": "available"}


app.include_router(prediction_router)
