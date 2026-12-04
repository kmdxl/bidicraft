# DOCX repair candidate comparison

**Review date:** 2026-12-04  
**Status:** Source-level comparison. Only Arabic Office Skills has been run locally in the recorded Word 2021 spike; Arabic RTL Fixer AI Skill is not yet runtime-tested against the same fixture.

## Revisions reviewed

| Candidate | Repository | Revision / file identity | License observed |
|---|---|---|---|
| Arabic Office Skills | https://github.com/asadeisa/arabic-office-skills | Local tested commit e39889978ee084d8aaff80aa1265766eb1ce0d51; DOCX script blob 9c9db241e01973da006d0fab846b30f1ca78130f | MIT at the tested commit |
| Arabic RTL Fixer AI Skill | https://github.com/ibadwi/arabic-rtl-fixer-ai-skill | Commit 015b98f5434580ae439db5c30f1864b64085c872; DOCX script blob 503c780de1c0a99378dc3d83ea14b7fbe15a6b3f | MIT |

## Capability comparison from documentation and source inspection

| Capability | Arabic Office Skills | Arabic RTL Fixer AI Skill |
|---|---|---|
| DOCX audit | Yes; human-readable finding strings | Yes; typed issue objects and JSON output |
| DOCX repair | Yes; fix_docx() | Yes; repair CLI/function |
| Paragraph RTL | Yes | Yes |
| Run RTL | Yes | Yes |
| Arabic language metadata | Supported in the broader builder/style logic; confirm exact adapter behavior per fixture | Yes |
| Complex-script font | Yes | Yes |
| Complex-script bold/italic/size slots | Yes; observed in the spike | Not present in inspected repair implementation |
| Style inheritance normalization | Yes; observed custom/inherited style tests | Not present in inspected repair implementation |
| Mixed-script run splitting | Yes; observed in the spike | Not present in inspected repair implementation |
| Section RTL | Yes; observed in the spike | Not present in inspected repair implementation |
| Body table direction | Optional global flag; must be disabled and replaced with BidiCraft table-intent logic | Not implemented by the inspected DOCX helper |
| Header/footer table direction | Needs BidiCraft-owned traversal | Not implemented by the inspected DOCX helper |
| Header/footer paragraph XML parts | Tested by BidiCraft with the local library | Helper iterates all word/*.xml parts; runtime behavior not yet verified by BidiCraft |
| Footnotes/endnotes | Must be verified in the local tested scope before support claims | Script iterates word/*.xml parts; runtime behavior not yet verified by BidiCraft |
| BiDi controls | Must remain review-only when intent is ambiguous under BidiCraft policy | Audit reports controls, but repair removes listed controls from Arabic runs |
| Binary package part preservation | Selected content/relationship checks performed; full hash comparison open | Test asserts a synthetic media part is unchanged; verify on real integrated fixture |
| Idempotence | Not yet tested for complete BidiCraft adapter | Upstream unit test checks second repair changes no XML parts |
| Preview renderer | Builder preview through Word/LibreOffice is documented upstream; BidiCraft's output still requires its own target-app check | Documentation requires rendered QA; no integrated BidiCraft preview path validated |
| Tests | Upstream test suite exists; BidiCraft has not run it in this spike | Standard-library unittest suite and CI documented; BidiCraft has not run it in this spike |

## Important policy distinction: explicit BiDi controls

BidiCraft's current product policy is to detect ambiguous explicit Unicode BiDi controls and avoid deleting them automatically.

Arabic RTL Fixer AI Skill's inspected repair_xml() removes every character in its BIDI_CONTROLS set from runs inside Arabic paragraphs. Its audit does report controls before repair, but its repair path removes them.

That is not a drop-in behavior for BidiCraft. If this candidate is tested, use only a synthetic file and record the exact control-character changes. Do not run it on user documents or treat its repair as acceptable under BidiCraft's current policy without an explicit decision.

## Preliminary assessment

Arabic Office Skills is the stronger functional fit for the specific BidiCraft cases already exercised: mixed-run splitting, style inheritance, complex-script formatting, and section RTL. Its known table handling/audit limitations can be bounded by a BidiCraft-owned intent-aware table layer.

Arabic RTL Fixer AI Skill offers a notably clean JSON diagnostic model, standard-library dependency footprint, explicit new-output policy, tests for media preservation, and idempotence. However, the inspected DOCX repair helper is narrower in formatting coverage and conflicts with the current BiDi-control preservation policy.

This assessment is **not a final runtime comparison**. The alternative still must be run on the same synthetic input and its output inspected. Its standard-library implementation may still be useful as a reference for typed findings, safe output handling, package copying, and idempotence tests, even if it is not selected as the primary repair engine.

## Required next experiment

1. Clone Arabic RTL Fixer AI Skill at commit 015b98f5434580ae439db5c30f1864b64085c872.
2. Run its standard-library tests.
3. Run its audit on a copy of BidiCraft's synthetic integrated fixture.
4. Repair to a distinct output file only; never overwrite the source.
5. Compare the original, repaired output, media bytes, hyperlinks, PAGE fields, styles, numbering, table flags, section properties, and explicit BiDi control inventory.
6. Open the output in Word 2021 and record visual behavior.
7. Record all differences; do not remove explicit controls from BidiCraft's test corpus.

Keep this candidate comparison marked source-reviewed until these steps are completed.
