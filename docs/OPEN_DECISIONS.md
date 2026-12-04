# Open decisions

No item below is silently finalized. The project owner approves consequential decisions after technical review.

| ID | Decision | Current position | Status |
|---|---|---|---|
| DEC-001 | Product name | BidiCraft | Working name; final branding open |
| DEC-002 | Initial platform and format | Windows + DOCX | Product direction accepted; detailed support matrix open |
| DEC-003 | UI framework | Python + PySide6 | Candidate only |
| DEC-004 | DOCX processing strategy | Proposed adapter: Arabic Office Skills for tested paragraph/run/style repair, plus a BidiCraft-owned table-intent and package-preservation layer | Owner approval pending |
| DEC-005 | Reuse of Arabic Office Skills | Preferred candidate based on synthetic Word 2021 spike; tested local commit e39889978ee084d8aaff80aa1265766eb1ce0d51; use tables=False and a separate intent-aware table layer. Alternative Arabic RTL Fixer AI Skill is source-reviewed but not yet runtime-compared | Owner approval pending |
| DEC-006 | Preview renderer | Word 2021 was used for manual spike verification; Word build and LibreOffice comparison remain open | Open |
| DEC-007 | Project license | Not selected | Owner approval required |
| DEC-008 | Distribution | Local Windows application | Packaging method open |
| DEC-009 | Supported DOCX parts | Tested body paragraphs, lists, styles, body tables with explicit intent, and header/footer text; header/footer table direction requires the BidiCraft adapter | Provisional; support matrix open |
| DEC-010 | GitHub visibility | Public repository | Set by project owner |
| DEC-011 | Processing/privacy model | Local-first; no document upload in MVP | Product direction accepted |
| DEC-012 | Table-direction semantics | Arabic presence alone must not imply RTL. Use explicit RTL/LTR intent; unknown intent remains review-only | Owner approval required |
| DEC-013 | Verification and preservation threshold | Require full package/media checks, integrated idempotence, a second renderer, and recorded application versions before release claims | Open |
| DEC-014 | Third-party version and dependency pinning | Retain exact local Arabic Office Skills commit e39889978ee084d8aaff80aa1265766eb1ce0d51; compare Arabic RTL Fixer AI Skill at 015b98f5434580ae439db5c30f1864b64085c872; complete upstream attribution and runtime/build dependency license review before adoption | Open |
| DEC-015 | Automated regression suite | Convert the synthetic spike cases into automated structure/preservation tests and separate renderer checks | Open |

## Evidence and remaining technical gates

See [Technical spike results](TECHNICAL_SPIKE_RESULTS.md), [candidate comparison](CANDIDATE_COMPARISON.md), [integration design](INTEGRATION_DESIGN.md), and [regression test plan](REGRESSION_TEST_PLAN.md).

The current evidence supports a conditional adapter proposal, not a final architecture selection. The local tested checkout SHA is missing, the alternative candidate has only been source-reviewed and has not yet been tested on the same fixture, and full package/media preservation, integrated idempotence, and LibreOffice verification remain incomplete.

## Required technical spikes before implementation

1. Create and maintain a synthetic DOCX fixture set.
2. Test at least two candidate repair approaches on identical copies of the same fixtures.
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
