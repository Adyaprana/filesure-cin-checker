# RegistryCheck · CIN & LLPIN Checker

A lightweight full-stack validation tool for Indian Corporate Identity Numbers (CINs) and Limited Liability Partnership Identification Numbers (LLPINs), built for a FileSure engineering assessment.

**Format validation only.** A passing identifier is not proof of registration, current listing, legal identity, or active status. This tool checks the supported identifier structure and decodes encoded fields without accessing live MCA records.

**Live demo:** pending publication. [GitHub repository](https://github.com/Adyaprana/filesure-cin-checker) · [Original plan](PLANNING.md) · [Test runs](https://github.com/Adyaprana/filesure-cin-checker/actions) Local startup and deployment instructions below.

## Features
- Paste up to 500 identifiers, one per line.
- Preserve input order, trim surrounding whitespace, normalize ASCII lowercase.
- Field-specific validation errors and multiple errors per record.
- Decode listing status, industry code, state, year, classification and ROC registration number when encoded.
- LLPIN prefix/suffix separately decoded; unavailable CIN fields explicitly marked.
- Duplicate warnings, batch summary, filtering and 50-row pagination.
- Responsive layout with desktop table and mobile cards, accessible forms, loading/error feedback and keyboard shortcut.
- REST API, interactive Swagger, health endpoint, bounded requests and no identifier persistence.

## Technology stack
Python 3.12, FastAPI, Pydantic 2, Uvicorn, HTML5/CSS3, vanilla JavaScript, Fetch, unittest/pytest-compatible automated tests, HTTPX, Git/GitHub Actions, Render deployment blueprint.

## Architecture

```mermaid
flowchart TD
    A[User enters CINs and LLPINs] --> B[Vanilla JS frontend]
    B -->|POST JSON| C[FastAPI REST API]
    C --> D[Pydantic request validation]
    D --> E[Identifier validation service]
    F[State and company type mappings] --> E
    E --> G[Structured JSON response]
    G --> H[Results dashboard]
```

API boundary controls shape/limits. Validator performs normalizing, candidate classification, checking and decoding. Constants hold the supported lookup data. Frontend renders JSON safely. A database is unnecessary.

## Run locally

### Windows PowerShell
```powershell
cd "C:\A_MY THINGS\001\filesure-cin-checker"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
python -m uvicorn app.main:app --reload
```

If PowerShell blocks activation, use `.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt` and `.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload`.

### macOS/Linux
```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m uvicorn app.main:app --reload
```

Open [checker](http://127.0.0.1:8000/), [Swagger](http://127.0.0.1:8000/docs) or [health check](http://127.0.0.1:8000/health).

## Identifier structure and research

`L | 17110 | MH | 1973 | PLC | 019786`

| Segment | Meaning |
|---|---|
| L | Listing status (L listed, U unlisted) |
| 17110 | Five-digit industry code |
| MH | Registered-region state code |
| 1973 | Incorporation year |
| PLC | Company classification |
| 019786 | Six-digit registration number |

An LLPIN like `AAA-1234` has an alphabetic prefix, hyphen, and numeric suffix. It does not encode the CIN fields.

The checker supports 12 classifications and 38 state/UT codes, including OR/OD and UR/UT aliases and legacy territory labels. Refer to [research and sources](docs/research.md) for the actual lookup and limitations, including FLC's conflicting descriptions. Only the raw industry code is displayed; no guessed activity names.

## API
| Method | Endpoint | Purpose |
|---|---|---|
| GET | / | UI |
| GET | /health | Health status |
| POST | /api/v1/validate | Batch format validation |
| GET | /docs | Interactive Swagger |

Example request:
```json
{"identifiers":["L17110MH1973PLC019786","AAA-1234","AAA1234"]}
```

Example response summary:
```json
{"total":3,"valid":2,"invalid":1,"companies":1,"llps":2,"unknown":0}
```

Each response row includes index, original_input, normalized_identifier, entity_type, format_valid, listing_status, industry_code, state_code, state_name, incorporation_year, company_type_code, company_type_description, registration_number, llpin_prefix, llpin_suffix, duplicate_of, errors, warnings, and verification_status. A null field is absent/unreliable. Each issue contains code, field and message. `verification_status` is always `not_verified`. Entity counts include recognizable malformed candidates; unknown count completes the total. Blank entries are ignored, indexes retain positions in submitted array.

For full API schema and testing, open /docs.

### Example curl (bash)
```sh
curl -X POST http://127.0.0.1:8000/api/v1/validate \
  -H "Content-Type: application/json" \
  -d '{"identifiers":["L17110MH1973PLC019786","AAA-1234","AAA1234"]}'
```

### Error contract
- HTTP 200: valid request, even with invalid-format rows.
- HTTP 422: missing/incorrect schema, no nonblank entries, over 500 array entries or over 128 characters per string.
- HTTP 413: body exceeds 512 KiB (actual streamed bytes bounded).
- HTTP 500: unexpected server failure; UI handles it and preserves the input.

## Project structure

```text
filesure-cin-checker/
├── app/
│   ├── main.py
│   ├── routers/validation.py
│   ├── schemas/validation.py
│   ├── services/validator.py
│   └── constants/{states,company_types,limits}.py
├── static/
│   ├── index.html
│   ├── css/style.css
│   └── js/app.js
├── tests/
│   ├── test_validator.py
│   ├── test_api.py
│   ├── http_smoke.py
│   └── browser_smoke.py
├── docs/
│   ├── research.md
│   ├── decisions.md
│   ├── phases.md
│   ├── testing.md
│   ├── test-output.txt
│   ├── http-test-output.txt
│   └── screenshots/
├── ai-chats/implementation-notes.md
├── .github/workflows/tests.yml
├── requirements.txt
├── requirements-dev.txt
├── render.yaml
└── .python-version
```

## Tests and screenshots

```sh
python -m pytest -q
python tests/http_smoke.py
```

Actual execution in the provided environment: **54 passed** (38 validator + 16 API) using `python -m unittest discover -s tests -v`, because pytest installation was unavailable. Eight real HTTP smoke checks passed. See [test evidence and reproduction](docs/testing.md). Pytest compatible tests and GitHub Actions config are included; CI has not yet run.

**Screenshots:** browser rendering could not be verified because Chromium was missing. Follow [screenshot generation steps](docs/screenshots/README.md) and [testing instructions](docs/testing.md) to generate and verify genuine screenshots. The browser test script is provided but has not completed. No fake screenshots or accessibility audit scores.

## Deployment (public preview)

1. Use this repository or a fork under your GitHub account.
2. Check the Actions tab for pytest and Chromium runs. Download the screenshots artifact when available.
3. Sign in to Render, create a Blueprint from that repository or a Python Web Service and enter:
   - Build: `pip install -r requirements.txt`
   - Start: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
   - Health check: `/health`
   - Python 3.12 (root .python-version)
   - Free preview plan if available.
4. Once the deployment succeeds, verify actual public root, /health, /docs, POST validation and mobile rendering. Add the real URL and public repository link to this README and commit.
5. Free Render hosting is for previews and may sleep; do not rely on it as production hosting. See [FastAPI deployment](https://render.com/docs/deploy-fastapi), [free plan limitations](https://render.com/docs/free) and [Python version](https://render.com/docs/python-version).

## Design decisions and known limitations

- No MCA registration verification, database, authentication, tracking or paid APIs. The front end never sends identifiers to an external data service.
- Supported mappings are evidence-informed, not a definitive official dictionary. A syntactically matching unknown state/classification is rejected by this checker, not proof of an unissued CIN. No claim about actual present-day company location.
- CIN-like candidate detection is heuristic for damaged IDs; wrong-length records are not positionally decoded.
- No arbitrary minimum year beyond positive four-digit year, no undocumented all-zero or classification/listing cross-field rejection, no industry descriptions.
- Browser verification and public deployment pending. CSV export is deliberately deferred.
- See [technical decisions](docs/decisions.md), [phase reports](docs/phases.md), [AI collaboration summary](ai-chats/implementation-notes.md) and [research](docs/research.md).

## Official references
- [MCA portal](https://www.mca.gov.in/)
- [MCA Corporate Data Management](https://mcacdm.nic.in/company-master-details)
- [Government ASI manual](https://des.delhi.gov.in/sites/default/files/DES/generic_multiple_files/asi_instruction_manual_1.pdf#page=24)
- [FIU-IND reporting manual](https://www.fiuindia.gov.in/pdfs/quicklinks/User_Manual_Reports_FINGate_Portal.pdf#page=70)
- [MCA LLP Form 3 FAQ](https://www.mca.gov.in/content/dam/mca/pdf/Revised-Filing-Steps-and-FAQs-of-Form-3-LLP-20230607.pdf#page=4)
- Additional citations and uncertainties: [docs/research.md](docs/research.md)
