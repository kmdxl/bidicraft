# BidiCraft DOCX integration design

**Status:** Proposed architecture for owner review. Not an implementation commitment.  
**Related evidence:** [Technical spike results](TECHNICAL_SPIKE_RESULTS.md).

## 1. Design decision under consideration

Use Arabic Office Skills at the locally tested commit e39889978ee084d8aaff80aa1265766eb1ce0d51 as a replaceable repair engine behind a BidiCraft-owned adapter, subject to owner approval and the remaining validation gates. The adapter, not the library, owns user intent, table-direction decisions, preservation checks, diagnostics normalization, and output-file safety.

The spike supports this direction for the tested cases, but final dependency selection remains open until the exact tested revision is pinned, an alternative candidate is compared, and package-level tests are complete.

## 2. Responsibilities

### Arabic Office Skills adapter

Use the candidate library for the tested general repair tasks:

- Document settings and RTL defaults.
- Arabic paragraph direction.
- Arabic run direction.
- Mixed Arabic/Latin run segmentation.
- Arabic complex-script style/run properties.
- Section direction.
- Paragraph content in supported body/header/footer parts.

Invoke the general repair path as:

    fix_docx(source, temporary_output, cs_font=approved_cs_font, tables=False)

The adapter must not delegate table intent to the library's global tables=True switch.

### BidiCraft-owned orchestration

BidiCraft owns:

- Input validation and source-file preservation.
- Table-direction intent and user confirmation.
- Traversal of body, header, footer, first-page, and even-page table parts.
- Conversion of engine findings into stable rule IDs and UI messages.
- Repair plan preview and change summary.
- Package-preservation validation.
- Atomic output writing and failure cleanup.
- Verification status and supported-scope reporting.

## 3. Table-direction policy

Arabic text inside a table does **not** prove that the table should be RTL. The integrated spike deliberately included two Arabic-containing body tables with opposite intended directions.

Use an explicit policy per table:

| Intent | Action |
|---|---|
| RTL_CONFIRMED | Set w:bidiVisual |
| LTR_CONFIRMED | Ensure w:bidiVisual is absent |
| PRESERVE_EXISTING | Preserve the input table direction flag and report it |
| UNKNOWN | Do not change direction automatically; request review or leave report-only |

Possible sources of intent, in descending confidence:

1. A user choice in the repair review UI.
2. A saved BidiCraft table-direction annotation or approved document template rule.
3. Existing, unambiguous table metadata explicitly supported by a future rule.
4. Heuristics only as a suggestion; never as silent authorization to flip columns.

The current Arabic Office Skills audit does not accept table intent. It reports Arabic body tables without w:bidiVisual regardless of whether LTR is intentional. BidiCraft must represent that as a policy-aware result such as TABLE_DIRECTION_REVIEW, not blindly treat every such finding as an RTL defect.

## 4. DOCX part traversal

The table policy must cover all supported table containers, not just Document.tables:

- Main document body.
- Each section's default header and footer.
- First-page header and footer.
- Even-page header and footer.

Linked header/footer parts must be deduplicated so the same underlying part is not modified repeatedly. Unsupported or uninspectable parts must be reported rather than silently skipped.

The spike established that the upstream general paragraph walker includes paragraphs in tested header/footer variants, but its built-in table audit/repair loops only over body tables. The adapter therefore needs its own table-part traversal.

## 5. Proposed repair pipeline

1. **Validate input:** extension, ZIP/OOXML integrity, size limits, encryption/unsupported state.
2. **Hash source:** record a cryptographic hash; never modify the original.
3. **Inventory package:** enumerate parts, relationships, media, fields, styles, sections, tables, and supported structures.
4. **Inspect:** run the engine audit and BidiCraft-owned checks.
5. **Normalize findings:** map raw engine messages to stable rule IDs with document locations and confidence.
6. **Resolve intent:** obtain table directions; leave unknown/ambiguous cases unchanged.
7. **Create temporary copy:** process only a working copy.
8. **General repair:** call fix_docx(..., tables=False).
9. **Selective table repair:** apply direction only to tables with explicit resolved intent, across supported parts.
10. **Validate output:** reopen the DOCX package; verify relationships, expected changed properties, text, media, fields, list numbering, and style links.
11. **Compare:** generate a machine-readable change report and preservation summary.
12. **Commit output:** move the validated temporary file to a new destination atomically. Keep the source unchanged.
13. **Report:** distinguish structurally checked, repaired, rendered, visually inspected, and Word-verified states.

Any failed validation must prevent the repaired file from being presented as a successful result.

## 6. Adapter contracts

The UI and application code should not depend on Arabic Office Skills' raw human-readable finding strings. Use BidiCraft-owned structures such as:

- **Finding:** rule ID, severity, part URI, element locator, explanation, evidence, confidence, and repairability.
- **RepairAction:** target part/element, property change, old value, new value, reason, and approval requirement.
- **TableIntent:** direction, source of intent, and confidence.
- **RepairReport:** source hash, output hash, applied actions, skipped actions, warnings, and verification statuses.

These are proposed concepts, not committed Python interfaces.

## 7. Preservation requirements

For every supported fixture, compare before/after:

- Extracted text in the body and supported header/footer parts.
- Hyperlink and other external/internal relationship targets.
- PAGE/NUMPAGES and other supported field instructions.
- Numbering definitions and paragraph-to-numbering bindings.
- Style IDs, basedOn links, and relevant run/paragraph properties.
- Embedded media bytes and their relationships.
- Package part inventory and content types.
- Sections, page setup, and header/footer linkage.
- Any package parts not explicitly allowed to change.

Only expected OOXML properties should change. Any unapproved content or part deletion is a failed repair.

## 8. Failure and ambiguity policy

- Never overwrite the input by default.
- Never remove explicit Unicode BiDi controls automatically when intent is unclear.
- Never change a table's direction solely because it contains Arabic.
- Do not guess complex-script fonts when the user has not selected or approved one.
- Fail closed for malformed, encrypted, unsupported, or unexpectedly altered packages.
- Do not claim visual correctness from XML checks alone.
- Keep renderer-specific differences visible in the report.

## 9. Dependency and licensing gate

The tested Arabic Office Skills commit e39889978ee084d8aaff80aa1265766eb1ce0d51 contains an MIT license. Before integration:

- Pin the exact local-tested upstream commit.
- Record the upstream URL and attribution.
- Inventory Python and rendering dependencies and their licenses.
- Decide whether to depend on a pinned upstream checkout, vendor a reviewed single-file module, or maintain a fork.
- Keep BidiCraft's own project-license decision separate; it has not yet been selected.

## 10. Owner decisions still required

1. Approve Arabic Office Skills as the preferred candidate after the remaining comparisons.
2. Approve the table-direction interaction and default behavior for unknown intent.
3. Approve the initial list of automatically repairable properties.
4. Approve the dependency pin/vendor/fork strategy after the exact tested revision is recorded.
5. Approve the renderer and verification claims for the first release.
6. Review the runtime comparison with Arabic RTL Fixer AI Skill in [CANDIDATE_COMPARISON.md](CANDIDATE_COMPARISON.md).
