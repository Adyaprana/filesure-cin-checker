# GitHub verification update

The [public repository](https://github.com/Adyaprana/filesure-cin-checker) now includes the application and [screenshots](../docs/screenshots/README.md). The first browser run exposed a CSP conflict in the test. Switching to Playwright locator assertions preserved the security policy. See the [GitHub Actions run](https://github.com/Adyaprana/filesure-cin-checker/actions/runs/51953079872) for the successful rerun. All 54 pytest tests passed, along with the HTTP and Chromium checks. Render deployment and a full accessibility audit are pending.

## Original local development record

# AI collaboration record — concise factual summary

This is a summary, not a verbatim export of chats. The candidate should include their actual AI conversation link/transcript if the assessment requires it.

1. Candidate supplied project brief, Python/FastAPI stack, user-centered requirements and the instruction to research and plan before coding.
2. Assistant conducted source searches, found conflicting FLC terminology and historical state ambiguity, and delivered a planning ZIP. No code was implemented before user approval.
3. Candidate explicitly replied: "Approved, start implementation".
4. Assistant created modular backend, candidate/field validation, security limits, API and tests. Initial 37 validator tests passed; two API checks failed before frontend files existed.
5. Assistant implemented HTML, CSS and vanilla JS frontend, reran API and unit tests (53 passed), then researched OD/OR evidence. Supported OD as well as OR, added test and reran (54 passed).
6. Tool environment lacked pytest and package installation could not resolve it, so tests were written as pytest-compatible unittest classes and executed with unittest. CI runs pytest when dependency is installed. No fabricated pytest pass.
7. Real local Uvicorn HTTP smoke test passed eight checks. JavaScript syntax and static markup checks passed.
8. Playwright launch failed because Chromium binary missing; alternate cloud browser could not reach local server. Included browser test script for candidate to run. Actual screenshots and public deployment are pending, not fabricated.
9. Candidate should personally review/fix the mappings, inspect source, run tests and browser verification locally, publish to GitHub/Render, then submit only accurate claims.

## Candidate understanding checklist
- Why API returns HTTP 200 for malformed rows but 422 for malformed request schema.
- Identify exact zero-based slices for CIN and explain why leading zeros are strings.
- Explain how original input differs from normalized input and how Unicode casing is handled.
- Explain duplicate warnings vs errors, and reconciliation of total = valid + invalid = companies + LLPs + unknown.
- Explain the two-stage validation (pattern and supported mappings), and why industry mapping is intentionally not exhaustive.
- Explain the 512 KiB ASGI streaming limit and why content length alone isn't sufficient.
- Explain textContent/DOM node safety, pagination and the distinction between format validity and official verification.
