# Technical spike results: Arabic Office Skills

**Review date:** 2026-12-04  
**Status:** Evidence recorded; architecture recommendation remains conditional and requires owner approval.  
**Test format:** Synthetic DOCX only. No private or real user documents were used.

## Executive summary

Arabic Office Skills is a strong candidate for BidiCraft's DOCX paragraph/run/style repair layer. In the local spike, the owner ran synthetic cases through the audit_docx() and fix_docx() functions, inspected the resulting documents in Microsoft Word 2021, and reported that the tested visual cases rendered correctly.

The most important integration conclusion is **not** to use the library's broad table-direction switch as BidiCraft's table policy. The safe tested path was:

1. Call fix_docx(src, dst, tables=False) for general paragraph, run, style, and section repair.
2. Resolve each table's intended direction separately.
3. Apply w:bidiVisual only to tables explicitly intended to be RTL.
4. Leave intentionally LTR tables without w:bidiVisual, even when they contain Arabic text.
5. Traverse header/footer table parts separately; the library's built-in table pass does not include them.

This is a **conditional recommendation**, not final dependency approval. The local checkout SHA used during the spike was not recorded, alternative repair candidates have not yet been compared, and full package-level preservation/idempotence testing remains incomplete.

## Environment and evidence quality

| Item | Recorded value |
|---|---|
| Operating system | Windows |
| Target application | Microsoft Word 2021 Desktop |
| Python DOCX package | python-docx 1.2.0 in C:\bidicraft\.venv |
| Tested library path | C:\bidicraft-spike\arabic-office-skills\arabic-docx\scripts\arabic_docx.py |
| Library checkout commit | e39889978ee084d8aaff80aa1265766eb1ce0d51 |
| Word build number | Not recorded |
| LibreOffice verification | Not performed in this spike |
| Fixture privacy | Synthetic documents; generated locally outside the BidiCraft repository |

