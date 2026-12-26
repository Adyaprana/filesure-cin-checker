# 6. Three-hour implementation plan (after plan approval)

| Time | Phase | Done when |
|---:|---|---|
| 0–15 min | Research follow-up & requirements | Map evidence table, resolve/flag aliases, lock scope |
| 15–25 min | Architecture | Tree, schemas, HTTP conventions and limits agreed |
| 25–60 min | Backend | Routes, constants, service, schema and bounded body complete |
| 60–85 min | Automated testing | Unit/API tests run; failures fixed or documented |
| 85–115 min | Frontend | Responsive table/card layout, input, empty/loading/error states |
| 115–130 min | Integration | Real fetch, results, counts, filters, safe rendering |
| 130–145 min | Responsiveness/accessibility | Actual desktop/mobile checks and keyboard checks |
| 145–160 min | Documentation | README, research sources, decisions, test evidence, screenshots |
| 160–180 min | Deployment | Render config, public repository/live URL if account access, smoke tests |

Deployment may take longer due to provider build queues or sign-in; do not fabricate URL or status. Core correctness > optional CSV.

## Candidate phase report format (create after each phase)
- Implemented: concrete work that was completed.
- Why: key decisions and rejected alternatives.
- Files created/changed: exact paths.
- Test it yourself: commands or UI steps.
- Evidence: actual test results, screenshots, observations.
- Remaining issues: uncertainties and next actions.

## Proposed local setup (once implemented)
```sh
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m uvicorn app.main:app --reload
python -m pytest -q
```
Open localhost:8000, /docs and /health. Exact dependency versions and commands to be verified in implementation.

## Git and deployment
Create repository with chosen public name, Git commits aligned to completed phases, no credentials or private environment files. Prepare render.yaml for the chosen free Python-compatible service (availability and plan terms must be checked at deployment). Typical build: pip install -r requirements.txt. Typical start: uvicorn app.main:app --host 0.0.0.0 --port $PORT. Health check /health. After deploy: public root, health, Swagger, mixed batch, mobile layout. If user must create/link accounts, provide exact steps and mark deployment pending until verified.

## Final project ZIP contents
Working project tree, dependency manifests, source, tests, research and decisions, actual test evidence, screenshots, deployment configuration, README with links only if actually published. Include AI collaboration notes describing prompts, independent checks and fixes accurately, not invented chat transcripts. Candidate should personally run tests and explain the implementation before submission.
