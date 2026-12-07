"""Adapter for the optional ML microservice.

The authoritative inference and artifact-loading path is ml.pipeline.
Do not unpickle the approved artifacts a second time here: the pipeline
loads the frozen model and SHAP explainer lazily and caches them.
"""
from ml.pipeline import analyze_transaction


class FraudDetectionModel:
    """Compatibility wrapper for the ML service's existing predict API."""

    def predict(self, transaction) -> dict:
        if hasattr(transaction, "model_dump"):
            transaction = transaction.model_dump()
        elif hasattr(transaction, "dict"):
            transaction = transaction.dict()

        if not isinstance(transaction, dict):
            raise TypeError("Transaction input must be a mapping.")

        tx_data = {
            "amount": transaction.get("amount", 0),
            "hour_of_day": transaction.get("hour_of_day", 12),
            "tx_count_7d": transaction.get("tx_count_7d", 1),
            "kyc_verified": transaction.get("kyc_verified", True),
        }
        return analyze_transaction(tx_data)


model = FraudDetectionModel()
