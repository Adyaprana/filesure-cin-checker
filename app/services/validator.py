"""Offline identifier parsing and validation, independent of HTTP.

Format validity is not registration verification. The state and company type
tables are a documented supported profile, not a complete official registry.
"""
import re
from datetime import datetime, timezone, timedelta
from string import ascii_lowercase, ascii_uppercase

from app.constants.company_types import CLASSIFICATION_NOTES, COMPANY_TYPES
from app.constants.states import STATE_NOTES, STATES
from app.schemas.validation import (
    BatchSummary, EntityType, IdentifierResult, ValidationIssue, ValidationResponse,
)

_ASCII_UPPER = str.maketrans(ascii_lowercase, ascii_uppercase)
_INDIA_TZ = timezone(timedelta(hours=5, minutes=30))


def normalize(value: str) -> str:
    # Unlike str.upper(), ASCII translation cannot transform ß into SS.
    return value.strip().translate(_ASCII_UPPER)


def classify(value: str) -> EntityType:
    """Infer candidates conservatively; malformed inputs may be UNKNOWN."""
    if len(value) == 21:
        return "COMPANY"
    # CIN-like start with industry digits, or a long alphanumeric sequence
    # having company-like listing/industry positions.
    if len(value) >= 12 and (
        re.match(r"^[A-Z][0-9]{5}", value)
        or (value[:1] in ("L", "U") and sum(c in "0123456789" for c in value[1:6]) >= 3)
    ):
        return "COMPANY"
    # Recognize bad prefix, separator, suffix, and a missing separator.
    if (
        (len(value) >= 4 and len(value) <= 12 and value[3] == "-")
        or (len(value) == 8 and re.fullmatch(r"[A-Z]{3}.[0-9A-Z]{4}", value))
        or re.fullmatch(r"[A-Z]{3}[0-9]{4}", value)
        or (len(value) in (7, 8, 9) and re.match(r"^[A-Z0-9]{3}", value)
            and sum(c in "0123456789" for c in value[3:]) >= 3)
    ):
        return "LLP"
    return "UNKNOWN"


def _issue(result: IdentifierResult, code: str, field: str, message: str, *, warning=False) -> None:
    (result.warnings if warning else result.errors).append(
        ValidationIssue(code=code, field=field, message=message)
    )


def _validate_cin(value: str, result: IdentifierResult, year: int) -> None:
    if len(value) != 21:
        _issue(result, "CIN_LENGTH", "identifier",
               f"CIN must contain exactly 21 characters; received {len(value)}.")
        return  # Offsets may be shifted; no speculative decoding.

    listing, industry, state, incorporated, category, registration = (
        value[0], value[1:6], value[6:8], value[8:12], value[12:15], value[15:21]
    )
    if listing in ("L", "U"):
        result.listing_status = "Listed" if listing == "L" else "Unlisted"
    else:
        _issue(result, "LISTING_STATUS", "listing_status", "Expected listing status L or U at position 1.")

    if re.fullmatch(r"[0-9]{5}", industry):
        result.industry_code = industry
    else:
        _issue(result, "INDUSTRY_CODE", "industry_code", "Industry code must contain five digits (positions 2–6).")

    if not re.fullmatch(r"[A-Z]{2}", state):
        _issue(result, "STATE_FORMAT", "state_code", "State code must contain two letters (positions 7–8).")
    else:
        result.state_code = state
        result.state_name = STATES.get(state)
        if result.state_name is None:
            _issue(result, "STATE_UNKNOWN", "state_code", f"State code {state} is not recognized by this checker.")
        elif state in STATE_NOTES:
            _issue(result, "STATE_CONTEXT", "state_code", STATE_NOTES[state], warning=True)

    if not re.fullmatch(r"[0-9]{4}", incorporated):
        _issue(result, "YEAR_FORMAT", "incorporation_year", "Incorporation year must contain four digits (positions 9–12).")
    elif not 1 <= int(incorporated) <= year:
        _issue(result, "YEAR_RANGE", "incorporation_year",
               "Incorporation year must be greater than zero and cannot be in the future.")
    else:
        result.incorporation_year = int(incorporated)

    if not re.fullmatch(r"[A-Z]{3}", category):
        _issue(result, "CLASSIFICATION_FORMAT", "company_type_code", "Company classification must contain three letters (positions 13–15).")
    else:
        result.company_type_code = category
        result.company_type_description = COMPANY_TYPES.get(category)
        if result.company_type_description is None:
            _issue(result, "CLASSIFICATION_UNKNOWN", "company_type_code",
                   f"Company classification {category} is not recognized by this checker.")
        elif category in CLASSIFICATION_NOTES:
            _issue(result, "CLASSIFICATION_CONTEXT", "company_type_code", CLASSIFICATION_NOTES[category], warning=True)

    if re.fullmatch(r"[0-9]{6}", registration):
        result.registration_number = registration
    else:
        _issue(result, "REGISTRATION_FORMAT", "registration_number", "Registration number must contain six digits (positions 16–21).")


