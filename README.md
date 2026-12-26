# RegistryCheck — CIN & LLPIN Checker

A professional full-stack validation and decoding tool for Indian Corporate Identity Numbers (CINs) and Limited Liability Partnership Identification Numbers (LLPINs), developed for the FileSure engineering assessment.

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-Frontend-F7DF1E?logo=javascript&logoColor=black)
![Vercel](https://img.shields.io/badge/Vercel-Deployed-000000?logo=vercel)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-CI-2088FF?logo=githubactions&logoColor=white)

## Live Application & Submission Links

- [Live Application](https://filesure-cin-checker-delta.vercel.app/)
- [GitHub Repository](https://github.com/Adyaprana/filesure-cin-checker)
- [Interactive API Documentation](https://filesure-cin-checker-delta.vercel.app/docs)
- [Backend Health Check](https://filesure-cin-checker-delta.vercel.app/health)

> **Format validation only:** A passing identifier is not proof of registration, current listing, legal identity, compliance, or active company status. RegistryCheck validates supported identifier structures and decodes their embedded information without accessing live MCA records.

## Overview

RegistryCheck simplifies the process of understanding Indian company and LLP identifiers.

Users can paste multiple CINs and LLPINs, receive detailed validation results, identify formatting errors, and understand the information encoded within each identifier through a clean and responsive web interface.

The application is designed for chartered accountants, lawyers, business owners, compliance professionals, and anyone working with Indian corporate records.

## Features

- Bulk validation of up to 500 identifiers.
- CIN and LLPIN identification.
- Automatic whitespace and lowercase normalization.
- Field-specific validation errors.
- Multiple error detection for individual records.
- Listed and unlisted company identification.
- State and Union Territory decoding.
- Incorporation year extraction.
- Company classification decoding.
- Industry code and ROC registration number extraction.
- Duplicate identifier detection.
- Batch validation summary.
- Result filtering and pagination.
- Responsive desktop and mobile interfaces.
- REST API with interactive Swagger documentation.
- Request size limits and safe error handling.
- No database or identifier persistence.

## Technology Stack

| Layer | Technology |
|---|---|
| Backend | Python, FastAPI |
| Data Validation | Pydantic |
| Frontend | HTML5, CSS3, JavaScript |
| API Integration | REST API, Fetch API |
| Application Server | Uvicorn |
| Testing | Pytest, Unittest, HTTPX, Playwright |
| API Documentation | Swagger, OpenAPI |
| CI | GitHub Actions |
| Version Control | Git, GitHub |
| Deployment | Vercel |

## Application Architecture

```mermaid
flowchart TD
    A[User enters CINs and LLPINs] --> B[JavaScript Frontend]
    B -->|POST JSON| C[FastAPI REST API]
    C --> D[Pydantic Request Validation]
    D --> E[Identifier Validation Service]
    F[State and Company Type Mappings] --> E
    E --> G[Structured JSON Response]
    G --> H[Results Dashboard]
```

The application follows a modular architecture with clear separation of responsibilities.

- **Frontend:** Handles user input, API requests, accessibility, filtering and result visualization.
- **Router:** Defines API endpoints and communicates with the validation service.
- **Schemas:** Validate incoming requests and structure API responses.
- **Service:** Implements identifier normalization, parsing, validation and decoding.
- **Constants:** Maintain supported state codes, company classifications and application limits.

The frontend and backend are served through the same FastAPI application, reducing deployment complexity and eliminating unnecessary cross-origin configuration.

## Understanding CIN

A Corporate Identity Number is a 21-character alphanumeric identifier.

Example:

```text
L | 17110 | MH | 1973 | PLC | 019786
```

| Segment | Meaning |
|---|---|
| L | Listed company; U represents unlisted |
| 17110 | Industry code |
| MH | Maharashtra |
| 1973 | Year of incorporation |
| PLC | Public limited company |
| 019786 | ROC registration number |

The checker supports 12 company classifications and 38 state/UT codes, including documented aliases and historical territory codes.

Refer to [Research and Sources](docs/research.md) for mapping evidence, terminology differences and known limitations.

## Understanding LLPIN

An LLPIN follows a different identifier structure.

```text
AAA-1234
```

- Three alphabetic characters.
- One hyphen.
- Four numeric characters.

An LLPIN does not directly encode the incorporation year, state, industry code or CIN-style company classification.

RegistryCheck explicitly identifies unavailable information instead of generating inaccurate data.

## API Documentation

### Available Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Web application |
| GET | `/health` | Backend health status |
| GET | `/docs` | Interactive Swagger documentation |
| POST | `/api/v1/validate` | Bulk identifier validation |

### Example Request

```json
{
  "identifiers": [
    "L17110MH1973PLC019786",
    "AAA-1234",
    "AAA1234"
  ]
}
```

### Example Response Summary

```json
{
  "total": 3,
  "valid": 2,
  "invalid": 1,
  "companies": 1,
  "llps": 2,
  "unknown": 0
}
```

Each result includes:

- Original and normalized identifier.
- Entity type.
- Format validity.
- Listing status.
- State code and name.
- Industry code.
- Incorporation year.
- Company classification.
- Registration number.
- LLPIN prefix and suffix.
- Errors and warnings.
- Duplicate reference.
- Verification status.

The `verification_status` remains `not_verified` because the application does not perform official MCA registration verification.

### Test the Live API

```bash
curl -X POST https://filesure-cin-checker-delta.vercel.app/api/v1/validate \
  -H "Content-Type: application/json" \
  -d '{"identifiers":["L17110MH1973PLC019786","AAA-1234","AAA1234"]}'
```

### Error Handling

| HTTP Status | Description |
|---|---|
| 200 | Request processed, including invalid identifier results |
| 413 | Request exceeds the 512 KiB body limit |
| 422 | Invalid request structure or input constraints |
| 500 | Unexpected server error |

## Project Structure

```text
filesure-cin-checker/
├── app/
│   ├── main.py
│   ├── routers/
│   │   └── validation.py
│   ├── services/
│   │   └── validator.py
│   ├── schemas/
│   │   └── validation.py
│   └── constants/
│       ├── states.py
│       ├── company_types.py
│       └── limits.py
├── static/
│   ├── index.html
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── app.js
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
│   └── screenshots/
├── ai-chats/
├── .github/
│   └── workflows/
│       └── tests.yml
├── requirements.txt
├── requirements-dev.txt
├── render.yaml
├── .python-version
└── README.md
```

## Installation and Local Development

### Clone the Repository

```bash
git clone https://github.com/Adyaprana/filesure-cin-checker.git
cd filesure-cin-checker
```

### Windows

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
python -m uvicorn app.main:app --reload
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m uvicorn app.main:app --reload
```

### Local Endpoints

- Application: http://127.0.0.1:8000/
- Swagger: http://127.0.0.1:8000/docs
- Health: http://127.0.0.1:8000/health

## Testing and Quality Assurance

Run automated tests with:

```bash
python -m pytest -q
```

Alternatively:

```bash
python -m unittest discover -s tests -v
```

Run HTTP smoke tests:

```bash
python tests/http_smoke.py
```

### Recorded Test Results

| Test Category | Result |
|---|---|
| Validator tests | 38 passed |
| API tests | 16 passed |
| Total automated tests | 54 passed |
| HTTP smoke checks | 8 passed |
| Chromium browser checks | Passed in GitHub Actions |

The deployed application was also checked using a mixed batch of six identifiers, successfully returning four valid and two invalid results, including duplicate warnings and detailed validation errors.

- [GitHub Actions Test Run](https://github.com/Adyaprana/filesure-cin-checker/actions/runs/51953079872)
- [Detailed Testing Documentation](docs/testing.md)

### Application Screenshots

![Desktop Results](docs/screenshots/desktop-results.png)

- [Desktop Empty State](docs/screenshots/desktop-empty.png)
- [Mobile Results](docs/screenshots/mobile-results.png)

## Performance and Security

- Backend-controlled validation.
- Maximum 500 identifiers per request.
- Maximum 128 characters per input identifier.
- Maximum 512 KiB request body.
- Safe rendering of user-provided content.
- Structured error handling.
- No storage of submitted identifiers.
- No authentication or external paid API dependencies.
- Same-origin frontend and backend communication.

## Design Decisions

The project prioritizes:

1. Correctness over unnecessary complexity.
2. Clear validation feedback instead of generic errors.
3. A professional interface suitable for compliance-related workflows.
4. A modular backend that is easy to maintain and extend.
5. Transparent communication of validation limitations.
6. Minimal dependencies and straightforward deployment.
7. Responsible and evidence-based AI-assisted development.

Additional decision records are available in [Technical Decisions](docs/decisions.md).

## Deployment

RegistryCheck is publicly deployed on Vercel.

**Live URL:** https://filesure-cin-checker-delta.vercel.app/

Vercel hosts the FastAPI backend and frontend together, allowing users to access the application without authentication.

An alternative Render deployment configuration is also included through `render.yaml`.

## Known Limitations

- Format validation does not establish official MCA registration.
- Industry codes are displayed without potentially inaccurate industry descriptions.
- Some historical state and classification codes have inconsistent terminology across available sources.
- LLPINs do not encode the same information as CINs.
- Unsupported state or company codes are reported as unrecognized by this checker.
- CSV export and live MCA database integration are outside the current project scope.
- A comprehensive independent accessibility audit has not been performed.

## AI-Assisted Development

This project was developed through an AI-assisted engineering workflow covering:

- Requirements analysis.
- Research and technical planning.
- Architecture decisions.
- Backend implementation.
- Frontend development.
- API integration.
- Automated testing.
- Debugging and deployment verification.

Development decisions, implementation notes and genuine exported AI conversations are maintained separately in the [AI Chats](ai-chats/) folder as part of the FileSure assessment requirements.

## Research and References

- [Ministry of Corporate Affairs](https://www.mca.gov.in/)
- [MCA Corporate Data Management](https://mcacdm.nic.in/company-master-details)
- [Government ASI Instruction Manual](https://des.delhi.gov.in/sites/default/files/DES/generic_multiple_files/asi_instruction_manual_1.pdf#page=24)
- [FIU-IND Reporting Manual](https://www.fiuindia.gov.in/pdfs/quicklinks/User_Manual_Reports_FINGate_Portal.pdf#page=70)
- [MCA LLP Form 3 FAQ](https://www.mca.gov.in/content/dam/mca/pdf/Revised-Filing-Steps-and-FAQs-of-Form-3-LLP-20230607.pdf#page=4)
- [Complete Research Documentation](docs/research.md)

## About the Developer

### Adyaprana Pradhan

**Software Engineer | Python Backend Developer**

I am passionate about building reliable backend systems, scalable APIs, and practical full-stack applications that solve real-world problems.

I developed RegistryCheck as part of the FileSure engineering assessment to demonstrate my understanding of backend engineering, API design, structured data validation, frontend-backend integration, testing, and responsible AI-assisted software development.

My objective was to create a technically reliable, accessible, and user-friendly compliance utility while maintaining clean architecture, transparent validation rules, and a professional user experience.

### Connect With Me

[![Portfolio](https://img.shields.io/badge/Portfolio-adyaprana.com-000000?style=for-the-badge)](https://adyaprana.com/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Adyaprana_Pradhan-0A66C2?style=for-the-badge&logo=linkedin)](https://www.linkedin.com/in/adyaprana21/)
[![GitHub](https://img.shields.io/badge/GitHub-Adyaprana-181717?style=for-the-badge&logo=github)](https://github.com/Adyaprana)
[![LeetCode](https://img.shields.io/badge/LeetCode-Adyaprana-FFA116?style=for-the-badge&logo=leetcode&logoColor=black)](https://leetcode.com/u/Adyaprana/)

---

Developed by **Adyaprana Pradhan** for the **FileSure Engineering Assessment — December 2026**.