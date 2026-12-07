# Open decisions

No item below is silently finalized. The project owner approves consequential decisions after technical review.

| ID | Decision | Current position | Status |
|---|---|---|---|
| DEC-001 | Product name | BidiCraft | Working name; final branding open |
| DEC-002 | Initial platform and format | Windows + DOCX | Product direction accepted; detailed support matrix open |
| DEC-003 | UI framework | Python + PySide6 | Candidate only |
| DEC-004 | DOCX processing strategy | Proposed thin adapter around the broader-tested Arabic Office Skills paragraph/run/style path, with BidiCraft-owned diagnostics, table intent, and package-preservation validation. Arabic RTL Fixer AI Skill is a runtime-tested alternative but has narrower formatting coverage and a BiDi-control policy conflict | Owner approval pending |
| DEC-005 | Repair-engine candidate | Arabic Office Skills remains the broader candidate based on mixed-run, style-inheritance, complex-script, section, and Word 2021 tests. Arabic RTL Fixer AI Skill at 015b98f5434580ae439db5c30f1864b64085c872 passed 6/6 upstream tests and the shared integrated fixture's audit, structural comparison, and Word 2021 visual check. Its explicit-control deletion conflict and narrower feature set remain unresolved | Owner approval pending |
| DEC-006 | Preview renderer | Word 2021 was used for manual spike verification; Word build and LibreOffice comparison remain open | Open |
| DEC-007 | Project license | Not selected | Owner approval required |
| DEC-008 | Distribution | Local Windows application | Packaging method open |
| DEC-009 | Supported DOCX parts | Tested body paragraphs, lists, styles, body tables with explicit intent, and header/footer text; header/footer table direction requires the BidiCraft adapter | Provisional; support matrix open |
| DEC-010 | GitHub visibility | Public repository | Set by project owner |
| DEC-011 | Processing/privacy model | Local-first; no document upload in MVP | Product direction accepted |
| DEC-012 | Table-direction semantics | Arabic presence alone must not imply RTL. Use explicit RTL/LTR intent; unknown intent remains review-only | Owner approval required |
| DEC-013 | Verification and preservation threshold | Alternative candidate passed one integrated Word 2021 visual check and selected package/relationship/text/list/field comparisons; the fixture had no media or explicit BiDi controls. Require dedicated control/media fixtures, integrated idempotence, a second renderer, and recorded application versions before release claims | Open |
| DEC-014 | Third-party version and dependency pinning | Pin Arabic Office Skills at e39889978ee084d8aaff80aa1265766eb1ce0d51 and Arabic RTL Fixer AI Skill at 015b98f5434580ae439db5c30f1864b64085c872 for the recorded evidence; complete attribution and runtime/build dependency license review before adoption | Open |
| DEC-015 | Automated regression suite | Convert the synthetic spike cases into automated structure/preservation tests and separate renderer checks | Open |

## Evidence and remaining technical gates

See [Technical spike results](TECHNICAL_SPIKE_RESULTS.md), [candidate comparison](CANDIDATE_COMPARISON.md), [integration design](INTEGRATION_DESIGN.md), and [regression test plan](REGRESSION_TEST_PLAN.md).

The current evidence supports a conditional adapter proposal, not a final architecture selection. Both candidate revisions are pinned and the alternative has passed one same-fixture runtime and Word 2021 visual comparison. Dedicated explicit-control and media fixtures, integrated idempotence, broader fixture coverage, and LibreOffice verification remain incomplete.

## Required technical spikes before implementation

1. Create and maintain a synthetic DOCX fixture set.
2. Extend the same-fixture comparison with explicit BiDi controls, embedded media, and integrated idempotence.
3. Compare package contents before and after, including non-XML assets and relationships.
4. Render both files and inspect relevant pages.
5. Record limitations, dependencies, license terms, runtime needs, and failure behavior.
6. Decide whether to reuse, wrap, or independently implement the minimum repair layer.

## Approval gates

- Approve processing architecture and reuse policy.
- Approve table-intent behavior and unknown-direction defaults.
- Approve automatic repairs and report-only cases.
- Approve preview and verification claims.
- Approve project license before distributing application builds or accepting code contributions under a declared license.