The tested upstream revision is [e39889978ee084d8aaff80aa1265766eb1ce0d51](https://github.com/asadeisa/arabic-office-skills/commit/e39889978ee084d8aaff80aa1265766eb1ce0d51). Its [LICENSE](https://github.com/asadeisa/arabic-office-skills/blob/e39889978ee084d8aaff80aa1265766eb1ce0d51/LICENSE) is MIT. The upstream README lists Python 3.10+ and python-docx plus pypdfium2 for the DOCX skill; preview rendering uses Microsoft Word or LibreOffice. This does not replace a full dependency-license inventory.

For source-behavior cross-checking, the upstream implementation inspected was [arabic_docx.py](https://github.com/asadeisa/arabic-office-skills/blob/e39889978ee084d8aaff80aa1265766eb1ce0d51/arabic-docx/scripts/arabic_docx.py).

## Tested cases

All paths below refer to temporary synthetic files created under C:\bidicraft-spike. They were not committed to GitHub.

| ID | Case | Structural result | Word 2021 visual result | Notes |
|---|---|---|---|---|
| SPIKE-01 | Mixed Arabic/English body paragraphs | Audit findings reduced to zero after repair | Passed | General paragraph/run direction and mixed-script splitting |
| SPIKE-02 | Arabic/English header and footer paragraphs | 6 finding groups reduced to zero; body/header/footer text comparisons unchanged | Passed | Includes basic header/footer text |
| SPIKE-03 | Two sections with default, first-page, and even-page header/footer content | 6 finding groups reduced to zero; all 14 comparisons (section count, body, and six part types per section) were true | Passed | Text content retained in both sections |
| SPIKE-04 | Two body tables containing Arabic, one intended RTL and one intended LTR | Selective direction markers were correct; final built-in audit retained one known LTR-table warning | Passed | Broad Arabic-presence detection cannot determine table intent |
| SPIKE-05 | Tables inside headers and footers | Built-in table repair did not set their table-direction flags; selective OOXML patch did | Passed | Header table set RTL; footer table deliberately left LTR; cell content unchanged |
| SPIKE-06 | Hyperlink and PAGE field | Hyperlink target, PAGE instruction, and begin/end field markers preserved | Passed | Word displayed the hyperlink tooltip and a page number |
| SPIKE-07 | Single-level bullet and numbered lists | List paragraph styles and numbering.xml definition hash unchanged | Passed | Visual list markers and positions correct |
| SPIKE-08 | True three-level numbering | Seven list-item level/numId pairs and numbering.xml hash unchanged after repair | Passed | The first fixture was invalid; after correction, one shared multilevel numbering definition and w:start indentation produced the intended hierarchy |
| SPIKE-09 | Direct run formatting | Bold, italic, underline, and tested font sizes retained through mixed-run splitting | Passed | Arabic complex-script properties were added |
| SPIKE-10 | Custom styles without inheritance | Style attributes and character-style linkage retained | Passed | Visual check passed |
| SPIKE-11 | Inherited paragraph and character styles | basedOn chains retained; corrected fixture rendered as expected after repair | Passed | An initial test fixture had conflicting italic toggles; it was corrected before judging the library |
| SPIKE-12 | Integrated document | Two sections, two body tables, four header/footer tables, seven list items, hyperlink, and six PAGE fields survived; one known audit warning remained | Passed | Owner reported all tested elements correct in Word 2021 |

### Integrated test details

The final integrated output was:

- C:\bidicraft-spike\integrated_test_fixed.docx
- Two sections.
- Two body tables: first intended RTL, second intended LTR; both contain Arabic.
- One table in each section header and footer.
- Seven list items sharing one numbering instance with levels 0, 1, 2, 1, 0, 1, 2.
- One hyperlink relationship targeting https://example.com/bidicraft.
- Six PAGE fields across regular, first-page, and even-page footers.
- 525 Arabic characters in the inspected text; zero question marks from the encoding issue.
- The owner visually checked the output in Word 2021 and reported all integrated elements correct.

The final audit_docx() result contained one finding: an Arabic-containing table without w:bidiVisual. This was the intentionally LTR second body table. It is a **known false positive relative to the documented table intent**, not a reason to flip that table.

## Source-level findings

The upstream implementation was inspected in addition to the local behavior.

1. fix_docx(..., tables=False) performs the general repair path without applying table direction globally.
2. fix_docx(..., tables=True) iterates doc.element.body.iter(w:tbl). Its built-in table pass therefore targets body tables, not tables in header/footer parts.
3. audit_docx() uses the same body-only table iteration. It does not audit header/footer tables.
4. The table audit reports an Arabic-containing body table without w:bidiVisual as a finding. It has no document-intent input to distinguish an intentionally LTR Arabic table from an incorrectly oriented RTL table.
5. The paragraph walker traverses body paragraphs and paragraphs in the six header/footer variants for sections that are not linked to a previous section. This is why header/footer paragraph text was repaired even though the built-in table pass was body-only.
6. The helper returns human-readable finding strings, not a typed machine-readable finding model. BidiCraft should not build a stable UI contract by parsing those message strings.

These findings match the observed spike behavior and define the adapter boundary.

## Alternative candidate source review

A source-level comparison against [Arabic RTL Fixer AI Skill](https://github.com/ibadwi/arabic-rtl-fixer-ai-skill) was recorded at commit 015b98f5434580ae439db5c30f1864b64085c872. Its MIT license, standard-library implementation, typed JSON findings, separate-output behavior, and upstream media/idempotence tests are useful. However, the inspected repair helper removes listed BiDi controls, does not split mixed-script runs, does not normalize inherited styles or complex-script bold/italic/size slots, and does not set table or section direction. It has not yet been run locally against the same BidiCraft fixture. See [candidate comparison](CANDIDATE_COMPARISON.md).

## What is proven, and what is not

### Supported by this spike

- General Arabic paragraph/run/style repair on the tested synthetic examples.
- Mixed Arabic/Latin run splitting while retaining the tested direct formatting.
- Tested custom style inheritance cases after correcting the test fixture's conflicting italic toggles.
- Paragraph processing in tested header/footer variants.
- Selective RTL/LTR body table behavior when BidiCraft applies explicit table direction after the library call.
- Selective table direction in tested header/footer tables through a separate OOXML pass.
- Preservation of the tested hyperlink, PAGE fields, list-level mapping, numbering definition, and selected text/cell content.
- Visual verification of the integrated synthetic output in Word 2021, reported by the owner.

### Still open

- Run Arabic RTL Fixer AI Skill locally on the same synthetic fixture and compare outputs.
- A full DOCX package manifest/hash comparison covering every part and relationship.
- Integrated image/media byte preservation after repair (the repository baseline generator already creates a synthetic image, but that fixture has not yet been run through this exact integrated adapter path).
- Formal idempotence testing of the complete integrated pipeline.
- Rendering through LibreOffice and recording exact Word build/version.
- Malformed, encrypted, very large, macro-enabled, or partially unsupported files.
- Footnotes, endnotes, comments, text boxes, floating objects, equations, tracked changes, nested tables, and other complex OOXML parts.
- A runtime side-by-side comparison with the source-reviewed alternative.
- Full third-party dependency-license and packaging review.
- A machine-readable, intent-aware diagnostic model.

## Recommendation

**Recommend a thin BidiCraft adapter around Arabic Office Skills for further validation, not unconditional adoption yet.**

Use the library for the tested general paragraph/run/style repair path with tables=False. Build a BidiCraft-owned table-intent layer and preservation validator. Keep ambiguous table direction report-only or require the user to choose. Do not modify or vendor the upstream library in this step.

Before final dependency approval:

1. Record the exact local upstream commit with git rev-parse HEAD.
2. Compare at least one other candidate on the same checked-in fixture.
3. Add full package-preservation and idempotence tests.
4. Verify the image-containing baseline through the exact integrated pipeline.
5. Record Word and LibreOffice versions and compare their output.
6. Inventory licenses for every runtime/build dependency.

No application implementation or third-party source code has been added by this spike report.
