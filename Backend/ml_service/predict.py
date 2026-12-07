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
    """Run the authoritative local transaction-analysis pipeline."""
    try:
        result = model.predict(request)
        if not isinstance(result, dict):
            raise RuntimeError("Pipeline returned a non-object response.")
        required = {
            "risk_level",
            "ml_probability",
            "rule_violations",
            "shap_explanation",
            "summary",
            "flagged",
        }
        if not required.issubset(result):
            raise RuntimeError("Pipeline returned an incomplete response.")
        probability = result["ml_probability"]
        if (
            isinstance(probability, bool)
            or not isinstance(probability, (int, float))
            or not 0 <= probability <= 1
        ):
            raise RuntimeError("Pipeline returned an invalid probability.")
        if result["risk_level"] not in {"HIGH", "MEDIUM", "LOW"}:
            raise RuntimeError("Pipeline returned an invalid risk level.")
        if not isinstance(result["flagged"], bool):
            raise RuntimeError("Pipeline returned an invalid flag.")
        return PredictionResponse(**result)
    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail="ML inference is unavailable.",
        ) from exc
