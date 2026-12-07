# DOCX repair candidate comparison

**Review date:** 2026-12-07  
**Status:** Source review plus a local runtime comparison on the same synthetic integrated DOCX fixture. Both candidates have Word 2021 visual evidence on their tested outputs; broader edge-case gates remain open.

## Revisions reviewed

| Candidate | Repository | Pinned revision | DOCX script blob | License observed |
|---|---|---|---|---|
| Arabic Office Skills | https://github.com/asadeisa/arabic-office-skills | `e39889978ee084d8aaff80aa1265766eb1ce0d51` | `9c9db241e01973da006d0fab846b30f1ca78130f` | MIT |
| Arabic RTL Fixer AI Skill | https://github.com/ibadwi/arabic-rtl-fixer-ai-skill | `015b98f5434580ae439db5c30f1864b64085c872` | `503c780de1c0a99378dc3d83ea14b7fbe15a6b3f` | MIT |

## Capability comparison

| Capability | Arabic Office Skills | Arabic RTL Fixer AI Skill |
|---|---|---|
| Audit model | Human-readable finding strings | Typed issue objects and JSON output |
| Local upstream tests run by BidiCraft owner | Not recorded as part of this comparison | 6 passed (3 DOCX, 3 PPTX) |
| Paragraph/run RTL repair | Tested in isolated and integrated cases | Runtime-tested on the shared integrated fixture |
| Arabic language metadata and complex-script font | Tested | Runtime-tested on the shared integrated fixture |
| Mixed-script run splitting | Tested | Not implemented in inspected DOCX helper |
| Complex-script bold/italic/size slots | Tested | Not present in inspected repair implementation |
| Style inheritance normalization | Tested | Not present in inspected repair implementation |
| Section RTL | Tested | Not implemented in inspected repair implementation |
| Body table direction | Optional broad switch; BidiCraft must disable it and use explicit table intent | Not implemented by inspected helper; runtime comparison left table flags unchanged |
| Header/footer table direction | Needs BidiCraft-owned traversal | Not implemented by inspected helper |
| Header/footer paragraph parts | Runtime-tested in the Arabic Office Skills spike | Runtime-tested across header/footer XML parts in the shared fixture |
| BiDi controls | BidiCraft must retain ambiguous controls for review | Audit reports them; repair removes listed controls from Arabic runs |
| Typed diagnostics | Requires BidiCraft normalization layer | Useful typed JSON model |
| Package/output safety | Selected preservation checks; broader package gate remains | Distinct output path; shared-fixture package-entry and relationship checks passed |
| Media preservation | Integrated image-containing adapter test remains open | Upstream test covers a synthetic media part; shared integrated fixture had no media, so local integrated media preservation remains unverified |
| Idempotence | Complete integrated pipeline remains untested | Upstream unit test checks idempotence; BidiCraft's integrated fixture has not been run twice |
| Preview/renderer | Word 2021 verified for tested spike cases; LibreOffice open | Word 2021 verified for the shared repaired output; LibreOffice open |

## Shared-fixture runtime evidence for Arabic RTL Fixer AI Skill

The candidate was checked out at the pinned revision above. The original upstream unit suite passed **6/6 tests**.

The same synthetic input was used for audit and repair:
- Input: `C:\bidicraft-spike\integrated_test_preflight.docx`
- Output: `C:\bidicraft-spike\integrated_test_alternative_fixed.docx`

| Measurement | Before repair | After repair |
|---|---:|---:|
| Candidate audit errors | 38 | 0 |
| Candidate audit warnings | 114 | 0 |
| Candidate audit notices | 0 | 0 |
| XML parts inspected by candidate audit | — | 20 |
| Arabic paragraphs reported | — | 38 |
| Mixed paragraphs reported | — | 25 |
| Package ZIP integrity | OK | OK |
| Package entry names | Same | Same |
| Changed package parts | — | 13 XML parts (document, six headers, six footers) |
| Relationship changes | — | 0 |
| Text differences after excluding the candidate control set | — | 0 |
| Numbering definitions | 10 num / 10 abstractNum | 10 num / 10 abstractNum |
| PAGE instructions | 6 | 6 |
| Hyperlinks | 1 | 1 |
| Sections / paragraphs | 2 / 51 | 2 / 51 |

Additionally, the comparison found the same 21 numPr, 19 numId, and 9 ilvl elements before and after. Bold, italic, underline, and size counts were unchanged; rPr and rFonts each increased by 38. The owner reported that the repaired output passed visual inspection in Microsoft Word 2021, including mixed Arabic/English text, the intended RTL and LTR tables, multilevel lists, headers/footers, page numbers, hyperlink, sections, and formatting.

### What this run does not prove

- The fixture contained no listed BiDi control characters before repair (zero before and after). Therefore it did not test the candidate's control-deletion behavior.
- The fixture contained no media entries. Matching media lists and hashes are not evidence of media preservation when both lists are empty.
- Table `w:bidiVisual` values were not changed. The successful Word rendering is evidence for this fixture only; the candidate does not provide table-intent handling.
- Integrated idempotence was not tested.
- Word build number was not recorded; LibreOffice verification remains open.

## Important Bidi-control policy distinction

BidiCraft's current policy is to detect ambiguous explicit Unicode BiDi controls and avoid deleting them automatically.

The inspected `repair_xml()` implementation removes every character in its `BIDI_CONTROLS` set from runs inside Arabic paragraphs. Its audit reports controls before repair, but its repair path removes them. This is not a drop-in behavior for BidiCraft.

The shared fixture had no such controls, so the local runtime run neither weakens nor resolves this policy conflict. A dedicated synthetic control fixture is required before any integration decision.

## Preliminary assessment

Arabic Office Skills remains the broader functional fit for the tested BidiCraft cases: mixed-run splitting, style inheritance, complex-script formatting, and section handling. Its table behavior must remain behind an explicit BidiCraft table-intent layer.

Arabic RTL Fixer AI Skill is no longer merely source-reviewed: it passed its original tests, corrected the shared integrated fixture's audited RTL metadata, preserved the measured package/text/relationships/list/field structures, and passed the owner's Word 2021 visual inspection. It is narrower in formatting coverage and its automatic BiDi-control deletion conflicts with BidiCraft's policy.

**Current recommendation:** continue the Arabic Office Skills adapter proposal as the broader candidate; retain the alternative as a tested comparison and possible reference for typed diagnostics, strict JSON audit output, distinct-output safety, and package-copying patterns. Do not select either dependency unconditionally until the remaining preservation and edge-case gates pass and the owner approves the architecture.

## Required next experiments

1. Add a dedicated synthetic DOCX fixture with explicit BiDi controls; assert that BidiCraft reports and preserves them unless an explicit safe action is approved.
2. Add embedded synthetic media to the shared integrated fixture and compare names and SHA-256 hashes after both repairs.
3. Run each complete adapter pipeline twice and assert idempotence.
4. Exercise both candidates across the broader regression fixture matrix, including unsupported/ambiguous cases.
5. Record exact Microsoft Word build information and test a second renderer (LibreOffice).
6. Complete the runtime/build dependency and license inventory.
7. Keep table intent explicit: confirmed RTL, confirmed LTR, preserve existing, or unknown/review-required.
