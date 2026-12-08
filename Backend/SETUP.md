# ComplianceIQ Backend — Setup Guide

Follow these steps in order on a fresh clone. Skipping steps will cause errors.

## 1. Prerequisites
- **Python 3.11** specifically (not 3.12+, not 3.13+, not 3.14). Check with `python --version`.
  If you have a different version installed, install 3.11 alongside it and use `py -3.11` (Windows) instead of `python`.
- Git

## 2. Clone and enter the Backend folder
```
git clone https://github.com/MIKASIA04/Compliance-Iq-priv.git
cd Compliance-Iq-priv/Backend
```

## 3. Create and activate a virtual environment
```
python -m venv .venv
```
Windows: `.venv\Scripts\activate`
Mac/Linux: `source .venv/bin/activate`

You must see `(.venv)` at the start of your terminal prompt for every step below.

## 4. Install dependencies
```
pip install -r requirements.txt
```

## 5. Create your own `.env` file
This is **not** in the repo (secrets aren't committed). Create `Backend/.env` with:
```
SECRET_KEY=generate-a-long-random-secret
ENVIRONMENT=development
CREATE_DEMO_USERS=true
DEMO_ADMIN_PASSWORD=choose-a-unique-password-12-chars-min
DEMO_OFFICER_PASSWORD=choose-another-unique-password
DEMO_ANALYST_PASSWORD=choose-a-third-unique-password
GROQ_API_KEY=your-groq-key-here
CORS_ORIGINS=http://localhost:5173,http://localhost:3000
NEO4J_URI=your-existing-neo4j-uri
NEO4J_USERNAME=your-existing-neo4j-username
NEO4J_PASSWORD=your-existing-neo4j-password
```
- `SECRET_KEY`: use a cryptographically random secret of at least 32 UTF-8 bytes; never commit it. Set `ENVIRONMENT=production` in production; startup rejects a missing, placeholder, or shorter production secret.
- Demo accounts are **not created automatically**. For a disposable local demo only, set `CREATE_DEMO_USERS=true` and provide three unique `DEMO_*_PASSWORD` values of at least 12 characters. Turn this off after initial setup. The API explicitly refuses to start if demo provisioning is enabled with `ENVIRONMENT=production`. For real deployments, provision the first administrator through a controlled one-time process.
- `GROQ_API_KEY`: get a key at https://console.groq.com/ → API Keys. It is used to generate a concise answer from retrieved regulation excerpts. Without it, the chatbot returns the retrieved regulation text instead of a generated answer.
- `CORS_ORIGINS`: comma-separated exact browser origins allowed to call the API, with no paths (for example, `https://your-frontend.example`). In production this setting is mandatory, must contain HTTPS origins only, and rejects wildcards and path-bearing values at startup. Keep localhost HTTP origins only for development.
- `NEO4J_*`: used when the chatbot attempts graph-based regulation-version resolution. If these values are absent or Neo4j is unreachable, the chatbot falls back to the original retrieved regulation. Do not rebuild or modify the existing graph as part of backend validation.

## 6. Create the database
```
python app/database.py
```
Creates the database tables. It does **not** create default users unless the opt-in demo settings above are configured before starting the API.

## 7. Verify the approved ML artifacts
Confirm that both existing files are present:
- `ml/model.pkl`
- `ml/shap_explainer.pkl`

**Do not run `ml/train_model.py` for normal setup or backend testing.** The approved model and SHAP artifacts are frozen project assets and must not be overwritten. If either file is missing, restore the exact approved version from the repository or its verified backup.

## 8. Seed demo data (optional but recommended)
```
python seed_data.py
```

## 9. Chatbot knowledge-base prerequisite
The chatbot requires the existing ChromaDB collection at `./chroma_db` and the `regulations` collection. If it is absent, the API returns a knowledge-base-not-built response rather than performing retrieval. Building or replacing this knowledge base is separate from backend hardening; do not run extraction or vector-store build commands as part of this validation unless you explicitly intend to regenerate those assets.

## 10. Existing Neo4j knowledge graph
The regulation chatbot can optionally use the already-configured Neo4j graph to resolve superseded regulations to current versions. This backend-hardening work does not create, rebuild, migrate, or modify Neo4j data. Do not run `ml/build_graph.py` as part of this validation. Use the existing Neo4j instance and credentials only if graph retrieval is being tested.

## 11. Run the servers

**Main API (required):**
```
uvicorn app.main:app --reload
```
Runs on http://localhost:8000 — docs at http://localhost:8000/docs

The main API currently calls the local `analyze_transaction()` pipeline directly.
It does **not** require the optional HTTP ML microservice on port 8001.

**Optional standalone ML microservice (only for separate service/API testing):**
In a second terminal (repeat steps 3's activation first):
```
uvicorn ml_service.main:app --port 8001 --reload
```
Runs on http://localhost:8001 — docs at http://localhost:8001/docs

The standalone service uses the same `ml.pipeline.analyze_transaction()` implementation and the same frozen artifacts. It does not load a second copy of the model.

## 12. Run the isolated backend tests
From `Backend/`, with the virtual environment active:
```
python -m unittest discover -s tests -v
```
For a lightweight test-only environment, install `requirements-test.txt` instead of the full ML/runtime stack:
```
pip install -r requirements-test.txt
python -m unittest discover -s tests -v
```
The test suite uses disposable in-memory SQLite databases and mocked inference. It does not start production services, connect to Neo4j, access IFCB-10K, or load/retrain/modify the frozen model artifacts. GitHub Actions runs this same isolated suite on pushes and pull requests.

## 13. Run the live API integration script (separate, optional)
`test_everything.py` exercises a running API and creates test users/transactions/alerts. Run it only against a disposable local database, never production. Start the API first, then configure `TEST_ADMIN_PASSWORD`, `TEST_OFFICER_PASSWORD`, and `TEST_ANALYST_PASSWORD` in the environment to match the opt-in demo users before running:
```
python test_everything.py
```
Do not treat this script as an isolated unit-test suite. Review its expected responses against the current API before relying on its summary.

## Common errors and fixes

| Error | Fix |
|---|---|
| `ModuleNotFoundError: No module named 'X'` | `pip install X` (a few packages aren't pinned; install whatever's missing) |
| `No such file or directory: 'ml/model.pkl'` | Run step 7 |
| `No such file or directory: 'complianceiq.db'` | Run step 6 |
| Chatbot returns raw text instead of a written answer | `GROQ_API_KEY` missing/invalid in `.env` |
| SSL errors connecting to Neo4j | `pip install pip-system-certs`, then retry |
| `422 Unprocessable Entity` on `/auth/login` | Login needs form-encoded data (`username`/`password` fields), not JSON |

## For frontend integration
See `API_CONTRACT.md` in the repo root for exact request/response shapes of every endpoint.
