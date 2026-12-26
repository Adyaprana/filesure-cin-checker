# 3. Validation design and proposed API contract

## Normalization
- One identifier per line. Frontend splits LF/CRLF and skips blank lines; backend independently skips entries blank after trim.
- Original entered string retained per result. Normalize surrounding whitespace and ASCII a–z to uppercase; do not remove internal whitespace or insert punctuation. Non-ASCII alphabetic/numeric characters remain invalid (avoid Unicode uppercasing expansion).
- Preserve order; duplicates remain separate rows with DUPLICATE_IDENTIFIER warning and duplicate_of index (not an error).
- Do not destructively normalize leading zeros.
- Empty/whitespace-only batches receive HTTP 422.
- Proposed limits: 500 entries (including blanks supplied to API), 128 characters per entry, 512 KiB raw serialized request. Oversize byte payload HTTP 413; schema count/line limit HTTP 422. Valid batch with malformed identifiers HTTP 200.

## Deterministic parsing
1. Classify by structural clues: 21 characters or clear CIN-shaped long alphanumeric input => CIN candidate; eight characters, hyphen at fourth position or clear LLPIN-shaped input with missing/incorrect separator => LLPIN candidate.
2. Do not call ambiguous random input company/LLP. Use entity_type UNKNOWN and human-readable expected format message.
3. CIN: validate exact length before positional parsing. If exact length, slice by positions, validate each field independently. If wrong length, report length and don't trust shifted offsets.
4. LLPIN: validate expected length, prefix, fourth character literal ASCII hyphen and suffix. For recognizable missing-hyphen case, report missing hyphen, don't repair it.
5. CIN listing L/U, industry five ASCII digits, recognized state, year four ASCII digits and > 0 and <= current year, recognized classification, registration six ASCII digits. No arbitrary modern-year floor; historical identifiers deserve care.
6. Collect meaningful errors and decode unambiguous valid portions only. Invalid field's decoded value is null; no fabricated state or classification description.
7. Mark valid if all supported structural/domain checks pass; warning does not change validity.
8. Aggregate counters in linear time. Entity counters refer to recognized candidate types, including invalid-format candidates; add unknown count for reconciliation.

A year boundary should be testable through an injected current-year parameter or equivalent clock seam. No undocumented combinations like L+PTC will be rejected without verified rules. Industry and serial numbers with all zeros are not rejected without documented evidence.

## Proposed request (JSON example, not implemented)
```json
{
  "identifiers": ["L17110MH1973PLC019786", "AAA-1234", "U12345XX2099ZZZ12345X"]
}
```

## Result contract
Every row: index (1-based, original array position), original_input, normalized_identifier, entity_type (COMPANY, LLP, UNKNOWN), format_valid, listing_status, industry_code, state_code, state_name, incorporation_year, company_type_code, company_type_description, registration_number, llpin_prefix, llpin_suffix, errors, warnings, verification_status ("not_verified"). Nullable fields explicitly represent absent/unreliable data. Field errors contain stable code, field, message; warnings same shape. LLP has null CIN-specific fields; UI distinguishes not applicable / not encoded.

Example response for one fixture:
```json
{
  "summary": {"total": 1, "valid": 1, "invalid": 0, "companies": 1, "llps": 0, "unknown": 0},
  "results": [
    {
      "index": 1,
      "original_input": "L17110MH1973PLC019786",
      "normalized_identifier": "L17110MH1973PLC019786",
      "entity_type": "COMPANY",
      "format_valid": true,
      "listing_status": "Listed",
      "industry_code": "17110",
      "state_code": "MH",
      "state_name": "Maharashtra",
      "incorporation_year": 1973,
      "company_type_code": "PLC",
      "company_type_description": "Public limited company",
      "registration_number": "019786",
      "llpin_prefix": null,
      "llpin_suffix": null,
      "errors": [],
      "warnings": [],
      "verification_status": "not_verified"
    }
  ]
}
```

## Error vocabulary
| Error code | User-facing message |
|---|---|
| UNKNOWN_IDENTIFIER | Cannot identify the format. Enter a 21-character CIN or an LLPIN like AAA-1234. |
| CIN_LENGTH | CIN must contain exactly 21 characters. |
| LISTING_STATUS | Expected listing status L or U at position 1. |
| INDUSTRY_CODE | Industry code must contain five digits. |
| STATE_FORMAT | State code must contain two letters. |
| STATE_UNKNOWN | State code XX is not recognized by this checker. |
| YEAR_FORMAT | Incorporation year must contain four digits. |
| YEAR_RANGE | Incorporation year must be greater than zero and cannot be in the future. |
| CLASSIFICATION_FORMAT | Company classification must contain three letters. |
| CLASSIFICATION_UNKNOWN | Company classification ZZZ is not recognized by this checker. |
| REGISTRATION_FORMAT | Registration number must contain six digits. |
| LLPIN_LENGTH | LLPIN must contain eight characters including a hyphen. |
| LLPIN_PREFIX | LLPIN prefix must contain three letters. |
| LLPIN_HYPHEN | LLPIN must contain a hyphen after the third letter. |
| LLPIN_SUFFIX | LLPIN suffix must contain four digits. |
| DUPLICATE_IDENTIFIER (warning) | This identifier also appears earlier in the batch. |

## HTTP errors
422 wrong/missing/empty schema, too many rows, line too long; 413 payload exceeds byte cap; 500 generic server error; 200 mixed batch with per-row errors. Frontend must render messages safely and avoid clearing the user's input on failure.
