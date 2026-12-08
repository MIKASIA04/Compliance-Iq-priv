from fastapi import APIRouter, HTTPException

from ml_service.schemas import PredictionRequest, PredictionResponse
from ml_service.model_loader import model

router = APIRouter()


@router.post(
    "/predict",
    response_model=PredictionResponse,
    summary="Predict transaction risk",
)
def predict(request: PredictionRequest):
    """Run the canonical pipeline and fail closed if inference is unavailable."""
    try:
        return PredictionResponse.model_validate(model.predict(request))
    except Exception as exc:
        # Never expose artifact paths, stack traces, or internal exception text.
        raise HTTPException(
            status_code=503,
            detail="Transaction risk inference is currently unavailable.",
        ) from exc
