# GitHub verification update

The [public repository](https://github.com/Adyaprana/filesure-cin-checker) now includes the application and [screenshots](../docs/screenshots/README.md). The first browser run exposed a CSP conflict in the test. Switching to Playwright locator assertions preserved the security policy. See the [GitHub Actions run](https://github.com/Adyaprana/filesure-cin-checker/actions/runs/51953079872) for the successful rerun. All 54 pytest tests passed, along with the HTTP and Chromium checks. Render deployment and a full accessibility audit are pending.

## Original local development record

# Development phase-by-phase notes

## 1. Research and requirements
**Implemented:** Initial research plan approved, then additional source search for state aliases, with evidence from official manuals and registry-derived sources. OD added alongside OR when secondary examples were found. See research.md.
**Why:** Government and practitioner sources disagree on code labels; false precision is worse than explicit caveats.
**Files:** docs/research.md, app/constants/states.py, app/constants/company_types.py.
**Test:** Review source URLs and run mapping tests.
**Remaining:** Exhaustive official state/type dictionary verification; FLC terminology conflict. See research memo.

## 2. Architecture planning
**Implemented:** Approved route → Pydantic schema → validator service → mapping constants → JSON flow.
**Why:** No database or repository layer is needed. Same service hosts frontend and API.
**Files:** app/main.py, app/routers/validation.py, app/schemas/validation.py, app/services/validator.py, app/constants/.
**Test:** Inspect Swagger at /docs and OpenAPI at /openapi.json.
**Remaining:** None blocking the local API.

## 3. Backend
**Implemented:** ASCII normalization, CIN and LLPIN candidate detection, field checks, multiple errors, duplicate warnings, input order, summary, byte/list/line limits, health route and static mount.
**Why:** Actual validation must occur server-side and malformed rows should not reject the whole batch.
**Files:** app/routers/, app/schemas/, app/services/, app/constants/, app/main.py.
**Test:** POST a mixed batch using Swagger or the request in README.
**Remaining:** Unsupported outside-scope identifiers FCRN/FLLPIN and incomplete code authority; no MCA integration by design.

## 4. Automated tests
**Implemented:** Unit/API coverage plus actual HTTP smoke test, 54 final passing tests in unittest; pytest-compatible and CI prepared.
**Why:** Test service separately, then HTTP boundaries and contracts; deterministic year fixture.
**Files:** tests/test_validator.py, tests/test_api.py, tests/http_smoke.py, docs/test-output.txt, docs/http-test-output.txt, .github/workflows/tests.yml.
**Test:** python -m pytest -q (install dev requirements); fallback python -m unittest discover -s tests -v.
**Remaining:** pytest runner not available in provided environment; run locally or CI. CI hasn't executed on GitHub.

## 5. Frontend design
**Implemented:** Original navy/indigo interface, multiline entry panel, guide, example/clear controls, results summary/table, mobile cards, accessible labels.
**Why:** Professionals need clarity rather than decorative visuals or brand imitation.
**Files:** static/index.html, static/css/style.css.
**Test:** Start Uvicorn and open localhost:8000.
**Remaining:** Actual browser screenshot and visual inspection pending because executable missing.

## 6. Integration
**Implemented:** Real same-origin Fetch, summary counts, filters, input preservation, loading state, safe row rendering, 50-row pagination, error handling.
**Why:** Browser is a thin presentation layer and backend is source of truth. Pagination keeps DOM bounded.
**Files:** static/js/app.js, tests/browser_smoke.py.
**Test:** Sample batch: 6 identifiers, 4 passing format checks, 2 invalid (3 CIN candidates, 3 LLP candidates).
**Remaining:** Actual interactive browser verification pending; network/API verified with socket smoke tests.

## 7. Responsive and accessibility review
**Implemented:** Card transformation below 1100px; two-column mobile cards; responsive header/grid; focus, aria-live, reduced motion and labels. Static markup checks and JS parse passed.
**Why:** Mobile visitors should not need horizontal scrolling; ensure useful text independent of color.
**Files:** static/css/style.css, static/index.html, tests/browser_smoke.py, docs/testing.md.
**Test:** Run browser smoke script; inspect 375px and 320px widths and keyboard-only navigation.
**Remaining:** Runtime responsive, contrast, audit and screenshot checks not confirmed because Chromium binary absent and other browser could not access local server. Do not treat static review as completed visual test.

## 8. Documentation
**Implemented:** README with architecture, API sample, research, local setup, project structure, limits, test evidence, known limitations, deployment steps and phase notes.
**Why:** Hiring evaluator can reproduce and assess decisions.
**Files:** README.md, docs/research.md, docs/decisions.md, docs/testing.md, docs/phases.md, ai-chats/implementation-notes.md.
**Test:** Follow README from a clean venv.
**Remaining:** Add real screenshots and verified public links.

## 9. Deployment
**Implemented:** render.yaml, .python-version and GitHub Actions workflow.
**Why:** Portable single-service Python preview project. 
**Files:** render.yaml, .python-version, requirements.txt, requirements-dev.txt, .github/workflows/tests.yml.
**Test:** After repository is pushed, link it in Render and verify public root, health, docs and validation endpoint.
**Remaining:** Public GitHub repository, deployment URL, hosted smoke test. GitHub/Render accounts not connected. The candidate must publish or provide a connection. Render free service is a preview environment, not production hosting.
