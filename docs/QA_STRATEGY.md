# Quality assurance strategy

## Why QA matters

A DOCX can contain valid text and still render incorrectly. Some properties may also be inherited from styles or document defaults. A reliable tool must not equate the presence or absence of one XML attribute with the user's visual result.

See the evidence-based [regression test plan](REGRESSION_TEST_PLAN.md) and the current [technical spike results](TECHNICAL_SPIKE_RESULTS.md).

## Test layers

### 1. Unit tests

- Arabic and Latin script detection.
- Mixed-script segmentation and direction-sensitive cases.
- Unicode BiDi control detection, preservation, and handling policy.
- Classification of repairable versus ambiguous findings.
- Style inheritance and effective run formatting.
- Table-intent policy: confirmed RTL, confirmed LTR, preserve existing, and unknown.

### 2. DOCX package tests

- Input is a valid ZIP/OOXML package before processing.
- Required package parts and relationships remain valid after processing.
- Input file hash remains unchanged.
- Only expected XML attributes or nodes change in supported cases.
- Images, hyperlinks, comments, relationships, numbering, fields, and unrelated package parts are preserved in supported fixtures.
- Header/footer tables and first/even-page variants are traversed explicitly.
- Malformed, encrypted, oversized, or unsupported files fail safely.
- Repair is idempotent for the supported fixture set, or documented exceptions are explicit.

### 3. Regression fixtures

Use synthetic DOCX documents containing:

- Arabic paragraphs with English technical terms.
- Paragraphs beginning with English acronyms.
- Version strings such as Python 3.12 and API v2.3.
- URLs and email addresses in Arabic prose.
- Parentheses, brackets, percentages, dates, and punctuation.
- Mixed Arabic-English headings and lists.
- True multilevel numbering with a shared numbering definition.
- Tables with explicit intended column direction, including Arabic-containing RTL and LTR tables.
- Header/footer tables and multiple sections with first/even-page variants.
- Custom styles with basedOn inheritance.
- Hyperlinks, PAGE/NUMPAGES fields, and embedded media.
- Explicit BiDi controls requiring report-only behavior.

### 4. Table-direction policy

Arabic characters inside a table do not prove that the table should be RTL. A bilingual document can intentionally contain both RTL and LTR tables.

- Apply w:bidiVisual only when RTL intent is explicitly established.
- Preserve or explicitly select LTR for known LTR tables.
- Treat unknown intent as review-required/report-only.
- Do not silence an audit warning by flipping a table whose intended reading order is LTR.
- Audit table direction in body, header, footer, first-page, and even-page parts.

The current Arabic Office Skills audit treats an Arabic body table without w:bidiVisual as a finding without a table-intent parameter. BidiCraft must add a policy-aware layer instead of interpreting that raw warning as an unconditional repair instruction.

### 5. Rendering checks

- Render supported fixtures through a named local renderer such as LibreOffice.
- Inspect page images for the exact cases in the regression suite.
- Record renderer name and version.
- Treat Microsoft Word Desktop verification as a separate status, not inferred from LibreOffice output.
- Do not claim universal visual correctness from XML tests or a single renderer.
- Record Word build/version whenever Word is used.

## Verification vocabulary

Use distinct statuses:

- **Structurally checked:** DOCX package and selected OOXML properties were inspected.
- **Repaired:** named changes were written to a separate output file.
- **Rendered:** output was converted using the named renderer.
- **Visually inspected:** rendered pages were reviewed for the tested cases.
- **Word verified:** the exact output was opened and checked in the stated version/build of Microsoft Word.

## Privacy

Public tests must use synthetic or sanitized documents. Never commit private student assignments, reports, contracts, personal information, or raw AI conversations.
