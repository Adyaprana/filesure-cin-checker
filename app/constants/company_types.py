"""Supported classifications, with source conflicts disclosed."""
COMPANY_TYPES: dict[str, str] = {
    "PLC": "Public limited company",
    "PTC": "Private limited company",
    "OPC": "One person company",
    "GOI": "Central government company",
    "SGC": "State government company",
    "NPL": "Not-for-profit licensed company",
    "FTC": "Foreign-company subsidiary, private limited",
    "FLC": "FLC classification (definition varies by source)",
    "GAP": "Public association / guarantee classification",
    "GAT": "Private association / guarantee classification",
    "ULL": "Public company with unlimited liability",
    "ULT": "Private company with unlimited liability",
}

CLASSIFICATION_NOTES = {
    "FLC": (
        "Government manuals differ: FIU-IND describes a public financial lease company; "
        "the ASI manual describes a foreign public limited company incorporated in India. "
        "Consult MCA records for the actual classification."
    ),
    "FTC": "Older and newer government manuals describe this foreign-company classification differently. Consult MCA records for specifics.",
    "GAP": "Government manuals use different expansions of GAP; consult MCA records for the actual classification.",
    "GAT": "Government manuals use different expansions of GAT; consult MCA records for the actual classification.",
}
