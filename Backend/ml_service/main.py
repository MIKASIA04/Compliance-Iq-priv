from fastapi import FastAPI
from ml_service.predict import router as prediction_router
app = FastAPI(
    title="ComplianceIQ ML Service",
    description="Machine Learning Prediction Service",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "service": "ComplianceIQ ML Service",
        "status": "running"
    }


@app.get("/health")
def health():
    from fastapi import HTTPException
    from ml_service.model_loader import _model, _explainer, model

    if _model is None or _explainer is None:
        raise HTTPException(status_code=503, detail="Required frozen model artifacts are not loaded.")

    try:
        model.predict({"amount": 1000, "hour_of_day": 12, "tx_count_7d": 1, "kyc_verified": True})
    except Exception as exc:
        raise HTTPException(status_code=503, detail="ML inference is unavailable.") from exc

    return {"status": "healthy", "inference": "available"}
app.include_router(prediction_router)