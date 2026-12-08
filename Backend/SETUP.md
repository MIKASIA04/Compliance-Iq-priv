# ComplianceIQ Backend — Setup Guide

This guide describes the current checkout. It does not claim that live Neo4j/ChromaDB integration or a production deployment has been verified.

## 1. Prerequisites

- Python 3.11 (the current CI workflow uses Python 3.11)
- Git
- A terminal

## 2. Clone and enter the backend

```bash
git clone https://github.com/MIKASIA04/Compliance-Iq-priv.git
cd Compliance-Iq-priv/Backend
```

If you are working from another authorized checkout, use that repository's clone URL instead.

## 3. Create a virtual environment and install dependencies

```bash
python -m venv .venv
```

Windows:

```powershell
.venv\Scripts\activate
```

macOS/Linux:

```bash
source .venv/bin/activate
```

Then:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 4. Configure environment variables

Create a local `.env` file in `Backend/`. Never commit secrets.

Minimum local configuration:

```dotenv
SECRET_KEY=replace-with-a-long-random-secret
GEMINI_API_KEY=your-google-gemini-api-key
GEMINI_MODEL=gemini-3.8-flash
DATABASE_URL=sqlite:///./complianceiq.db
```

- `SECRET_KEY` is used for authentication tokens. Use a strong, unique random value; do not use an example/default secret in a deployed environment.
- The current chatbot implementation reads `GEMINI_API_KEY` and `GEMINI_MODEL`. It does **not** read `GROQ_API_KEY`. Without a valid Gemini key, it returns the retrieved regulation text/fallback rather than a generated answer.
- `DATABASE_URL` defaults to local SQLite if omitted.

Neo4j variables (`NEO4J_URI`, `NEO4J_USERNAME`, `NEO4J_PASSWORD`) are only needed for Neo4j operations. The current temporal registry answer path uses the local Python registry and ChromaDB; it does not execute Neo4j graph traversal. Do not describe that path as verified GraphRAG.

## 5. Initialize the database

For a new local database:

```bash
python app/database.py
```

This creates the SQLAlchemy tables. It does not create the three demo accounts listed in older versions of this guide. Follow the current authentication/demo-user configuration in `app/main.py`; demo-user creation is opt-in and must not be enabled in production.

Do not run initialization against a database you need to preserve without first backing it up.

## 6. Model artifacts — do not retrain by default

The repository's training script generates synthetic data and writes model artifacts, including `ml/model.pkl` and `ml/shap_explainer.pkl`, as well as a dataset CSV.

**Do not run `python ml/train_model.py` as a routine setup step.** It can overwrite existing artifacts and does not reproduce the separately frozen/validated model provenance. Only run it in a deliberately isolated experiment checkout when a new model-training run is explicitly intended and all output paths are separated from the protected artifacts.

For a normal setup, use the existing approved model artifacts if they are supplied in your authorized project checkout. If they are absent, stop and resolve artifact availability/provenance rather than silently retraining or fabricating replacements.

## 7. Regulatory document corpus and ChromaDB

The current extraction script is fail-closed. It requires all six named source PDFs under `Backend/data/regulations/`:

- `dpdp_2023.pdf`
- `pmla_2002.pdf`
- `rbi_kyc_2016.pdf`
- `rbi_kyc_2025.pdf`
- `rbi_fraud_2024.pdf`
- `rbi_fraud_2026.pdf`

The script does not generate demo regulation chunks. It extracts text, writes `data/chunks.json`, and assigns canonical regulation IDs. A PDF with insufficient extractable text causes the run to stop.

Only after confirming the provenance and contents of all six PDFs:

```bash
python ml/extract_regulations.py
python ml/build_vectorstore.py
```

**Important:** the vector-store builder deletes/recreates the `regulations` Chroma collection after its metadata preflight. Back up any existing ChromaDB data before running it. Do not run this against an existing project knowledge base casually. The PDFs, extracted chunks, and indexed collection must be checked together; successful extraction alone is not legal-source verification.

## 8. Neo4j — deferred / not required for the current registry-RAG path

Neo4j graph integration is not yet validated end-to-end. Do not run `python ml/build_graph.py` against a database containing data you need to preserve: inspect its deletion/rebuild behaviour and back up the database first. Graph traversal implementation, graph construction validation, and runtime tests remain separate work.

## 9. Run the API

From `Backend/`, with the virtual environment active:

```bash
uvicorn app.main:app --reload
```

Local API documentation is normally available at `http://127.0.0.1:8000/docs`.

The optional ML microservice can be started separately only if that deployment mode is being tested:

```bash
uvicorn ml_service.main:app --port 8001 --reload
```

## 10. Offline validation

The temporal-registry workflow in GitHub Actions runs compile checks and offline tests. To run the same tests locally from `Backend/`:

```bash
python -m compileall -q ml app
python -m pytest -q ml/test_temporal_registry.py ml/test_graph_registry_sync.py ml/test_extraction_vectorstore.py ml/test_chatbot_temporal_flow.py
```

These tests do not establish that live ChromaDB, Neo4j, Gemini, or the complete deployed application works. Do not interpret mocked/offline tests as production integration validation.

## Current limitations

- Temporal applicability depends on registry metadata that still requires official-source legal review.
- DPDP phased commencement is conservatively unresolved in the current registry.
- The chatbot's temporal path is local registry RAG, not verified Neo4j GraphRAG.
- The Chroma collection must contain current, correctly tagged chunks from the intended source PDFs.
- Lexical citation screening is not semantic entailment or legal advice.
