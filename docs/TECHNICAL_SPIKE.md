# Technical spike: DOCX repair and preview

**Purpose:** Retire the largest technical risks before selecting the implementation architecture. This is an experiment plan, not an implementation commitment.

## Questions to answer

1. Which existing library or tool repairs the relevant defects accurately?
2. Does it preserve text, styles, tables, images, hyperlinks, relationships, and unrelated package parts?
3. Can we identify exactly what changed and explain it to a non-technical user?
4. Can the repaired file be rendered locally for a useful before/after preview?
5. What happens when the document contains ambiguous BiDi controls, inherited styles, complex tables, or unsupported objects?
6. What are the licensing and packaging consequences of reuse?

## Candidate approaches

- **Arabic Office Skills:** Python-based DOCX audit, repair, and preview functionality. Inspect the current source, tests, license, dependencies, and behavior.
- **Arabic RTL Fixer AI Skill:** Python standard-library DOCX audit and repair scripts. Inspect scope, preservation behavior, tests, and whether the CLI can be safely integrated.
- **Mirsam:** Rust-based diagnostics and repair with a shared document model. Treat as a technical reference; assess build and integration cost rather than assuming it is suitable as a dependency.

Links and initial notes are in [COMPETITOR_REVIEW.md](COMPETITOR_REVIEW.md).

## Test document

Create a fully synthetic DOCX with:

- Arabic paragraph with English terms such as `Python`, `API`, and `PostgreSQL`.
- English acronym at the beginning and end of an Arabic paragraph.
- Version strings, percentages, phone-like digit sequences, URLs, email addresses, parentheses, and brackets.
- Mixed-direction heading and list items.
- A table whose intended first column and reading order are explicitly documented.
- Header and footer content.
- At least one embedded image and one hyperlink.
- One example with explicit BiDi control characters that should not be deleted automatically.

Record the input file hash and retain the original fixture unchanged.

## Procedure

1. Run each candidate's audit on an identical copy of the fixture.
2. Save audit findings in machine-readable form where available.
3. Apply only the candidate's documented repair path to a separate output copy.
4. Compare extracted text and key package parts before/after.
5. Verify that images, hyperlinks, relationships, styles, and unsupported parts remain intact within the tested scope.
6. Render input and output through the same local renderer and version (for example, LibreOffice).
7. Inspect page images for the known cases. Record separately whether Microsoft Word Desktop was tested.
8. Repeat repair on the repaired output to check idempotence.
9. Record runtime, installation steps, dependencies, errors, and limitations.
10. Review actual license files and all relevant dependency notices before reuse.

## Required output

The spike is complete only when it produces:

- A comparison table of candidates and supported cases.
- Before/after rendered samples.
- A package-preservation report.
- A list of cases repaired automatically, reported only, or unsupported.
- A dependency and license note.
- A recommendation: reuse, wrap, combine, or implement a small independent layer.

## Stop conditions

Do not start the desktop application architecture if:

- Candidate repair corrupts the DOCX package or removes unrelated assets.
- Visual output cannot be inspected well enough to support honest claims.
- A safe policy cannot be defined for ambiguous changes.
- Licensing terms are unclear for a proposed reused component.
