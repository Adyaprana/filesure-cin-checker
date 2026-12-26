# 5. Frontend design

## Proposed visual system
A restrained original compliance utility, not a copy of FileSure: off-white page, white cards, navy text and indigo primary button. Suggested tokens: background #F6F8FC, text #17223A, accent #3047A5, valid #12613D, invalid #A11F32, border #DCE2EB. Verify contrast in actual UI. Local system font stack; no remote fonts or imagery required.

## Screen sequence
- Header: modest product identity and concise description.
- Main input card: label, hint, spacious textarea (example line list), live nonblank count, Load example, Clear, Validate identifiers. Limit feedback before request; disable repeat submits while loading. Ctrl/Cmd+Enter runs validation with focus remaining predictable.
- Inline notice: "Checks identifier format and encoded fields. Does not verify registration with MCA."
- Summary cards: Total checked, Valid, Invalid, Companies, LLPs. Unknown candidate types not counted as companies or LLPs; show count when nonzero.
- Results filters: All, Valid, Invalid, Companies, LLPs. Use accessible buttons with pressed state. Summary describes entire submitted batch; result count describes current filter.
- Desktop table: status, identifier, entity, listing, state, incorporation, classification, validation details. Industry and registration number visible in row detail/secondary metadata.
- Mobile cards: same fields stacked without horizontal scroll. Long broken input wraps.
- Explain six CIN segments in a compact row of labels that wraps naturally on smaller screens.
- Empty state: helpful prompt and samples, not misleading zero results before submission.
- Footer: official verification link and no-storage note.

## Behavior
Use fetch with same-origin POST and content-type JSON. Keep original input on failures. Show textual status plus icon/colors. aria-live status area; accessible labels; change focus to error or results heading when appropriate. Handle 413, 422, generic 5xx and network errors distinctly. Render rows via safe node creation, DocumentFragment, and optional chunking if 500 rows are sluggish. No persistence in localStorage. Filters operate on already validated data, not a second request.

## Optional (only after core is passing)
CSV export with visible filter semantics, safe CSV quoting and spreadsheet formula injection prevention. No CSV if time is tight.
