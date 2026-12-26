# GitHub verification update

The [public repository](https://github.com/Adyaprana/filesure-cin-checker) now includes the application and [screenshots](../docs/screenshots/README.md). The first browser run exposed a CSP conflict in the test. Switching to Playwright locator assertions preserved the security policy. See the [GitHub Actions run](https://github.com/Adyaprana/filesure-cin-checker/actions/runs/51953079872) for the successful rerun. All 54 pytest tests passed, along with the HTTP and Chromium checks. Render deployment and a full accessibility audit are pending.

## Original local development record

# Testing and verification evidence

## Actual execution
- Python 3.12.16, FastAPI 0.141.1, Pydantic 2.13.4, HTTPX 0.28.1, Uvicorn 0.52.1 in the execution environment.
- 38 validator tests and 16 API tests: **54 passed** with `python -m unittest discover -s tests -v`. See [actual console output](test-output.txt).
- Cases use unittest classes intentionally discoverable by pytest. The environment did not contain pytest; attempted package installation returned "No matching distribution found for pytest". The pytest command is supplied and CI is configured, but **pytest itself was not executed** here.
- Actual socket-based Uvicorn smoke test: [eight checks passed](http-test-output.txt), including static assets, docs, mixed validation, request errors.
- JavaScript parsed successfully via `node --check static/js/app.js`.
- Static lxml inspection confirmed unique IDs, correct textarea label, language, viewport, table caption, and JavaScript literal ID references; no innerHTML in app.js.
- Initial backend-only run: 37 validator tests passed; API suite had two failed checks because the frontend files had not yet been created (root file absent and static assets 404). After implementing frontend, 53 passed. Added test for OD/OR after follow-up research; final 54 passed.

## Browser testing status
Playwright is available but the Chromium executable was absent (the /usr/bin/chromium wrapper points to a missing binary). A separate cloud browser could not reach the local application. [Original browser launch output](browser-test-output.txt) records the failure. Therefore, the responsive CSS was implemented and reviewed statically, but **actual browser rendering, browser-side filter interaction, keyboard/accessibility audit, mobile overflow checks and screenshots remain unverified**. No screenshots are manufactured. An executable browser smoke script is included to close this gap.

## Run yourself (Windows PowerShell or any activated Python environment)

```powershell
python -m pip install -r requirements-dev.txt
python -m pytest -q
python tests/http_smoke.py
```

The included tests also run with unittest if pytest is unavailable:
```powershell
python -m unittest discover -s tests -v
```

Browser smoke and screenshots:
```powershell
python -m pip install playwright
python -m playwright install chromium
# Terminal 1:
python -m uvicorn app.main:app --host 127.0.0.1 --port 8765
# Terminal 2 (same directory / activated venv):
python tests/browser_smoke.py
```

If you use a system Chromium executable, set CHROMIUM_PATH. You can also set CHECKER_BASE_URL to a validated deployed service before running the smoke test. This script uses six fixture IDs, tests the real Fetch / response, filters, empty input, 500/501 entries, page pagination, keyboard submission, simulated network/backend failure, safe hostile input, and 1440/768/375/320 widths. It generates actual screenshots in docs/screenshots/ only after launching a working browser.

Before submission, personally check desktop/mobile views in DevTools, run keyboard-only navigation, review contrast and accessibility with a browser audit, and inspect screenshots. Record actual outcomes and correct any visual defects.
