from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator


class PredictionRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    sender_account: str = Field(min_length=1, max_length=128)
    receiver_account: str = Field(min_length=1, max_length=128)
    amount: float = Field(gt=0, le=1_000_000_000_000, allow_inf_nan=False)
    transaction_type: str = Field(pattern="^(transfer|payment|withdrawal|deposit)$")
    hour_of_day: int = Field(ge=0, le=23)
    tx_count_7d: int = Field(ge=0, le=100_000)
    kyc_verified: bool

    @field_validator("sender_account", "receiver_account")
    @classmethod
    def reject_blank_account(cls, value: str) -> str:
        if not value:
            raise ValueError("Account identifier cannot be blank.")
        return value


class PredictionResponse(BaseModel):
    risk_level: Literal["HIGH", "MEDIUM", "LOW"]
    ml_probability: float = Field(ge=0, le=1, allow_inf_nan=False)
    rule_violations: list[dict[str, Any]]
    shap_explanation: list[dict[str, Any]]
    summary: str = Field(min_length=1)
    flagged: bool

    @model_validator(mode="after")
    def validate_risk_consistency(self):
        if self.risk_level in {"HIGH", "MEDIUM"} and not self.flagged:
            raise ValueError("HIGH and MEDIUM risk responses must be flagged.")
        if self.rule_violations and not self.flagged:
            raise ValueError("Responses with rule violations must be flagged.")
        return self
