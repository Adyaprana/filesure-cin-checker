# Identifier research and supported profile
Research performed 26 December 2026. The checker validates a **documented supported format**, not a registered entity or its current legal status. Source names and URLs are retained so the candidate can verify and extend the dictionaries.

## CIN structure

The Annual Survey of Industries instruction manual [1] and FIU-IND reporting manual [2] describe a 21-character alphanumeric CIN, with the following segments. The example is the assignment fixture, not a claim about a company's actual registration.

| Positions (1-based) | Length | Encoded field | Example |
|---|---:|---|---|
| 1 | 1 | Stock-exchange listing indicator (L or U) | L |
| 2–6 | 5 | Industry code | 17110 |
| 7–8 | 2 | State/UT code | MH |
| 9–12 | 4 | Incorporation year | 1973 |
| 13–15 | 3 | Company classification | PLC |
| 16–21 | 6 | ROC registration number | 019786 |

Structural pattern: full match of `[LU][0-9]{5}[A-Z]{2}[0-9]{4}[A-Z]{3}[0-9]{6}`. The implementation checks each segment separately to surface multiple field-specific errors; mapping/domain checks follow.

MoSPI's report [3] explains that industry classification at registration can differ from current activity. Government manuals refer to NIC 2004, but contemporary CIN records can reflect changes in classification or historical data. We display the five-digit code as text (including leading zeros), not a guessed industry name; missing entries in an industry dictionary are not a reason to reject a CIN. The registration number is also text to preserve leading zeros.

## LLPIN structure
MCA's LLP Form 3 FAQ [4] uses an identifier of the form AAA-1111, and MCA's 2009 LLP incorporation list [5] shows actual three-letter/hyphen/four-digit identifiers. FIU-IND's manual [2] treats LLPIN, FLLPIN, FCRN and CIN as distinct identifier categories. For this assessment, full match of `[A-Z]{3}-[0-9]{4}` is the supported LLPIN structure: eight visible characters, seven alphanumeric characters.

LLPIN identifies the entity as an LLP. Listed/unlisted and CIN company classification are not applicable. State, incorporation year, industry and a separate six-digit ROC registration number are not encoded; the API returns null and the UI explains this. Prefix and numeric suffix are exposed as identifier components, not as inferred state/year or separately established registration information.

## Classification codes

| Code | Supported description | Evidence |
|---|---|---|
| PLC | Public limited company | [1], [2] |
| PTC | Private limited company | [1], [2] |
| OPC | One person company | MCA notice [6] includes actual OPC CIN; [8] |
| GOI | Central government company | [1], [2] |
| SGC | State government company | [1], [2] |
| NPL | Not-for-profit licensed company | [2]; [1] historically refers to Section 25 |
| FTC | Foreign-company subsidiary, private limited | [2]; [1] describes foreign private company incorporated in India |
| FLC | FLC classification; meaning varies by source | [1] describes foreign public limited company incorporated in India; [2] describes public limited financial lease company |
| GAP | Public association / guarantee classification | [1], [2] different expansion |
| GAT | Private association / guarantee classification | [1], [2] different expansion |
| ULL | Public company with unlimited liability | [1], [2] |
| ULT | Private company with unlimited liability | [1], [2] |

The checker accepts these twelve codes, returning caveats for FLC, FTC, GAP, GAT. An older government report [7] gives PUB as an illustrative public code; the more specific manuals and observed CINs use PLC. No actual PUB CIN was established in this research. We don't add unsupported aliases without evidence. The set should not be represented as an exhaustive official MCA registry. Unknown codes receive "not recognized by this checker" rather than a statement that the entity does not exist. The checker imposes no undocumented listing/classification combinations.

## State and UT mapping
The following 38 supported two-letter codes are a practical source-backed set, including legacy codes and newer aliases. Practitioner sources [8], [9] supply broad coverage; official MCA CDM portal [10] and OGD snapshot [11] are the appropriate official data sources for cross-checking actual registry records by state. No exhaustive public MCA code table was established; evidence strength varies by mapping. The app's constants are the precise implemented dictionary.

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
| JK | Jammu and Kashmir (encoded region) |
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
| OD, OR | Odisha (older and newer codes) |
| PB | Punjab |
| PY | Puducherry (formerly Pondicherry) |
| RJ | Rajasthan |
| SK | Sikkim |
| TN | Tamil Nadu |
| TG | Telangana |
| TR | Tripura |
| UP | Uttar Pradesh |
| UR, UT | Uttarakhand (both observed) |
| WB | West Bengal |

Important research decisions and corrections:

