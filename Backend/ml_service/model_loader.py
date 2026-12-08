"""Lazy, fail-closed adapter for the shared ComplianceIQ inference pipeline.

The service must not unpickle model artifacts during module import. The shared
pipeline owns artifact loading and reports missing/corrupt artifacts at inference
time, allowing the API to start and its health endpoint to report unavailable.
"""

from __future__ import annotations


class FraudDetectionModel:
    """Adapt ML-service requests to the canonical transaction pipeline."""

    def predict(self, transaction) -> dict:
        if hasattr(transaction, "model_dump"):
            transaction = transaction.model_dump()
        elif hasattr(transaction, "dict"):
            transaction = transaction.dict()

        if not isinstance(transaction, dict):
            raise TypeError("Transaction input must be a mapping.")

        required = {
            "sender_account", "receiver_account", "amount",
            "transaction_type", "hour_of_day", "tx_count_7d",
            "kyc_verified",
        }
        missing = sorted(required.difference(transaction))
        if missing:
            raise ValueError("Missing required transaction fields.")

        # Import lazily: missing ML dependencies/artifacts should make inference
        # unavailable, not prevent unrelated service modules from importing.
        from ml.pipeline import analyze_transaction

        tx_data = {
            "sender_account": transaction["sender_account"],
            "receiver_account": transaction["receiver_account"],
            "amount": transaction["amount"],
            "transaction_type": transaction["transaction_type"],
            "hour_of_day": transaction["hour_of_day"],
            "tx_count_7d": transaction["tx_count_7d"],
            "kyc_verified": transaction["kyc_verified"],
        }
        return analyze_transaction(tx_data)


# Keep the existing import contract used by ml_service.predict.
model = FraudDetectionModel()
