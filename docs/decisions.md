# Design decisions

| Decision | Rationale | Tradeoff |
|---|---|---|
| Same-origin FastAPI + static HTML/CSS/JS | One service, straightforward deployment and Fetch, no CORS configuration | No standalone frontend hosting |
| Strict request model, tolerant per-row validation | Bad schema/limits = HTTP error; malformed identifiers = normal result rows | API consumer must inspect per-row status |
| Pure validation service and data constants | Easy testing, no database or network dependency | Reference coverage must be maintained |
| ASCII-only casing and field matches | Prevent Unicode expansions and lookalike digits from becoming valid | Non-ASCII letters/digits rejected |
| Return original plus normalized input | Auditable normalization, preserve order | Two strings per result |
| Preserve duplicates, mark warnings | Reconciles results to user inputs | Counts are entries, not distinct entities |
| Decode only unambiguous valid portions | Precise errors without speculation | Wrong-length CIN doesn't show potentially misleading partial fields |
| Industry/registration numbers kept as strings | Preserve leading zeros; no fabricated descriptions | Does not determine business activity |
| Year greater than zero and no future years | Avoid arbitrary modern lower limit; India time for year boundary | Historical plausibility not checked |
| Recognized mapping checks, caveats | Fits assessment without claiming MCA verification | Unknown codes may be authentic codes outside the supported profile |
| Entity candidate inference | Useful field errors even with obvious mistakes | Random or ambiguous strings may be unknown; candidate count not registration claim |
| Browser rendering via DOM nodes | User-supplied text never treated as HTML | More JS than string templates |
| Bound body size and list/line lengths | Resource protection; streaming limit not dependent on Content-Length | Large batches must be split |
| 50 result rows per page | Reduces DOM work with 500-entry batches | Pagination controls |
| No optional CSV export | Prioritize correctness, testing and core scope | User cannot export CSV in v1 |
| Neutral independent name RegistryCheck | Avoid suggesting official MCA or FileSure affiliation | Name can be changed easily in HTML |
| Render free preview deployment | One Python service with health check | Free instances can sleep and are not meant for production use |

## Security and accessibility
- API enforces 500 entries, 128 characters each and 512 KiB raw body. Invalid schemas do not echo submitted strings. POST responses use no-store.
- The app performs no database operations, no external record lookups, and no client storage or analytics. The default Swagger UI may load its documentation resources from CDN; the core checker has no external assets.
- UI uses a Content Security Policy, no HTML injection, native form controls, semantic table, live messages, focus styling, keyboard shortcut, text statuses as well as color and reduced-motion styling.
- No authentication necessary for this local stateless validator. Hosting-provider operational logs, DDoS controls, limits and runtime policies remain separate concerns; no claim of independent security audit.