- **OD/OR:** the initial plan did not establish OD. Follow-up research found two independent registry-derived examples [18], [19] with OD CINs from 2024–25, so OD was added while retaining OR. This is secondary evidence, not independently queried MCA master data.
- **CT/CG:** CT is observed in a company disclosure [12] and secondary registry-derived samples, including 2025 [13], [20]. CG appears in one practitioner table [8]; no actual CG CIN was established, so it is not accepted as a CIN alias merely because CG is used in other contexts.
- **UR/UT:** both have observed secondary master-data-derived examples [14], [15]. Preserve whichever appears.
- **TG/TS/AP:** TG is supported by MCA notice [6], a government-hosted filing [21] and NSE-hosted public company disclosure [22]. General government abbreviation change from TS to TG [23] is not sufficient to establish TS as a CIN alias. Do not infer Telangana from an old AP code.
- **DD/DN:** encode territory labels used in older records, not present-day state boundaries or the actual current office. Neither is converted.
- **JK/Ladakh:** MCA's CDM interface [10] separately includes Ladakh in its state filter. Examples of recent companies located in Leh/Ladakh still use JK [16], [24]. Do not infer a unique LA code from a generic state/vehicle-code list; no independent LA CIN was established. For JK display an encoded regional label and warning, not a claim of current UT.
- Historical changes need actual record checks before adding further codes. Sources disagree; the app deliberately avoids copying vehicle registration, GST or ISO codes as CIN codes.

## Format validation vs official verification
MCA's official online help [17] distinguishes registration/master data from identifier values. This app does not call the MCA database or any third party. It cannot confirm existence, actual legal name, active status, latest exchange listing, current registered address, ownership, filings or compliance. Use MCA portal for official records.

## Source register
1. Government ASI instructions, section 3.3.3: https://des.delhi.gov.in/sites/default/files/DES/generic_multiple_files/asi_instruction_manual_1.pdf#page=24
2. FIU-IND, FINGate reports manual, pp. 69–71: https://www.fiuindia.gov.in/pdfs/quicklinks/User_Manual_Reports_FINGate_Portal.pdf#page=70
3. MoSPI subcommittee report, §5.1: https://mospi.gov.in/sites/default/files/press_releases_statements/final_Report_Goldar_subcommittee2mar15.pdf#page=15
4. MCA LLP Form 3 FAQ: https://www.mca.gov.in/content/dam/mca/pdf/Revised-Filing-Steps-and-FAQs-of-Form-3-LLP-20230607.pdf#page=4
5. MCA 2009 LLP list: https://www.mca.gov.in/Ministry/pdf/List%20of%20LLPs-2009.pdf#page=3
6. MCA Hyderabad STK-7 notice: https://www.mca.gov.in/Ministry/pdf/STK7HYDSEARCHABLE_31102019.pdf#page=32
7. MoSPI HLC report, §VII.41: https://mospi.gov.in/sites/default/files/publication_reports/HLC_report_25mar09.pdf#page=159
8. Practitioner CIN guide (secondary): https://learn.cspratik.com/docs/other-resources/state-codes-cin-format/
9. Legal-tool guide (secondary): https://ofinlegal.com/tools-calculators/cin-llpin-lookup/
10. MCA Corporate Data Management portal: https://mcacdm.nic.in/company-master-details
11. Official OGD ROC-wise company master data: https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data
12. Company disclosure with CT: https://iskconstrips.com/DOC/April%20to%20Septrmber-2023.pdf#page=1
13. Secondary CT example: https://indiacos.com/company/raipur-refratherm-private-limited-u23100ct2011ptc022304
14. Secondary UR example: https://www.viewaddress.com/company/2922537
15. Secondary UT example: https://indiacos.com/company/universia-space-technology-private-limited-u26511ut2025ptc018739
16. Secondary Leh/JK example: https://www.companyseekers.com/company/la-dwak-private-limited/U47990JK2026PTC020025
17. MCA online help, master data: https://www.mca.gov.in/Ministry/pdf/MCAV2Release2_Help.pdf#page=24
18. Secondary OD example: https://www.thecompanycheck.com/company/od-it-amritkal-private-limited/U63999OD2025PTC049317
19. Secondary OD example: https://www.zaubacorp.com/OD-ONLINE-HOMESEVA-PRIVATE-LIMITED-U74909OD2024PTC044988
20. Secondary recent CT example: https://www.thecompanycheck.com/company/tradeinr-private-limited/U66190CT2025PTC019319
21. Government-hosted TG disclosure: https://forestsclearance.nic.in/writereaddata/eds_UA/2014_27_05_Nov_2020_155424063_edsletter_EDSreplytoGOIfinal.pdf#page=74
22. NSE-hosted TG disclosure: https://nsearchives.nseindia.com/corporate/BHAGYANGR_17062026102715_BIL_Newspaper16062026.pdf#page=3
23. Telangana government abbreviation circular (not CIN specification): https://tgswc.telangana.gov.in/wp-content/uploads/2024/05/U.O.Note_.No_.4634-Dt.17.05.2024-TS-to-TG.pdf#page=1
24. Secondary Ladakh/JK example: https://www.thecompanycheck.com/company/ladakh-infinity-builds-private-limited/U43299JK2025PTC017837

Research limitations: source search extracts were inspected and corroborated where possible, rather than downloaded and independently crosschecked against the full official data snapshot. A formal comprehensive code dictionary remains a follow-up; no fabricated records or claimed verification.
