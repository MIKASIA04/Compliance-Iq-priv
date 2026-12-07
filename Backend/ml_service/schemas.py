from typing import Dict, List

from pydantic import BaseModel, ConfigDict, Field, field_validator


class PredictionRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    sender_account: str = Field(min_length=1, max_length=128)
    receiver_account: str = Field(min_length=1, max_length=128)
    amount: float = Field(gt=0, le=1_000_000_000_000, allow_inf_nan=False)
    transaction_type: str = Field(
        default="transfer",
        pattern="^(transfer|payment|withdrawal|deposit)$",
    )
    hour_of_day: int = Field(default=12, ge=0, le=23)
    tx_count_7d: int = Field(default=1, ge=0, le=100_000)
    kyc_verified: bool

    @field_validator("sender_account", "receiver_account")
    @classmethod
    def validate_account_identifiers(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Account identifier cannot be blank.")
        return value


class PredictionResponse(BaseModel):
    risk_level: str
    ml_probability: float = Field(ge=0, le=1, allow_inf_nan=False)
    rule_violations: List[Dict]
    shap_explanation: List[Dict]
    summary: str
    flagged: bool