def _validate_llpin(value: str, result: IdentifierResult) -> None:
    if len(value) != 8:
        _issue(result, "LLPIN_LENGTH", "identifier",
               f"LLPIN must contain eight characters including a hyphen; received {len(value)}.")
    if not re.fullmatch(r"[A-Z]{3}", value[:3]):
        _issue(result, "LLPIN_PREFIX", "llpin_prefix", "LLPIN prefix must contain three letters.")
    elif len(value) == 8:
        result.llpin_prefix = value[:3]
    if len(value) <= 3 or value[3] != "-":
        _issue(result, "LLPIN_HYPHEN", "identifier", "LLPIN must contain a hyphen after the third letter (AAA-1234).")
    # Avoid reporting an incorrect suffix solely because the hyphen is missing.
    suffix = value[3:] if len(value) == 7 and re.fullmatch(r"[0-9]{4}", value[3:]) else value[4:]
    if not re.fullmatch(r"[0-9]{4}", suffix):
        _issue(result, "LLPIN_SUFFIX", "llpin_suffix", "LLPIN suffix must contain four digits.")
    elif len(value) == 8 and value[3] == "-":
        result.llpin_suffix = suffix


def validate_identifier(original: str, index: int = 1, *, current_year: int | None = None) -> IdentifierResult:
    value = normalize(original)
    entity_type = classify(value)
    result = IdentifierResult(index=index, original_input=original, normalized_identifier=value, entity_type=entity_type)
    year = current_year if current_year is not None else datetime.now(_INDIA_TZ).year
    if entity_type == "COMPANY":
        _validate_cin(value, result, year)
    elif entity_type == "LLP":
        _validate_llpin(value, result)
    else:
        _issue(result, "UNKNOWN_IDENTIFIER", "identifier",
               "Cannot identify the format. Enter a 21-character CIN or an LLPIN like AAA-1234.")
    result.format_valid = not result.errors
    return result


def validate_batch(identifiers: list[str], *, current_year: int | None = None) -> ValidationResponse:
    results = []
    seen: dict[str, int] = {}
    for index, original in enumerate(identifiers, start=1):
        if not original.strip():
            continue
        result = validate_identifier(original, index, current_year=current_year)
        earlier = seen.get(result.normalized_identifier)
        if earlier is not None:
            result.duplicate_of = earlier
            _issue(result, "DUPLICATE_IDENTIFIER", "identifier",
                   f"Duplicate of input {earlier}; both entries are retained.", warning=True)
        else:
            seen[result.normalized_identifier] = index
        results.append(result)
    valid = sum(result.format_valid for result in results)
    companies = sum(result.entity_type == "COMPANY" for result in results)
    llps = sum(result.entity_type == "LLP" for result in results)
    return ValidationResponse(
        summary=BatchSummary(total=len(results), valid=valid, invalid=len(results)-valid,
                             companies=companies, llps=llps, unknown=len(results)-companies-llps),
        results=results,
    )
