"""Public request and response contracts."""
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, StrictStr, field_validator

from app.constants.limits import MAX_IDENTIFIERS, MAX_IDENTIFIER_LENGTH

Identifier = Annotated[StrictStr, Field(max_length=MAX_IDENTIFIER_LENGTH)]
EntityType = Literal["COMPANY", "LLP", "UNKNOWN"]


class ValidationRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    identifiers: Annotated[list[Identifier], Field(min_length=1, max_length=MAX_IDENTIFIERS)]

    @field_validator("identifiers")
    @classmethod
    def require_nonblank(cls, values: list[str]) -> list[str]:
        if not any(value.strip() for value in values):
            raise ValueError("Enter at least one nonblank identifier.")
        return values


class ValidationIssue(BaseModel):
    code: str
    field: str
    message: str


class IdentifierResult(BaseModel):
    index: int
    original_input: str
    normalized_identifier: str
    entity_type: EntityType
    format_valid: bool = False
    listing_status: Literal["Listed", "Unlisted"] | None = None
    industry_code: str | None = None
    state_code: str | None = None
    state_name: str | None = None
    incorporation_year: int | None = None
    company_type_code: str | None = None
    company_type_description: str | None = None
    registration_number: str | None = None
    llpin_prefix: str | None = None
    llpin_suffix: str | None = None
    duplicate_of: int | None = None
    errors: list[ValidationIssue] = Field(default_factory=list)
    warnings: list[ValidationIssue] = Field(default_factory=list)
    verification_status: Literal["not_verified"] = "not_verified"


class BatchSummary(BaseModel):
    total: int
    valid: int
    invalid: int
    companies: int
    llps: int
    unknown: int


class ValidationResponse(BaseModel):
    summary: BatchSummary
    results: list[IdentifierResult]
