"""Lazy adapter to the single approved ComplianceIQ inference pipeline.

The pipeline owns loading and caching the frozen model and SHAP artifacts.
This adapter deliberately does not unpickle a second copy at module import.
"""


class FraudDetectionModel:
    def predict(self, transaction) -> dict:
        if hasattr(transaction, "model_dump"):
            transaction = transaction.model_dump()
        elif hasattr(transaction, "dict"):
            transaction = transaction.dict()

        from ml.pipeline import analyze_transaction

        return analyze_transaction(transaction)


model = FraudDetectionModel()
