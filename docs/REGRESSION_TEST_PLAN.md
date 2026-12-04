# DOCX repair regression test plan

**Status:** Test plan based on the technical spike. Automated test coverage is not yet implemented.  
**Privacy:** Use only synthetic fixtures or properly sanitized documents.

## 1. Existing repository baseline

The repository already includes:

- tools/create_fixtures.py — generates tests/fixtures/arabic_bilingual_baseline.docx.
- tests/fixtures/README.md — describes the fixture groups and privacy rules.
- tests/render_check.py — manually rendered sample DOCX/PPTX check; it is not a pytest assertion suite.

The baseline fixture includes mixed Arabic/English paragraphs, Latin-first paragraphs, versions, dates, percentages, punctuation, a hyperlink, an Arabic table with documented intended reading order, a generated embedded PNG, header/footer text, and explicit BiDi controls that must not be deleted automatically.

The local spike created additional temporary synthetic documents under C:\bidicraft-spike. Those binary documents are not committed. The behaviors and results are summarized in [TECHNICAL_SPIKE_RESULTS.md](TECHNICAL_SPIKE_RESULTS.md).

## 2. Required fixture matrix

| Fixture ID | Content | Required assertions |
|---|---|---|
| FX-001 | Existing mixed Arabic-English baseline | Valid DOCX; text retained; URL/version/number/punctuation tokens preserved |
| FX-002 | Two Arabic-containing body tables with opposite intended directions | RTL table gets w:bidiVisual; LTR table does not; cell text/order preserved |
| FX-003 | Header/footer tables with explicit, different directions | Direction handled in header/footer parts; no body-only blind spot |
| FX-004 | Two sections with default, first-page, and even-page headers/footers | Correct part targeting; linked parts deduplicated; text and field content preserved |
| FX-005 | One shared multilevel numbering definition with three levels | numId, ilvl, abstract numbering, level format, and w:start indentation preserved |
| FX-006 | Custom paragraph and character styles with basedOn inheritance | Parent links and effective formatting preserved for Arabic and Latin |
| FX-007 | Direct Bold/Italic/Underline/font-size mixed runs | Formatting preserved after script segmentation; Arabic complex-script slots populated |
| FX-008 | Hyperlinks and PAGE/NUMPAGES fields | Relationship targets and field instructions/markers preserved |
| FX-009 | Embedded images and unknown package parts | Media bytes, content types, and relationships preserved |
| FX-010 | Explicit Unicode BiDi controls | Controls reported for review; never silently removed |
| FX-011 | Malformed, encrypted, and unsupported DOCX packages | Safe failure; source unchanged; no partial output presented as success |
| FX-012 | Integrated document combining the supported cases | All structural, preservation, and visual assertions pass together |

## 3. Automated test layers

### Unit tests

- Arabic/Latin script classification.
- Neutral-character and punctuation segmentation.
- Mixed-run splitting and whitespace preservation.
- Complex-script font/bold/italic/size mirroring.
- Style-inheritance resolution.
- Table-intent state transitions: confirmed RTL, confirmed LTR, preserve existing, unknown.
- Policy that explicit BiDi controls are report-only unless the user confirms a specific operation.

### DOCX structure tests

- Input ZIP integrity and source hash unchanged.
- Expected paragraph/run/section properties present.
- Table direction flags match the fixture's explicit intent.
- Header/footer table traversal includes all supported variants.
- Linked parts are not processed repeatedly.
- Numbering and style inheritance graphs remain intact.
- Hyperlink relationships and field instructions remain intact.
- Embedded media hashes and all unmodified package parts remain intact.
- Output opens with python-docx and passes package validation.
- Repair is idempotent for supported fixtures, or documented exceptions are explicit.

### Integration tests

- Exercise the exact adapter pipeline, not a hand-applied repair that bypasses it.
- Confirm fix_docx(..., tables=False) is used.
- Apply table direction only from the fixture's explicit intent metadata.
- Confirm the final report lists every applied and skipped action.
- Confirm the intentional LTR Arabic table is not presented as a repair failure.

## 4. Rendering and manual verification

Structural tests cannot prove that Word renders the document correctly.

For each supported fixture:

1. Render before and after through the same named renderer and version.
2. Capture page images and inspect the specific expected cases.
3. Record the renderer name/version.
4. Separately open the exact repaired output in Microsoft Word Desktop when Word verification is claimed.
5. Preserve the rendered outputs only when useful and safe; do not commit unnecessary generated binaries.

The spike so far includes owner-reported visual checks in Microsoft Word 2021. It does not yet include a logged Word build number or LibreOffice comparison. Those remain release gates.

## 5. Suggested pytest organization

The following filenames are proposed; create them only when the corresponding adapter functions exist:

- tests/test_script_segmentation.py
- tests/test_paragraph_and_run_repair.py
- tests/test_style_inheritance.py
- tests/test_table_direction_policy.py
- tests/test_header_footer_parts.py
- tests/test_numbering_preservation.py
- tests/test_hyperlinks_and_fields.py
- tests/test_package_preservation.py
- tests/test_idempotence.py
- tests/test_integrated_repair.py

Keep renderer-dependent tests separate from ordinary pytest tests so CI does not imply that Microsoft Word is installed.

## 6. Alternative candidate comparison

A source-level review has been recorded in [CANDIDATE_COMPARISON.md](CANDIDATE_COMPARISON.md). Complete its local test before selecting a final engine. In particular, verify the candidate's automatic removal of explicit BiDi controls on a synthetic fixture and compare package preservation, idempotence, fields, relationships, styles, table intent, and Word rendering against the pinned Arabic Office Skills revision.

Never use a user document for this experiment. Keep the original synthetic fixture unchanged and write each candidate's output to a separate path.

## 7. Minimum exit criteria before implementation approval

- [ ] Record exact tested Arabic Office Skills commit.
- [ ] Run at least one alternative candidate on the same fixtures.
- [ ] Implement the BidiCraft-owned table-intent adapter.
- [ ] Add automated package-preservation and idempotence tests.
- [ ] Run the existing image-containing baseline through the full repair pipeline.
- [ ] Verify a complete supported fixture in Word and LibreOffice, with versions recorded.
- [ ] Document unsupported parts and ambiguity behavior.
- [ ] Complete dependency/license review and obtain owner approval.
