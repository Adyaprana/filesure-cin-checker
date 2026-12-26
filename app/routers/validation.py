from fastapi import APIRouter
from app.schemas.validation import ValidationRequest, ValidationResponse
from app.services.validator import validate_batch

router = APIRouter(prefix="/api/v1", tags=["Validation"])


@router.post("/validate", response_model=ValidationResponse,
             summary="Validate and decode a batch of identifiers",
             responses={413: {"description": "Request exceeds body limit"},
                        422: {"description": "Invalid request schema"}})
def validate(payload: ValidationRequest) -> ValidationResponse:
    """Check format and encoded fields only. No MCA records are queried."""
    return validate_batch(payload.identifiers)
