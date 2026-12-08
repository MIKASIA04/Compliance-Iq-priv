import logging

from fastapi import APIRouter, HTTPException

from ml_service.model_loader import model
from ml_service.schemas import PredictionRequest, PredictionResponse

logger = logging.getLogger(__name__)
router = APIRouter()


def _validated_prediction(transaction: PredictionRequest) -> PredictionResponse:
    result = model.predict(transaction)
    return PredictionResponse(**result)


def run_readiness_probe() -> None:
    """Run a non-persistent inference probe; fail readiness if model is unavailable."""
    probe = PredictionRequest(
        sender_account="HEALTH-CHECK-SENDER",
        receiver_account="HEALTH-CHECK-RECEIVER",
        amount=100.0,
        transaction_type="transfer",
        hour_of_day=12,
        tx_count_7d=1,
        kyc_verified=True,
    )
    _validated_prediction(probe)


@router.post(
    "/predict",
    response_model=PredictionResponse,
    summary="Predict transaction risk",
)
def predict(request: PredictionRequest):
    try:
        return _validated_prediction(request)
    except Exception as exc:
        logger.exception("ML prediction failed")
        raise HTTPException(
            status_code=503,
            detail="Prediction is temporarily unavailable.",
        ) from exc
