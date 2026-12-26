> Exported with **GPTAha Free**. [Remove watermark & unlock unlimited exports →](https://www.gptaha.com/pricing?utm_source=export_watermark)

# Build CIN Checker

**User:**

## Project context

I am Adyaprana Pradhan, a software engineering candidate completing a take-home assignment for FileSure ([https://filesure.in/](https://filesure.in/)).



I need to build a professional, production-quality, full-stack CIN and LLPIN validation and decoding application for Indian companies and Limited Liability Partnerships.



The application must be understandable to chartered accountants, lawyers, business owners and first-time visitors.



This is an assessment of my software engineering skills, design decisions, AI collaboration, testing and understanding of the implementation.

## Primary objective

Build a web application where users can paste multiple CINs and LLPINs, one per line, and receive detailed validation and decoded information for every identifier.



Required results:

- Valid or invalid format
- Precise validation errors
- Company or LLP
- Listed or unlisted
- State or Union Territory
- Year of incorporation
- Company classification
- Industry code, where available
- Registration number, where available

## 1. Research before implementation

Research CIN and LLPIN structures using reliable sources, prioritizing the Ministry of Corporate Affairs and other official Indian government publications.



Document the research and source URLs in the repository.



A CIN consists of 21 characters divided into six segments:

- Position 1: Listing status
- Positions 2–6: Five-digit industry code
- Positions 7–8: State code
- Positions 9–12: Incorporation year
- Positions 13–15: Company classification
- Positions 16–21: Registration number

Example:



`L17110MH1973PLC019786`



An LLPIN follows a different identifier structure.



Example:



`AAA-1234`



Research all supported state codes, historical state codes, Union Territory codes and company classification codes.



Pay particular attention to:

- PLC
- PTC
- OPC
- GOI
- SGC
- NPL
- FTC
- FLC
- GAP
- GAT
- ULL
- ULT

Do not assume that this list is exhaustive. Verify definitions against reliable sources.



Do not fabricate company names, MCA records, industry descriptions or official registration information.



Distinguish format validation from official MCA registration verification.



For LLPINs, display information that cannot be decoded as “Not encoded in LLPIN” or “Not applicable”, as appropriate.

## 2. Technology stack

Use:

- Python
- FastAPI
- Pydantic
- HTML5
- CSS3
- Vanilla JavaScript
- REST API
- Pytest
- Git and GitHub

Use FastAPI to serve both the frontend and backend from the same application to simplify deployment.



Avoid unnecessary dependencies, databases, authentication, paid APIs and complex frameworks.



The backend must perform actual validation. The frontend must communicate with it through a REST API using Fetch.



Do not implement the entire validation system only in JavaScript.

## 3. Backend architecture

Follow a clean, modular architecture with separation of responsibilities.



Implement:

- API routes
- Validation services
- Request and response schemas
- State code mappings
- Company type mappings
- Identifier parsing logic
- Error handling
- Automated tests

Create the following endpoints:

### GET /

Serve the frontend application.

### GET /health

Return the application's health status.

### POST /api/v1/validate

Accept a batch of CINs and LLPINs and return structured validation results.



Every result should include:

- Original input
- Normalized identifier
- Entity type
- Format validity
- Listing status
- Industry code
- State code
- State name
- Incorporation year
- Company type code
- Company type description
- Registration number
- Detailed validation errors

Include summary statistics:

- Total identifiers
- Valid identifiers
- Invalid identifiers
- Companies
- LLPs

Use sensible request limits and proper HTTP status codes.



Provide interactive API documentation through FastAPI Swagger at `/docs`.

## 4. Validation requirements

The validation engine is the project's most important component.



Handle:

- Empty input
- Leading and trailing whitespace
- Lowercase identifiers
- Multiple blank lines
- Incorrect identifier length
- Incorrect listing status
- Invalid industry code character format
- Unknown state codes
- Invalid incorporation year format
- Future incorporation years
- Unknown company classification codes
- Incorrect registration number format
- Invalid LLPIN prefix format
- Missing or incorrect LLPIN hyphen
- Invalid LLPIN numeric suffix
- Special characters
- Duplicate identifiers
- Mixed CIN and LLPIN batches
- Very large inputs

Preserve input order.



Normalize surrounding whitespace and lowercase letters, but do not silently correct substantive mistakes.



Whenever possible, provide field-specific errors instead of a generic “Invalid CIN” message.



Example:

- Expected listing status L or U at position 1.
- State code XX is not recognized.
- Incorporation year cannot be in the future.
- Registration number must contain six digits.
- LLPIN must follow the format AAA-1234.

Collect multiple errors when meaningful.



Do not claim an industry code is invalid solely because an incomplete industry mapping does not contain it.



Clearly label the difference between a structurally valid identifier and an officially verified registered entity.

## 5. UI/UX design

Design a premium, trustworthy Indian compliance intelligence tool suitable for professional customers.



Take inspiration from modern financial and enterprise SaaS products, without directly copying proprietary interfaces.



Design principles:

- Clean and minimal
- Professional typography
- Generous whitespace
- Consistent spacing
- Neutral backgrounds
- Deep navy or indigo primary colour
- Green validation indicators
- Red error indicators
- Subtle borders and shadows
- Accessible contrast
- Responsive layouts
- Minimal animations

Avoid excessive gradients, unnecessary glass effects, decorative graphics and clutter.

### Header

- Application identity
- CIN & LLPIN Checker
- A concise description of the tool

### Input section

- Large multiline textarea
- Clear placeholder with examples
- Live identifier count
- Load example button
- Clear input button
- Validate identifiers button
- Loading and processing states

Allow keyboard navigation and appropriate keyboard shortcuts.

### Results dashboard

Display summary cards:

- Total checked
- Valid
- Invalid
- Companies
- LLPs

### Results section

Desktop:



Display a clean, readable table with appropriate columns and detailed error messages.



Mobile:



Convert results into responsive cards without requiring horizontal scrolling.



Include:

- Valid or invalid status
- Identifier
- Entity type
- Listing status
- State
- Incorporation year
- Company classification
- Validation details

Allow users to filter results by:

- All identifiers
- Valid
- Invalid
- Companies
- LLPs

Consider a CSV export feature only after all core requirements are implemented and tested.

### Empty state

Display a useful, visually polished empty state that guides users to paste their identifiers.

### Error and loading states

Provide clear feedback for:

- No input
- Invalid formats
- Request limits
- Network errors
- Backend failures
- Large batches

### CIN format explanation

Include a compact visual explanation of the six CIN segments.



Example:



`L | 17110 | MH | 1973 | PLC | 019786`



Explain each segment in plain English.

## 6. Performance and security

- Validate input on the backend regardless of frontend checks.
- Avoid unsafe HTML injection when displaying user input.
- Do not store submitted identifiers.
- Avoid unnecessary third-party tracking.
- Handle malicious input safely.
- Limit request size and number of identifiers.
- Avoid blocking the interface when displaying large results.
- Use semantic HTML and accessible form labels.

## 7. Suggested project structure
```text
filesure-cin-checker/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── routers/
│   │   └── validation.py
│   ├── services/
│   │   └── validator.py
│   ├── schemas/
│   │   └── validation.py
│   └── constants/
│       ├── states.py
│       └── company_types.py
├── static/
│   ├── index.html
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── app.js
├── tests/
│   ├── test_validator.py
│   └── test_api.py
├── docs/
│   └── research.md
├── ai-chats/
│   └── .gitkeep
├── requirements.txt
├── .gitignore
├── README.md
└── render.yaml
```

Adjust this structure only when there is a clear technical reason.

## 8. Testing

Create automated tests for both the validator and the API.



Cover at minimum:

- Valid listed company
- Valid unlisted company
- Private limited company
- One-person company
- Government company
- Non-profit company
- Valid LLPIN
- Lowercase input
- Surrounding whitespace
- Invalid length
- Invalid state code
- Invalid listing status
- Future year
- Invalid company type
- Invalid registration number
- Incorrect LLPIN format
- Mixed batches
- Duplicate entries
- Empty request
- Oversized request

Use examples as format-validation fixtures, not as claims that the entities exist.



Run the tests and report the actual results. Never fabricate passing tests.

## 9. Deployment

Prepare the project for deployment on a free Python-compatible hosting platform.



The final application must:

- Have a public live URL.
- Work without authentication.
- Have a publicly accessible GitHub repository.
- Include all dependencies and startup commands.
- Work on desktop and mobile.

## 10. README documentation

Create a professional GitHub README including:

- Project overview
- Live demo
- Screenshots
- Features
- Technology stack
- Architecture diagram
- CIN and LLPIN research
- API documentation
- Installation instructions
- Testing instructions
- Deployment instructions
- Design decisions
- Known limitations
- Official reference sources

## 11. AI collaboration rules

This is a hiring assessment, so I need to understand the actual implementation.



Do not blindly generate the entire project without explaining your decisions.



Follow these development phases:

1. Research and requirements analysis.
2. Architecture planning.
3. Backend implementation.
4. Validation and API testing.
5. Frontend design.
6. Frontend-backend integration.
7. Responsiveness and accessibility testing.
8. Documentation.
9. Deployment.

Explain important decisions before making them.



After each phase, provide:

- What was implemented
- Why it was implemented that way
- Files created or modified
- How I can test it myself
- Remaining issues

Identify uncertainties, mistakes and actual corrections honestly. Final expectation

Build a reliable, visually polished, deployment-ready application that prioritizes correctness, clarity, maintainability and professional design.

Keep the original three-hour assessment scope in mind. Prioritize core functionality before optional enhancements.

Start with research, the proposed architecture, and an implementation plan. Do not begin coding until I have reviewed the plan.  **4. Application architecture**    flowchart TD\
&#x20;   A[User enters CINs and LLPINs] --> B[Frontend]\
&#x20;   B -->|POST request| C[FastAPI REST API]\
&#x20;   C --> D[Pydantic Request Validation]\
&#x20;   D --> E[Identifier Validation Service]\
&#x20;   E --> F[State and Company Type Mappings]\
&#x20;   F --> G[Structured JSON Response]\
&#x20;   G --> H[Results Dashboard]   ok give me as azip fill with all bit details after each part

---

**Assistant:**

I’ll verify the identifier rules and code mappings first, then prepare the architecture, implementation sequence, test strategy, and ZIP delivery plan for your review. No application code until you approve.

---

**Assistant:**

I found an important source conflict: two government manuals describe FLC differently, and secondary state-code lists disagree on some codes. I’ll document those differences rather than present uncertain mappings as official facts.

---

**Assistant:**

Ad, I've prepared the **FileSure CIN & LLPIN Checker planning package**, including research, architecture, API design, validation rules, test cases, UI/UX design and a phase-by-phase implementation strategy.

<row align="center">
  <icon name="file-archive" size="3xl" color="secondary"/>
  <box gap=1>
    [FileSure_CIN_Checker_Planning.zip](sandbox:/mnt/data/FileSure_CIN_Checker_Planning.zip)
    <caption>8 Markdown documents · ZIP verified</caption>
  </box>
</row>

## 1. ZIP contents

| File | Details |
|---|---|
| `README.md` | Project overview and review instructions |
| `01-research.md` | CIN and LLPIN research with 17 reference sources |
| `02-architecture.md` | Application architecture and folder structure |
| `03-validation-api.md` | Validation logic, API contracts and error handling |
| `04-test-plan.md` | 44 planned validator and API test scenarios |
| `05-ui-ux.md` | Professional responsive frontend design |
| `06-execution-plan.md` | Three-hour development and deployment strategy |
| `07-review-log.md` | Technical decisions and phase completion tracking |

## 2. Application architecture

```mermaid
flowchart TD
    A[User enters CINs and LLPINs] --> B[Frontend]
    B -->|POST request| C[FastAPI REST API]
    C --> D[Pydantic Request Validation]
    D --> E[Identifier Validation Service]
    F[State and Company Type Mappings] --> E
    E --> G[Structured JSON Response]
    G --> H[Results Dashboard]
```

The backend will be responsible for all actual validation. JavaScript will handle user interaction, API communication, filtering and results presentation.

## 3. Implementation schedule

| Phase | Duration |
|---|---:|
| Research and requirements | 15 min |
| Architecture planning | 10 min |
| Backend implementation | 35 min |
| Automated testing | 25 min |
| Frontend development | 30 min |
| API integration | 15 min |
| Responsiveness and accessibility | 15 min |
| Documentation | 15 min |
| Deployment | 20 min |
| **Total** | **180 min** |

## 4. Important research findings

- Government publications confirm the six-segment CIN structure. <Cite refs={["turn493773437search54","turn981983981search70"]}/>
- Official MCA documents support the `AAA-1234` LLPIN format. <Cite refs={["turn981983981search71","turn981983981search73"]}/>
- Some government publications provide conflicting interpretations of `FLC`. These differences are documented rather than hidden. <Cite refs={["turn981983981search69","turn981983981search70"]}/>
- Some historical state-code aliases still require verification against official records.
- A structurally valid CIN or LLPIN does not establish that the entity is officially registered or currently active.

## 5. Development progress

<card gap={2}>
  {#each ["Initial research","Architecture proposal","Validation design","Test planning","UI/UX planning"] as phase}
    <row align="center">
      <icon name="check-circle-filled" color="success" size="lg"/>
      <text>{phase}</text>
      <spacer/>
      <badge color="success">Prepared</badge>
    </row>
  {/each}
  <divider/>
  {#each ["Backend implementation","Automated test execution","Frontend implementation","Integration","GitHub and live deployment"] as phase}
    <row align="center">
      <icon name="circle-dashed" color="secondary" size="lg"/>
      <text>{phase}</text>
      <spacer/>
      <badge>Pending</badge>
    </row>
  {/each}
</card>

**I have intentionally not started coding**, following your instruction to review the plan first. The ZIP contains planning documents, not a working application, and no test results or deployment claims have been fabricated.

Once you approve, we can build the complete application and deliver a separate production-ready ZIP containing the source code, phase-by-phase explanations, actual test results, documentation and deployment configuration.

**Reply "Approved, start implementation" to proceed.**

---

**User:**

**Approved, start implementation"**

---

**Assistant:**

Approved. I’ll build the backend first, run the validation/API tests, then integrate the responsive frontend and package the working project with actual test evidence and phase notes.

---

**Assistant:**

I’m keeping validation deterministic and local: the server will decode supported fields, preserve duplicates and their order, and return structured errors. The environment has FastAPI and Playwright, but pytest is not installed and package installation was blocked; I’ll use pytest-compatible unittest cases so I can still execute the actual tests here.

---

**Assistant:**

The backend is responding correctly to a mixed sample batch, including missing LLPIN hyphens and multiple errors in a single CIN. I’m now testing the boundaries, duplicate handling, mapping coverage, and request-size enforcement before building the UI.

---

**Assistant:**

All 37 validator tests passed. The first API test run also confirmed the validation behavior; two expected checks failed because the HTML/CSS/JS files do not exist yet. I’ll add those now and rerun the entire suite, rather than report the incomplete run as green.

---

**Assistant:**

The complete automated API and validator suite now passes: 53 tests. The first browser smoke test could not launch because the local Chromium executable was missing; I’m checking whether another browser route is available for the actual responsive-layout tests and screenshots.

---

**Assistant:**

::browser-complete{title="Local preview was unreachable"}

---

**Assistant:**

The follow-up research found newer registry-derived examples using `OD` for Odisha, alongside the older `OR` code. I’m adding both with explicit evidence in the research notes. The real HTTP smoke test also passed, including the health endpoint, static files, mixed results, and 413/422 responses.

---

**Assistant:**

The application and documentation are complete. The final backend suite is now at 54 passing tests, and the real Uvicorn HTTP checks are green. I’ll package the source with the test logs, phase reports, and deployment configuration; screenshots and hosted verification remain pending because the browser and hosting accounts were unavailable.

---

**Assistant:**

Ad, the full-stack **CIN & LLPIN Checker — RegistryCheck** implementation is ready, along with source code, research documentation, automated tests and phase-by-phase development reports.

<card gap={3}>
  <row align="center">
    <icon name="file-archive" size="3xl" color="secondary"/>
    <box gap=1>
      **Complete project ZIP**

      [FileSure_CIN_Checker_Complete.zip](sandbox:/workspace/scratch/58485f2cb986/FileSure_CIN_Checker_Complete.zip)
      <caption>37 files · ZIP integrity verified</caption>
    </box>
  </row>
  <divider/>
  <grid columns={3}>
    <grid-item>
      <title size="2xl" color="success" tabularNums={true}>54</title>
      <caption>Tests passed</caption>
    </grid-item>
    <grid-item>
      <title size="2xl" tabularNums={true}>38</title>
      <caption>State codes</caption>
    </grid-item>
    <grid-item>
      <title size="2xl" tabularNums={true}>12</title>
      <caption>Company classifications</caption>
    </grid-item>
  </grid>
</card>

## 1. Implementation status

| Development phase | Status |
|---|---|
| Research and requirements | <badge color="success">Completed</badge> |
| Application architecture | <badge color="success">Completed</badge> |
| FastAPI backend | <badge color="success">Completed</badge> |
| Validation engine | <badge color="success">Completed</badge> |
| Automated testing | <badge color="success">54 passed</badge> |
| Frontend implementation | <badge color="success">Completed</badge> |
| API integration | <badge color="success">HTTP verified</badge> |
| Browser and mobile verification | <badge color="warning">Pending verification</badge> |
| Project documentation | <badge color="success">Completed</badge> |
| Deployment configuration | <badge color="success">Completed</badge> |
| Public GitHub repository and live URL | <badge color="warning">Pending</badge> |

## 2. Features implemented

- Batch validation of up to 500 CINs and LLPINs.
- Field-specific errors and decoded information.
- Duplicate detection and input normalization.
- Professional navy-and-indigo interface.
- Responsive desktop tables and mobile cards.
- Summary dashboard, result filters and pagination.
- FastAPI Swagger documentation.
- Request-size limits and safe rendering of user input.
- Render deployment configuration and GitHub Actions testing workflow.

## 3. Actual testing results

<card gap={2}>
  {#each [{name:"Validator tests",count:38},{name:"REST API tests",count:16},{name:"Live local HTTP smoke checks",count:8}] as item}
    <row align="center">
      <icon name="check-circle-filled" color="success" size="lg"/>
      <text>{item.name}</text>
      <spacer/>
      <text color="success" weight="medium">{item.count} passed</text>
    </row>
  {/each}
</card>

The 54 automated tests passed using Python's `unittest` runner. They are also pytest-compatible, but pytest itself could not be executed because its installation was unavailable in the current environment.

## 4. Open the project in VS Code

After downloading the ZIP, execute these commands **one by one in PowerShell**.

**Step 1 — Extract the project**

```powershell
Expand-Archive -Path "C:\Users\kiit\Downloads\FileSure_CIN_Checker_Complete.zip" -DestinationPath "C:\A_MY THINGS\001"
```

**Step 2 — Enter the project directory**

```powershell
cd "C:\A_MY THINGS\001\filesure-cin-checker"
```

**Step 3 — Open VS Code**

```powershell
code .
```

**Step 4 — Create the virtual environment**

```powershell
python -m venv .venv
```

**Step 5 — Activate it**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Step 6 — Install dependencies**

```powershell
pip install -r requirements-dev.txt
```

**Step 7 — Run the application**

```powershell
python -m uvicorn app.main:app --reload
```

## 5. Application URLs

| Page | URL |
|---|---|
| Application | [localhost:8000](http://localhost:8000/) |
| Swagger API documentation | [localhost:8000/docs](http://localhost:8000/docs) |
| Health check | [localhost:8000/health](http://localhost:8000/health) |

## 6. Understand each development phase

I've included detailed explanations inside the project:

| Document | Purpose |
|---|---|
| `README.md` | Complete project documentation |
| `docs/research.md` | Identifier research and 24 reference sources |
| `docs/phases.md` | Implementation details after each development phase |
| `docs/decisions.md` | Technical decisions and trade-offs |
| `docs/testing.md` | Reproducible testing instructions |
| `docs/test-output.txt` | Actual automated test output |
| `ai-chats/implementation-notes.md` | Factual AI collaboration summary |

## 7. Remaining work before submission

- Verify the frontend in an actual desktop and mobile browser, and generate genuine screenshots. The browser executable was unavailable in my environment.
- Review the documented uncertainties around historical state codes and company classifications.
- Publish the repository on GitHub.
- Deploy to Render and verify the public live URL.

You can connect GitHub and Render if you want me to help complete the publication and deployment steps.

**The core application is implemented and backend-tested, but it is not yet a fully verified, publicly deployed submission.**

---

**Assistant:**

I’ll check the GitHub repository for existing work, then publish the implementation while preserving your planning documents.

---

**Assistant:**

I found your public repository with the eight planning files. All 54 tests and eight HTTP checks passed again locally. I’ll preserve the original README as `PLANNING.md` and add a GitHub Actions step to run Chromium and capture screenshots.

---

**User:**

[https://github.com/Adyaprana/filesure-cin-checker](https://github.com/Adyaprana/filesure-cin-checker) in this repo

---

**Assistant:**

I verified [Adyaprana/filesure-cin-checker](https://github.com/Adyaprana/filesure-cin-checker). It’s public, and `main` still contains your eight planning files. **GitHub rejected the upload with a 403 permission error.** No files changed.

Your GitHub account is connected, but the connector has no repository access configured.

1. Open [GitHub connector settings](https://github.com/apps/chatgpt-codex-connector/installations/select_target) and select **Adyaprana**.
2. Choose **Only select repositories**, select **filesure-cin-checker**, then click **Install** or **Save**.

Reply **Done** after saving. I’ll retry the upload to that repository, preserve your planning files, and verify the commit on `main`.

---

**User:**

done bro

---

**Assistant:**

I’ll recheck access and the latest commit on `main`, then retry the upload and verify what GitHub receives.

---

**Assistant:**

GitHub accepted the push to `main`. I’ll verify the published files and check whether the automated tests have started.

---

**Assistant:**

GitHub Actions passed both pytest and the HTTP smoke tests. Chromium is installing now for the desktop and mobile checks. I also verified that `PLANNING.md` matches your original README byte for byte.

---

**Assistant:**

The desktop filters and all three smaller viewport checks passed. Chromium then blocked a JavaScript expression used by the test. I’ll switch the test to Playwright’s built-in assertions and keep the app’s security policy intact.

---

**Assistant:**

I retrieved the actual desktop and mobile screenshots from GitHub Actions. I’ll add them to the README and update the testing notes with the rerun result.

---

**Assistant:**

Done, Ad! The complete application is now pushed to your public GitHub repository.

**[View FileSure CIN Checker on GitHub](https://github.com/Adyaprana/filesure-cin-checker)**

| Verification | Result |
|---|---|
| Backend implementation | ✅ Published |
| Frontend implementation | ✅ Published |
| Pytest | ✅ 54 passed |
| HTTP smoke tests | ✅ 8 passed |
| Desktop browser testing | ✅ Passed |
| Mobile responsiveness | ✅ Passed |
| Actual screenshots | ✅ Uploaded |
| GitHub Actions | ✅ Passed |
| Original planning files | ✅ Preserved |
| Live deployment | ⏳ Pending |

[View successful GitHub Actions run](https://github.com/Adyaprana/filesure-cin-checker/actions/runs/51953079872)

**Next step: Render deployment.** Connect your Render account so we can deploy the application and obtain the public live URL for your FileSure submission. A full manual accessibility audit also remains pending.

---

**User:**

[https://filesure-cin-checker-delta.vercel.app/](https://filesure-cin-checker-delta.vercel.app/) deploymen done just verified it oncs

---

**Assistant:**

I’ll check the public page, health endpoint, and a mixed batch of valid and invalid identifiers on Vercel.

---

**Assistant:**

::browser-complete{title="Verified live deployment and validation"}

---

**Assistant:**

✅ **Deployment verified successfully, bro!**

I tested your [live Vercel application](https://filesure-cin-checker-delta.vercel.app/) directly.

| Check | Result |
|---|---|
| Public website | ✅ Working |
| FastAPI backend | ✅ Working |
| Health endpoint | ✅ Healthy |
| CIN decoding | ✅ Passed |
| LLPIN validation | ✅ Passed |
| Duplicate detection | ✅ Passed |
| Field-specific errors | ✅ Passed |
| Authentication-free access | ✅ Working |

**Live sample test:** 6 identifiers checked, 4 valid and 2 invalid, exactly as expected.

### Submission links

- [Live application](https://filesure-cin-checker-delta.vercel.app/)
- [GitHub repository](https://github.com/Adyaprana/filesure-cin-checker)
- [API documentation](https://filesure-cin-checker-delta.vercel.app/docs)
- [Health check](https://filesure-cin-checker-delta.vercel.app/health)

Your deployment is working correctly. The remaining documentation task is updating the GitHub README with your live Vercel URL.

---

*This file was created with GPTAha Free. [Upgrade to remove this notice →](https://www.gptaha.com/pricing?utm_source=export_watermark)*
