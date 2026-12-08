from typing import Dict, List

from pydantic import BaseModel, ConfigDict, Field


class PredictionRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    sender_account: str = Field(min_length=1, max_length=128)
    receiver_account: str = Field(min_length=1, max_length=128)
    amount: float = Field(gt=0, le=1_000_000_000_000, allow_inf_nan=False)
    transaction_type: str = Field(pattern="^(transfer|payment|withdrawal|deposit)$")
    hour_of_day: int = Field(ge=0, le=23)
    tx_count_7d: int = Field(ge=0, le=100_000)
    kyc_verified: bool


class PredictionResponse(BaseModel):
    risk_level: str
    ml_probability: float = Field(ge=0, le=1, allow_inf_nan=False)
    rule_violations: List[Dict]
    shap_explanation: List[Dict]
    summary: str
    flagged: bool
