# ComplianceIQ API Contract

Base URL (local dev): `http://localhost:8000`

All protected routes require a header:

```text
Authorization: Bearer <access_token>
```

---

## Auth

### POST `/auth/login`

Login form is **form-urlencoded**, not JSON (OAuth2 standard).

Request (form fields):

```text
username = "<email of an account provisioned by your administrator>"
password = "<that account's password>"
```

The API does not ship with default login accounts. For a disposable local demo,
accounts can be explicitly provisioned using `CREATE_DEMO_USERS=true` and the
three `DEMO_*_PASSWORD` environment variables described in
`Backend/SETUP.md`. Disable demo provisioning after setup.

Response `200`:

```json
{
  "access_token": "eyJ...",
  "token_type": "bearer",
  "user_id": "uuid",
  "email": "provisioned-user@example.com",
  "role": "admin"
}
```

### GET `/auth/me`

Returns the logged-in user's profile.

```json
{
  "id": "uuid",
  "email": "...",
  "role": "...",
  "last_login_at": "..."
}
```

---

## Transactions

### POST `/transactions/check`

Request:

```json
{
  "sender_account": "ACC10234",
  "receiver_account": "ACC98712",
  "amount": 980000,
  "transaction_type": "transfer",
  "hour_of_day": 2,
  "tx_count_7d": 4,
  "kyc_verified": false
}
```

Response `200`:

```json
{
  "transaction_id": "uuid",
  "flagged": true,
  "risk_level": "HIGH",
  "risk_score": 0.91,
  "violations": [
    {
      "rule_id": "R002",
      "rule_name": "Near-Threshold Transaction Risk",
      "regulation_source": "...",
      "severity": "high"
    }
  ],
  "shap_explanation": [
    {
      "feature_name": "amount",
      "display_name": "Transaction Amount",
      "...": "..."
    }
  ],
  "alert_id": "uuid",
  "message": "Transaction flagged and alert created."
}
```

---

## Alerts

### GET `/alerts?status=open&risk_level=high&limit=50&offset=0`

All query params optional.

```json
{
  "total": 5,
  "alerts": [
    {
      "id": "uuid",
      "transaction_id": "uuid",
      "risk_level": "high",
      "violation_type": "...",
      "regulation_cited": "...",
      "status": "open",
      "created_at": "iso-datetime",
      "resolved_at": null
    }
  ]
}
```

### GET `/alerts/{alert_id}`

Full alert detail including SHAP features and the transaction that triggered it.

```json
{
  "id": "uuid",
  "risk_level": "high",
  "violation_type": "...",
  "regulation_cited": "...",
  "ai_explanation": "...",
  "shap_features": "json-string",
  "status": "open",
  "resolution_notes": null,
  "created_at": "iso-datetime",
  "transaction": {
    "id": "uuid",
    "sender_account": "...",
    "receiver_account": "...",
    "amount": 980000,
    "hour_of_day": 2,
    "tx_count_7d": 4,
    "kyc_verified": false,
    "risk_score": 0.91
  }
}
```

### PUT `/alerts/{alert_id}/resolve` â€” officer/admin only

Request:

```json
{
  "notes": "Verified with customer."
}
```

Response:

```json
{
  "message": "Alert resolved.",
  "alert_id": "uuid"
}
```

Analyst role â†’ `403 Forbidden`

### PUT `/alerts/{alert_id}/escalate` â€” officer/admin only

Response:

```json
{
  "message": "Alert escalated.",
  "alert_id": "uuid"
}
```

---

## Dashboard

### GET `/dashboard/summary`

```json
{
  "alerts_today": 2,
  "high_risk_open": 3,
  "resolved_week": 1,
  "total_open": 5,
  "system_status": "operational"
}
```

---

## Admin (admin role only)

### POST `/users`

Request:

```json
{
  "email": "...",
  "password": "...",
  "role": "analyst"
}
```

Response:

```json
{
  "message": "User created.",
  "user_id": "uuid",
  "email": "...",
  "role": "analyst"
}
```

### GET `/users`

Returns array of all users.

### PUT `/users/{user_id}/deactivate`

Response:

```json
{
  "message": "User ... deactivated."
}
```

### GET `/audit-logs?limit=100&action_filter=login_success`

Returns array of audit log entries.

---

## Chatbot

### POST `/chatbot/ask`

Request:

```json
{
  "question": "What are the KYC requirements for non-face-to-face onboarding?"
}
```

Response:

```json
{
  "question": "What are the KYC requirements for non-face-to-face onboarding?",
  "answer": "Grounded answer generated from the retrieved regulation excerpts...",
  "sources": [
    "rbi_kyc_master_direction.pdf"
  ],
  "citations": [
    {
      "source": "rbi_kyc_master_direction.pdf",
      "section": "Relevant section",
      "original_regulation_id": "rbi_kyc_master_direction",
      "current_regulation_id": "<resolved ID or empty when unavailable>",
      "current_regulation_name": "<resolved name or empty>",
      "current_year": "<resolved year or empty>",
      "status": "<resolved status or empty>",
      "retrieval_mode": "<flat_rag, graph_rag, or graph_rag_fallback>"
    }
  ],
  "retrieval_mode": "<flat_rag, graph_rag, or graph_rag_fallback>",
  "found_in_regulations": true
}
```

The response above is illustrative; source names and citation metadata depend on retrieved records and runtime configuration.

- `flat_rag`: the initially retrieved ChromaDB excerpts are used directly.
- `graph_rag`: Neo4j returned a regulation-version lookup result, and the chatbot attempted to retrieve the resolved regulation's text from ChromaDB. This label alone does not establish that the graph or indexed corpus is legally correct.
- `graph_rag_fallback`: graph version resolution was unavailable or failed. The original retrieved passage may be returned as context, but the citation marks current status as `unknown` and does not claim that the passage is current.

If a resolved regulation's text is absent from ChromaDB, the original passage may be retained with an explicit warning that it is not verified as current. A successful offline test with mocked Neo4j/ChromaDB does not establish live GraphRAG integration or legal correctness.

---

## Errors

| Code | Meaning                                                   |
| ---- | --------------------------------------------------------- |
| 401  | Missing/invalid/expired token, or wrong login credentials |
| 403  | Logged in but role not permitted for this route           |
| 404  | Resource not found                                        |
| 422  | Request body doesn't match expected shape                 |
| 429  | Account locked (5 failed logins â†’ 15 min lockout)         |

---

*Updated for the current ComplianceIQ backend implementation.*

