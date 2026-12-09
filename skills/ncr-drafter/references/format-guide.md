# NCR Word Format Guide

Reference for the structure the `create_ncr.py` script produces. Use this when reviewing the output or considering modifications.

## Page layout

- A4, margins 2cm sides / 1.8cm top-bottom
- Default body font Calibri 10pt
- Section headings 11pt bold, brand blue, with a single horizontal rule beneath
- Captions 9pt italic in light grey
- Footer generation note 8pt italic light grey

## Section order (fixed)

1. **Title block** — "NON-CONFORMANCE REPORT" + project + NCR ID
2. **Identification** — 2x4 grid: Date, Raised by, Trade, Category, Reference, Location, Quantity, Photos count
3. **Description of non-conformance** — body paragraph, then embedded photos with captions
4. **Containment action** — body paragraph
5. **Root cause analysis (5 Whys)** — indented chain, Why 1 through Why 5
6. **Resolution** — selected option, plus justification if Accept as-is
7. **Corrective action** — body paragraph
8. **Preventive action** — body paragraph
9. **Sign-off and closeout** — 3-column table: Role, Name, Date (4 rows: Raised by pre-filled, QM, Engineer, Closeout)
10. **Footer generation note**

## Photo handling

- Supported natively: `.jpg`, `.jpeg`, `.png`
- HEIC/HEIF: converted to JPG on the fly if `pillow-heif` is installed, otherwise skipped with a warning
- Embedded at 5.5 inches wide (fits inside the page margins), aspect ratio preserved
- Captions sit immediately below each photo, numbered "Figure N."
- If `photo_captions` array is shorter than photo list, falls back to "Photo N" placeholder caption

## Common modifications

If the user wants a different look:

- **Brand colors** — change `BRAND_ACCENT` and `BRAND_DARK` in the script
- **Logo header** — add `doc.add_picture()` at the very top before the title paragraph
- **Different sign-off roles** — modify the `rows` list inside the sign-off section
- **More than 5 Whys** — the script renders whatever's in the `five_whys` array, no hard cap
- **Photo size** — change `width=Inches(5.5)` in the photo embedding loop

## Validation

After generating, the user should sense-check:

- All eight sections are populated
- Photo captions match the photos
- The cited reference (Q5) is specific (spec section, drawing, or code)
- 5 Whys chain ends at a systemic cause, not a symptom
- Resolution matches the description severity
- Sign-off block is blank for QM, Engineer, Closeout (these are external sign-offs)

## Edge cases the script handles silently

- Missing photo file → logged to stderr, document continues
- Unsupported photo format → logged to stderr, document continues
- Missing field in JSON → renders as "—" in the cell
- Empty `five_whys` array → renders "—" instead of the chain
- Accept as-is resolution with no justification → renders "—" (skill should have caught this at Q8)
