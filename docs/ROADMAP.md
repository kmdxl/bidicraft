# Roadmap

This roadmap describes the intended sequence, not fixed delivery dates. Each stage should produce evidence before the next stage is expanded.

## Stage 0 — Repository and requirements

- [x] Establish the public repository and initial project documentation.
- [x] Define Windows + DOCX as the initial product direction.
- [ ] Review project brief and MVP boundaries with technical advisors.
- [ ] Approve the first supported defect list.

## Stage 1 — Technical spike

- [ ] Build a synthetic mixed Arabic-English DOCX fixture set.
- [ ] Compare candidate audit/repair libraries.
- [ ] Check package preservation and idempotence.
- [ ] Render and inspect before/after output.
- [ ] Review licenses, dependencies, and packaging implications.
- [ ] Record the architecture recommendation for owner approval.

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
