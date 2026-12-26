# 1. Research and evidence
Research date: 26 December 2026. This memo records evidence found so far, not an exhaustive official code dictionary.

## CIN field structure
The Annual Survey of Industries (ASI) instruction manual [1] and the FIU-IND reporting manual [2] describe the 21-character format. Example from the brief: `L17110MH1973PLC019786`.

| Position (1-based) | Length | Field | Example | Meaning |
|---|---:|---|---|---|
| 1 | 1 | Listing | L | Listed; U means unlisted |
| 2–6 | 5 | Industry code | 17110 | Industry code, kept as text |
| 7–8 | 2 | State code | MH | Maharashtra |
| 9–12 | 4 | Incorporation year | 1973 | Year only |
| 13–15 | 3 | Classification | PLC | Public limited company |
| 16–21 | 6 | ROC registration number | 019786 | Preserve leading zeros |

The structural expression is `[LU][0-9]{5}[A-Z]{2}[0-9]{4}[A-Z]{3}[0-9]{6}` (full match; semantic checks follow).
The ASI manual describes NIC 2004. MoSPI's report [3] warns that the code at registration may no longer describe current business operations. Therefore display the raw five-digit industry code; don't require lookup or label a syntactically correct code invalid merely for absence from a dictionary.

## LLPIN structure
MCA's LLP Form 3 FAQ [4] supplies an example such as AAA-1111. MCA's published 2009 LLP list [5] confirms three letters, hyphen, four digits in actual IDs. FIU's reporting manual groups LLPIN separately from CIN, FCRN and FLLPIN [2]. Our supported profile is a full match of `[A-Z]{3}-[0-9]{4}`, eight visible characters including hyphen, seven alphanumeric characters.
- Entity: Limited Liability Partnership.
- Listing: not applicable.
- State, year, industry, CIN-style classification and six-digit ROC number: not encoded.
- Preserve the prefix and four-digit suffix as *identifier components*, not a separately established company registration number.
- No claim that every syntactically matching LLPIN was issued.
- FCRN/FLLPIN are distinct identifiers, outside scope.

## Classification mapping
Official sources differ in terminology. Keep the original code and conservative explanation; document both descriptions when needed.

| Code | Proposed display | Evidence / qualification |
|---|---|---|
| PLC | Public limited company | [1], [2] |
| PTC | Private limited company | [1], [2] |
| OPC | One person company | MCA published notice [6] shows actual OPC CIN; practitioner guide [8] corroborates |
| GOI | Central government company | [1], [2] |
| SGC | State government company | [1], [2] |
| NPL | Not-for-profit licensed company | [2]; older [1] refers to Section 25; common modern Section 8 context |
| FTC | Foreign-company subsidiary, private limited | [2]; older [1] refers to a foreign private limited company incorporated in India |
| FLC | FLC classification (see note) | Conflicting government definitions: [1] describes foreign public limited company incorporated in India; [2] describes public limited financial lease company |
| GAP | Public association / guarantee classification | [1], [2] use different expansions |
| GAT | Private association / guarantee classification | [1], [2] use different expansions |
| ULL | Public company with unlimited liability | [1], [2] |
| ULT | Private company with unlimited liability | [1], [2] |

Do not reject FLC merely because sources conflict; explain uncertainty. Do not equate FLC/FTC to FCRN. No authoritative exhaustive MCA machine-readable list was located in the initial research, so codes beyond the supported set are reported as unrecognized by this checker, not proof of a non-existent entity. Historical MoSPI report [7] mentions PUB as an illustrative public code, inconsistent with more specific official lists and current examples; investigate before accepting it as an alias.

## State/UT candidate lookup
The two practitioner sources [8], [9] are useful for assembling a provisional mapping, but neither gives an exhaustive authority. MCA's CDM portal [10] lists state names separately, including Ladakh, and OGD master data [11] includes CIN and state fields. The proposed implementation should cross-check samples from official MCA/OGD records before finalizing this dictionary, particularly aliases. Never silently replace the encoded state code.

