# MVP scope (proposal)

## Product goal

Make the repair of existing Arabic-English Word documents understandable and safe for a non-technical Windows user.

## In scope for the first usable release

- Windows desktop workflow.
- Existing `.docx` files only.
- Read-only inspection before repair.
- Findings with severity, document location, explanation, and repairability status.
- Separate repaired output; never overwrite the input by default.
- Conservative repairs for a defined and tested set of paragraph/run direction and Arabic-language metadata defects.
- Basic support for body paragraphs, headings, and lists; table support only to the extent verified by the technical spike.
- Local preview through an explicitly named renderer when available.
- Explicit verification labels: structurally checked, repaired, rendered, visually inspected, and Word verified.

## Out of scope

- PDF, PPTX, XLSX, HTML, and other formats.
- Creating documents from pasted text.
- Cloud processing, accounts, sync, telemetry, or subscriptions.
- AI rewriting, summarization, translation, or content generation.
- Automatic changes to prose, spelling, punctuation, or meaning.
- Guaranteed compatibility with every Office suite, version, font, or printer.
- Batch processing before the single-file workflow is stable.
- Silent removal of Unicode BiDi control characters.

## Candidate automatic repairs

Only after tests establish safe behavior:

- Add or correct native paragraph RTL properties for clearly Arabic-dominant paragraphs.
- Correct run-level RTL metadata for clearly Arabic runs.
- Add Arabic language metadata where missing and unambiguous.
- Set a complex-script font slot only when the user selects or explicitly approves a known font.

## Report-only or confirmation-required cases

- Explicit BiDi control characters whose intent is unclear.
- Table visual ordering when changing it could reverse columns.
- Alignment, indentation, or centered layout that may be intentional.
- Fonts not installed on the target machine or fonts with unknown glyph coverage.
- Floating text boxes, charts, equations, embedded objects, tracked changes, unusual fields, and complex templates until tested.

## Draft acceptance criteria

1. Inspection and repair do not modify the input file.
2. The output is a valid DOCX package and opens in each renderer included in the test matrix without a repair warning.
3. Automated tests verify expected OOXML changes and preservation of unrelated package parts for supported fixtures.
4. Every applied repair is listed with its location and explanation.
5. Re-running repair on a supported repaired fixture is idempotent, or any exception is documented.
6. Structural and visual verification statuses are never conflated.
7. Public fixtures use synthetic or properly sanitized content.

These criteria and repair rules require technical review before implementation.
