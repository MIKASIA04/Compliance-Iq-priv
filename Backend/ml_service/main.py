from fastapi import FastAPI, HTTPException
from ml_service.predict import router as prediction_router, run_readiness_probe

app = FastAPI(
    title="ComplianceIQ ML Service",
    description="Machine Learning Prediction Service",
    version="1.1.0",
)


@app.get("/")
def root():
    return {"service": "ComplianceIQ ML Service", "status": "running"}


@app.get("/health")
def health():
    try:
        run_readiness_probe()
    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail="ML inference is unavailable or returned an invalid result.",
        ) from exc
    return {"status": "healthy", "inference": "ready"}


app.include_router(prediction_router)