| Code | Label |
|---|---|
| AN | Andaman and Nicobar Islands |
| AP | Andhra Pradesh |
| AR | Arunachal Pradesh |
| AS | Assam |
| BR | Bihar |
| CH | Chandigarh |
| CT | Chhattisgarh |
| DD | Daman and Diu (legacy territory) |
| DL | Delhi |
| DN | Dadra and Nagar Haveli (legacy territory) |
| GA | Goa |
| GJ | Gujarat |
| HR | Haryana |
| HP | Himachal Pradesh |
| JK | Jammu and Kashmir (encoded historical/territorial label) |
| JH | Jharkhand |
| KA | Karnataka |
| KL | Kerala |
| LD | Lakshadweep |
| MP | Madhya Pradesh |
| MH | Maharashtra |
| MN | Manipur |
| ML | Meghalaya |
| MZ | Mizoram |
| NL | Nagaland |
| OR | Odisha (formerly Orissa) |
| PB | Punjab |
| PY | Puducherry (formerly Pondicherry) |
| RJ | Rajasthan |
| SK | Sikkim |
| TN | Tamil Nadu |
| TG | Telangana |
| TR | Tripura |
| UP | Uttar Pradesh |
| UR, UT | Uttarakhand (both codes observed in secondary master-data-derived examples) |
| WB | West Bengal |

Verification notes:
- CT observed in company disclosure [12] and master-data-derived example [13]. CG appears in [8], but no actual CIN record containing CG was confirmed during this initial search: pending.
- UR and UT have separate observed examples [14], [15]; treat both as evidence-backed candidates, confirm in official dataset.
- TG and OPC both appear in MCA's published notice [6].
- DD and DN may encode history rather than a contemporary boundary. Do not infer today's registered office or change a user's code.
- Odisha commonly appears as OR. Do not assume OD is a CIN alias purely because it is used elsewhere.
- Ladakh is listed as a state filter on MCA [10], but a unique CIN segment has not been established. LA is a transport abbreviation, not sufficient evidence for CIN; some secondary records for Leh use JK [16]. Do not invent an independent Ladakh code or claim JK establishes the current territory.
- Check candidate TS, OD, CG, LA and any other proposed aliases against actual official CIN samples; accept only with evidence. Do not copy GST, RTO or ISO code lists wholesale.

## Scope of verification
MCA's online help [17] describes separate master-data service for filed information. This application performs local format/field checks only; it has no MCA integration. A green status is not evidence of existence, current listing, active status, compliance, identity, or registration. Include link to MCA portal for independent verification.

## Sources (URLs to preserve in final repository)
1. Government ASI instructions, section 3.3.3: https://des.delhi.gov.in/sites/default/files/DES/generic_multiple_files/asi_instruction_manual_1.pdf#page=24
2. Financial Intelligence Unit – India, FINGate 2.0 reports manual, company ID format pp. 69–71: https://www.fiuindia.gov.in/pdfs/quicklinks/User_Manual_Reports_FINGate_Portal.pdf#page=70
3. MoSPI subcommittee report, §5.1: https://mospi.gov.in/sites/default/files/press_releases_statements/final_Report_Goldar_subcommittee2mar15.pdf#page=15
4. MCA LLP Form 3 FAQ: https://www.mca.gov.in/content/dam/mca/pdf/Revised-Filing-Steps-and-FAQs-of-Form-3-LLP-20230607.pdf#page=4
5. MCA 2009 LLP list: https://www.mca.gov.in/Ministry/pdf/List%20of%20LLPs-2009.pdf#page=3
6. MCA Hyderabad STK-7 notice: https://www.mca.gov.in/Ministry/pdf/STK7HYDSEARCHABLE_31102019.pdf#page=32
7. MoSPI HLC report, §VII.41: https://mospi.gov.in/sites/default/files/publication_reports/HLC_report_25mar09.pdf#page=159
8. Practitioner guide (secondary): https://learn.cspratik.com/docs/other-resources/state-codes-cin-format/
9. Legal-tool guide (secondary): https://ofinlegal.com/tools-calculators/cin-llpin-lookup/
10. MCA Corporate Data Management portal (official): https://mcacdm.nic.in/company-master-details
11. OGD ROC-wise master-data snapshot (official): https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data
12. Company self-disclosure: https://iskconstrips.com/DOC/April%20to%20Septrmber-2023.pdf#page=1
13. Master-data-derived CT example (secondary): https://indiacos.com/company/raipur-refratherm-private-limited-u23100ct2011ptc022304
14. Master-data-derived UR example (secondary): https://www.viewaddress.com/company/2922537
15. Master-data-derived UT example (secondary): https://indiacos.com/company/universia-space-technology-private-limited-u26511ut2025ptc018739
16. Master-data-derived Leh/JK example (secondary): https://www.companyseekers.com/company/la-dwak-private-limited/U47990JK2026PTC020025
17. MCA online help, master-data section: https://www.mca.gov.in/Ministry/pdf/MCAV2Release2_Help.pdf#page=24

Research limitations: source snippets establish the structure and selected usage; official comprehensive state/classification enumeration has not yet been established. Record any further verified changes and actual test results rather than calling this initial memo exhaustive.
