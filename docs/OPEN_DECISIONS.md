# Open decisions

No item below is silently finalized. The project owner approves consequential decisions after technical review.

| ID | Decision | Current position | Status |
|---|---|---|---|
| DEC-001 | Product name | BidiCraft | Working name; final branding open |
| DEC-002 | Initial platform and format | Windows + DOCX | Product direction accepted; detailed support matrix open |
| DEC-003 | UI framework | Python + PySide6 | Candidate only |
| DEC-004 | DOCX processing strategy | OOXML-aware conservative patching | Requires technical spike |
| DEC-005 | Reuse of Arabic Office Skills | Evaluate as a candidate base/reference | License, behavior, and preservation review required |
| DEC-006 | Preview renderer | LibreOffice if installed; distinguish Word verification | Open |
| DEC-007 | Project license | Not selected | Owner approval required |
| DEC-008 | Distribution | Local Windows application | Packaging method open |
| DEC-009 | Supported DOCX parts | Body, runs, headings, lists, and tables as test evidence allows | Proposed |
| DEC-010 | GitHub visibility | Public repository | Set by project owner |
| DEC-011 | Processing/privacy model | Local-first; no document upload in MVP | Product direction accepted |

## Required technical spikes before implementation

1. Create a synthetic DOCX containing mixed Arabic-English paragraphs, tables, headers, footers, and images.
2. Test at least two candidate repair approaches on copies of the same input.
3. Compare package contents before and after, including non-XML assets and relationships.
4. Render both files and inspect relevant pages.
5. Record limitations, dependencies, license terms, runtime needs, and failure behavior.
6. Decide whether to reuse, wrap, or independently implement the minimum repair layer.

## Approval gates

- Approve processing architecture and reuse policy.
- Approve automatic repairs and report-only cases.
- Approve preview and verification claims.
- Approve project license before distributing application builds or accepting code contributions under a declared license.
