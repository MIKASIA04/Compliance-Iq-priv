# ComplianceIQ Backend — Safe Setup Guide

This guide distinguishes a fresh disposable development install from work on an existing ComplianceIQ environment.

## Research and data preservation — read first

**The commands that rebuild project assets are intentionally not part of the normal setup workflow.**

Do not run these commands against an existing project or research environment:

| Command | Why it is protected |
|---|---|
| `python ml/train_model.py` | Generates `dataset/transactions.csv` and overwrites `ml/model.pkl` and `ml/shap_explainer.pkl`. |
| `python ml/build_vectorstore.py` | Deletes the existing ChromaDB `regulations` collection before recreating it. |
| `python ml/build_graph.py` | Executes `MATCH (n) DETACH DELETE n`, clearing the connected Neo4j graph. |
| `python ml/extract_regulations.py` | Regenerates the local extracted regulation chunks; preserve existing source/chunk files unless a separately approved change requires it. |
| `python seed_data.py` | Inserts demo records into the configured application database. |
| `python app/database.py` | Creates tables in the database selected by `DATABASE_URL`; do not point it at a shared or production database. |

These commands are not needed for ordinary code development, offline tests, or reviewing the existing research results. This guide does not authorize rebuilding any dataset, model artifact, vector store, graph, or application database.

## 1. Prerequisites

- Python 3.11
- Git

Check Python:

```bash
python --version
```

## 2. Clone and enter the repository

```bash
git clone https://github.com/MIKASIA04/Compliance-Iq-priv.git
cd Compliance-Iq-priv/Backend
```

Use an account that has access to the private repository.

## 3. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows:

```powershell
.venv\\Scripts\\activate
```

macOS/Linux:

```bash
source .venv/bin/activate
```

## 4. Install dependencies

For the complete backend environment:

```bash
pip install -r requirements.txt
```

For lightweight isolated request/security tests only:

```bash
pip install -r requirements-test.txt
```

The lightweight test requirements intentionally exclude ML runtimes, model artifacts, ChromaDB, and Neo4j.

## 5. Configure local environment variables

Create `Backend/.env` only for the services you intend to run locally. A minimal local API configuration is:

```dotenv
ENVIRONMENT=development
SECRET_KEY=<generate-a-long-random-local-secret>
DATABASE_URL=sqlite:///./complianceiq_dev.db
```

Use a disposable development database filename. Do not copy production credentials or point this configuration at a shared database.

Optional external services must be configured only when their functionality is specifically being tested. Neo4j credentials are not required for the isolated API tests. Do not run graph-building commands as part of setup.

## 6. Database setup — disposable local database only

If you are creating a brand-new, disposable local development database, review `DATABASE_URL` first and then run:

```bash
python app/database.py
```

This creates the application tables in the database selected by `DATABASE_URL`. Do not run this command with a production/shared database URL. If an existing database is already in use, leave it alone and do not recreate it for the purpose of running unit tests.

The API does not ship with default login accounts. For a disposable local demo only, demo-user creation is explicit opt-in and must never be enabled in production. See the runtime security configuration in the code before enabling it.

## 7. Existing ML model and dataset — preserve

**Do not run `python ml/train_model.py` as part of setup.**

That script generates synthetic transactions, writes `dataset/transactions.csv`, and overwrites `ml/model.pkl` and `ml/shap_explainer.pkl`. Use the existing approved model and dataset assets as read-only inputs. If an artifact is missing, report it as missing; do not silently regenerate or replace it.

## 8. Demo data — disabled for normal development

**Do not run `python seed_data.py` against an existing or shared database.** It inserts demo records. Use isolated in-memory test fixtures for automated tests instead.

## 9. Regulatory retrieval assets — preserve

**Do not run `python ml/extract_regulations.py` or `python ml/build_vectorstore.py` as part of setup.**

The vector-store builder deletes the existing `regulations` collection before recreating it. Keep the existing regulation chunks and ChromaDB store unchanged. Retrieval code can be tested with mocks and offline fixtures without opening or rebuilding the persistent store.

## 10. Neo4j graph — explicitly out of scope

**Do not run `python ml/build_graph.py`.**

The current script clears every node and relationship in the connected Neo4j database before inserting its own graph. Neo4j is not required for the isolated backend test suites. No graph reset, migration, import, or mutation is part of this setup guide.

## 11. Run the API only when a local runtime is needed

From `Backend/`:

```bash
uvicorn app.main:app --reload
```

The API documentation is available at `http://localhost:8000/docs`.

Use only the disposable local database configured above. Starting the API is not a substitute for the isolated tests below, and no live deployment is implied by a successful local startup.

## 12. Run isolated backend tests

From `Backend/`:

```bash
python -m unittest discover -s tests -v
```

The test modules use isolated in-memory SQLite databases and mocked inference for their covered paths. They do not require a production database, model retraining, dataset regeneration, ChromaDB rebuild, or Neo4j graph rebuild.

Run the citation-screening tests separately:

```bash
PYTHONPATH=. python -m pytest ml/test_citation_validation.py -q
```

The standalone `test_everything.py` script is a live API integration script. It requires a separately provisioned disposable local database and test accounts, and it creates test records. Do not run it against a shared or production environment.

## Common errors

| Error | Safe response |
|---|---|
| `ModuleNotFoundError: No module named 'X'` | Install the relevant pinned requirements in the active virtual environment. |
| Missing model artifact | Stop and report the missing artifact; do not retrain or overwrite it. |
| Missing ChromaDB collection | Stop and report it; do not rebuild the persistent collection without explicit approval. |
| Neo4j connection error | Do not run the graph builder as a troubleshooting step. The isolated test suites do not require Neo4j. |
| `422 Unprocessable Entity` on `/auth/login` | Login uses form-encoded `username` and `password` fields, not JSON. |

## Frontend integration

See `API_CONTRACT.md` in the repository root for endpoint request and response shapes.
