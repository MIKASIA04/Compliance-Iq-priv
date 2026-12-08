from fastapi import FastAPI, HTTPException

from ml_service.predict import router as prediction_router
from ml_service.model_loader import model
from ml_service.schemas import PredictionRequest, PredictionResponse

app = FastAPI(
    title="ComplianceIQ ML Service",
    description="Machine Learning Prediction Service",
    version="1.0.0",
)


@app.get("/")
def root():
    return {"service": "ComplianceIQ ML Service", "status": "running"}


@app.get("/health")
def health():
    """Healthy means a real, non-persistent inference probe succeeds."""
    probe = PredictionRequest(
        sender_account="HEALTHCHECK-SENDER",
        receiver_account="HEALTHCHECK-RECEIVER",
        amount=100.0,
        transaction_type="transfer",
        hour_of_day=12,
        tx_count_7d=1,
        kyc_verified=True,
    )
    try:
        PredictionResponse.model_validate(model.predict(probe))
    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail="ML inference is unavailable or returned an invalid response.",
        ) from exc
    return {"status": "healthy", "inference": "available"}


app.include_router(prediction_router)
