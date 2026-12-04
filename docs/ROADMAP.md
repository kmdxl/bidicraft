# Roadmap

This roadmap describes the intended sequence, not fixed delivery dates. Each stage should produce evidence before the next stage is expanded.

Progress notation: [x] complete based on recorded evidence; [~] partially complete; [ ] not complete.

## Stage 0 — Repository and requirements

- [x] Establish the public repository and initial project documentation.
- [x] Define Windows + DOCX as the initial product direction.
- [ ] Review project brief and MVP boundaries with technical advisors.
- [ ] Approve the first supported defect list.

## Stage 1 — Technical spike

- [x] Establish a synthetic baseline DOCX fixture generator in the repository.
- [~] Expand synthetic cases: isolated and integrated Word 2021 cases have been exercised locally; promote them into reproducible checked-in regression fixtures.
- [~] Compare candidate audit/repair libraries: Arabic Office Skills has been exercised; compare at least one alternative on the same fixtures.
- [~] Check package preservation and idempotence: selected text, hyperlinks, fields, numbering, styles, and table contents were checked; full package/media comparison and integrated idempotence remain open.
- [~] Render and inspect before/after output: owner-reported manual verification in Microsoft Word 2021 is recorded; Word build and LibreOffice comparison remain open.
- [~] Review licenses, dependencies, and packaging implications: upstream Arabic Office Skills MIT license was verified; exact local checkout SHA and full dependency/license inventory remain open.
- [x] Record a conditional adapter recommendation and follow-up plan for owner review.

The evidence and remaining gaps are recorded in:

- [Technical spike results](TECHNICAL_SPIKE_RESULTS.md)
- [Integration design proposal](INTEGRATION_DESIGN.md)
- [Regression test plan](REGRESSION_TEST_PLAN.md)

**Stage 1 is not closed.** Do not begin application implementation until the remaining gates are addressed and the owner approves the architecture.

## Stage 2 — Application foundation

Only after Stage 1 and architecture approval:

- [ ] Create the desktop application shell.
- [ ] Implement safe file selection and output-path handling.
- [ ] Add a diagnostic result model and clear error states.
- [ ] Add unit and package-level tests.

## Stage 3 — First repair workflow

- [ ] Implement the approved inspection rules.
- [ ] Implement only the approved safe repairs.
- [ ] Show a repair summary and preserve the original.
- [ ] Integrate optional local preview.
- [ ] Make verification status explicit.

## Stage 4 — Hardening and distribution

- [ ] Expand regression fixtures based on real, sanitized cases.
- [ ] Test supported Windows and renderer versions.
- [ ] Review privacy, security, and failure behavior.
- [ ] Package a test build and document limitations.
- [ ] Publish a first version only after release criteria are met.

## Deferred

PDF, PowerPoint, spreadsheet formats, batch repair, document creation, cloud services, accounts, and AI rewriting are deferred until the DOCX workflow is proven stable and useful.
