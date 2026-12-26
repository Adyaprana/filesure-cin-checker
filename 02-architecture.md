# 2. Application architecture

## Proposed architecture
```mermaid
flowchart TD
    A[User enters CINs and LLPINs] --> B[Frontend]
    B -->|POST request| C[FastAPI REST API]
    C --> D[Pydantic Request Validation]
    D --> E[Identifier Validation Service]
    E --> F[State and Company Type Mappings]
    F --> G[Structured JSON Response]
    G --> H[Results Dashboard]
```

The requested diagram shows the logical progression. In actual implementation, the service reads mapping constants and returns results; constants have no side effects and do not generate the JSON response themselves.

## Layers and responsibilities
- Browser: input editing, line count, accessibility, fetch, rendering, filters. Never makes authoritative validation decisions.
- FastAPI application: serves HTML and static assets plus API; health endpoint; request limits; error handlers.
- Router: request/response model and service invocation, no identifier parsing.
- Pydantic: type/size constraints and schema for API; invalid identifiers themselves are result rows, not invalid entire requests.
- Service: pure deterministic normalization, candidate identification, field validation, duplicate warning, summary.
- Constants: versioned documented dictionaries; no database or API calls.
- Tests: unit tests for validator and integration tests using FastAPI TestClient.

## Proposed tree
```
filesure-cin-checker/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── routers/
│   │   ├── __init__.py
│   │   └── validation.py
│   ├── services/
│   │   ├── __init__.py
│   │   └── validator.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── validation.py
│   └── constants/
│       ├── __init__.py
│       ├── states.py
│       └── company_types.py
├── static/
│   ├── index.html
│   ├── css/style.css
│   └── js/app.js
├── tests/
│   ├── test_validator.py
│   └── test_api.py
├── docs/
│   ├── research.md
│   ├── decisions.md
│   ├── testing.md
│   └── screenshots/
├── ai-chats/.gitkeep
├── requirements.txt
├── requirements-dev.txt
├── .gitignore
├── README.md
└── render.yaml
```

Dev requirements separate pytest/httpx from production dependencies. Package init files make imports predictable. No repository/database layer because there is no persistence.

## Endpoints
| Method | Path | Result |
|---|---|---|
| GET | / | Frontend HTML |
| GET | /health | JSON status, HTTP 200 |
| POST | /api/v1/validate | Ordered results, summary, warnings |
| GET | /docs | Swagger interactive reference |

Same-origin frontend/API reduces CORS complexity, deployment services and setup burden. Use static assets with a path resolved from project location, not fragile working-directory assumptions.

## Security
Use strict Pydantic string inputs. Enforce raw request byte cap in middleware by counting actual streamed bytes (not only Content-Length), then enforce list length and individual line sizes. JSON shape failures get safe messages without echoing payload. Do not log or retain input; no analytics, no database, no outbound verification. Render input through textContent/DOM methods rather than innerHTML. Use accessible semantic form labels and focus management.
