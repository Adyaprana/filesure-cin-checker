# 7. Decision log and review gate

## Proposed decisions for approval
1. FastAPI single-service deployment, vanilla JS frontend; no DB because no storage required.
2. Syntax and supported code validation only; registration verification not performed.
3. Treat duplicate inputs as warnings and preserve them in input order.
4. Use ASCII-only matching and trim/uppercase without substantive corrections.
5. Store industry codes and registration suffixes as strings; no guessed industry labels.
6. Require recognized state and classification codes for green status, with documented coverage and no claim that unknown codes imply nonexistence.
7. Display FLC and other ambiguous codes conservatively with evidence notes.
8. Distinguish recognizable malformed CIN/LLPIN candidates from unknown input; candidate counts may include invalid rows.
9. Batch limit 500, entry limit 128 characters, body limit 512 KiB.
10. CSV only if core implementation and testing are finished.

## Phase status
| Phase | Status |
|---|---|
| Research | Initial research completed; authoritative exhaustive mapping unresolved |
| Architecture | Proposed, pending candidate review |
| Backend | Not started |
| Automated testing | Not started |
| Frontend | Not started |
| Integration | Not started |
| Responsive/accessibility review | Not started |
| Documentation | Planning documents only |
| Deployment | Not started |

## Candidate approval
Approval to begin coding must be given separately. Request any modifications or approve the proposed rules and architecture. The candidate should be able to explain route vs schema vs service, why same-origin Fetch is used, how normalized input and original input differ, duplicate and error handling, how fields are parsed, and why a structurally valid ID is not an official registry verification.
