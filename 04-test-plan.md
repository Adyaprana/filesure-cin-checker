# 4. Proposed test matrix

No tests have been written or executed. Every case below is a planned fixture, not a company verification claim.

| ID | Input / action | Expected |
|---|---|---|
| V01 | L17110MH1973PLC019786 | Valid listed, Maharashtra, 1973, PLC, 019786 |
| V02 | U12345KA2020PLC000123 | Valid unlisted |
| V03 | U12345KA2020PTC000123 | Valid private |
| V04 | U12345OR2020OPC000123 | Valid OPC, Odisha |
| V05 | U12345DL2010GOI000123 | Valid government classification |
| V06 | U12345KA2019NPL000123 | Valid nonprofit |
| V07 | AAA-1234 | LLP, CIN fields null |
| V08 | aaa-1234 | Lowercase normalization |
| V09 | space + lower CIN + space | Trim, original retained |
| V10 | L17110MH1973PLC01978 | CIN length |
| V11 | U12345XX2020PTC000123 | Unknown state |
| V12 | X12345KA2020PTC000123 | Invalid listing |
| V13 | U12A45KA2020PTC000123 | Industry character error |
| V14 | U12345KA20X0PTC000123 | Year format |
| V15 | U12345KA(current year + 1)PTC000123 | Future year |
| V16 | U12345KA2020ZZZ000123 | Unknown classification |
| V17 | U12345KA2020PTC00012X | Registration digits |
| V18 | 1AA-1234 | LLP prefix |
| V19 | AAA1234 | Missing hyphen, not repaired |
| V20 | AAA_1234 | Incorrect separator |
| V21 | AAA-12X4 | Numeric suffix |
| V22 | U12345XX2099ZZZ12345X | Collect multiple errors (fixed test year) |
| V23 | <script>alert(1)</script> | Invalid; frontend renders literal input safely |
| V24 | Mixed valid CIN, invalid CIN, LLP | Ordered results and correct counts |
| V25 | AAA-1234, aaa-1234 | Both valid, second duplicate warning |
| V26 | Multiple blank lines | Ignore blanks, nonblank order maintained |
| V27 | Non-ASCII digits/letters | Invalid; no Unicode conversion into valid ASCII |
| V28 | 99999 numeric industry code | No incomplete-lookup rejection |
| V29 | Classification parameterization | All 12 supported codes |
| V30 | State parameterization | All verified accepted mappings incl. historical |
| V31 | Year 0000 / current year | Invalid / allowed |
| A01 | GET / | 200 HTML |
| A02 | GET /health | 200 status |
| A03 | GET /docs | 200 |
| A04 | POST correct schema | 200 + response contract |
| A05 | POST empty list / all blanks | 422 |
| A06 | POST missing field / numbers / objects | 422 |
| A07 | POST 501 entries | 422 |
| A08 | POST >128 char entry | 422 |
| A09 | POST >512 KiB raw body | 413 |
| A10 | POST malformed JSON | 422 with safe error |
| A11 | POST 500 valid format fixtures | 200, count 500 |
| A12 | POST invalid row in otherwise valid body | 200, row error |
| A13 | GET static assets | 200 correct content types |

## Verification
After implementation install dependencies and run `python -m pytest -q` from repository root. Record actual terminal output, test count, failures, fixes, and rerun results in docs/testing.md. Test request limits even if Content-Length is absent. Use injected year for deterministic tests. Browser manual tests: desktop 1440px, tablet 768px, mobile 375px, keyboard only, empty input, filter buttons, network failure, and max batch responsiveness. Record actual verification environment and screenshots only after running app.
