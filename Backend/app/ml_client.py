import httpx

ML_SERVICE_URL = "http://127.0.0.1:8001/predict"


async def call_ml_pipeline(transaction_data: dict) -> dict:
    """
    Sends a transaction to the ML Service and returns its prediction.
    """

    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.post(
                ML_SERVICE_URL,
                json=transaction_data,
            )

            response.raise_for_status()
            return response.json()

    except httpx.HTTPError as exc:
        raise RuntimeError("ML service request failed; transaction was not scored.") from exc
    except ValueError as exc:
        raise RuntimeError("ML service returned invalid JSON; transaction was not scored.") from exc