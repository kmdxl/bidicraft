# Quality assurance strategy

## Why QA matters

A DOCX can contain valid text and still render incorrectly. Some properties may also be inherited from styles or document defaults. A reliable tool must not equate the presence or absence of one XML attribute with the user's visual result.

## Test layers

### 1. Unit tests

- Arabic and Latin script detection.
- Mixed-script segmentation and direction-sensitive cases.
- Unicode BiDi control detection, preservation, and handling policy.
- Classification of repairable versus ambiguous findings.

### 2. DOCX package tests

- Input is a valid ZIP/OOXML package before processing.
- Required package parts and relationships remain valid after processing.
- Input file hash remains unchanged.
- Only expected XML attributes or nodes change in supported cases.
- Images, hyperlinks, comments, relationships, and unrelated package parts are preserved in supported fixtures.
- Malformed, encrypted, oversized, or unsupported files fail safely.

### 3. Regression fixtures

Use synthetic DOCX documents containing:

- Arabic paragraphs with English technical terms.
- Paragraphs beginning with English acronyms.
- Version strings such as `Python 3.12` and `API v2.3`.
- URLs and email addresses in Arabic prose.
- Parentheses, brackets, percentages, dates, and punctuation.
- Mixed Arabic-English headings and lists.
- Tables with known intended column order.
- Header/footer text when supported.
- Explicit BiDi controls requiring report-only behavior.

### 4. Rendering checks

- Render supported fixtures through a named local renderer such as LibreOffice.
- Inspect page images for the exact cases in the regression suite.
- Record renderer name and version.
- Treat Microsoft Word Desktop verification as a separate status, not inferred from LibreOffice output.
- Do not claim universal visual correctness from XML tests or a single renderer.

## Verification vocabulary

Use distinct statuses:

- **Structurally checked:** DOCX package and selected OOXML properties were inspected.
- **Repaired:** named changes were written to a separate output file.
- **Rendered:** output was converted using the named renderer.
- **Visually inspected:** rendered pages were reviewed for the tested cases.
- **Word verified:** the exact output was opened and checked in the stated version of Microsoft Word.

## Privacy

Public tests must use synthetic or sanitized documents. Never commit private student assignments, reports, contracts, personal information, or raw AI conversations.
