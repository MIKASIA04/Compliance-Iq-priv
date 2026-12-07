from fastapi import APIRouter

from ml_service.schemas import PredictionRequest, PredictionResponse

from ml_service.model_loader import model
router = APIRouter()


@router.post(
    "/predict",
    response_model=PredictionResponse,
    summary="Predict transaction risk"
)
def predict(request: PredictionRequest):
    """
    Run the existing local transaction-analysis pipeline through the
    ML service adapter. The adapter delegates to ml.pipeline and does
    not train or modify the frozen model artifacts.
    """
    result = model.predict(request)

    return PredictionResponse(**result)

     