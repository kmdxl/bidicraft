# Project brief

## Product

**BidiCraft** (working name) is a Windows-first desktop application intended to diagnose and repair existing Arabic-English Microsoft Word documents (`.docx`).

## User problem

AI-generated and manually edited bilingual documents can contain RTL, bidirectional-text (BiDi), and Arabic typography defects. Users often cannot identify whether a visible problem comes from paragraph direction, run direction, style inheritance, table direction, language metadata, fonts, or the document viewer.

Right alignment alone is not a complete fix. DOCX is an OOXML package with multiple interacting properties and document parts.

## Intended users

- Students preparing assignments and reports.
- Researchers preparing Arabic-English documents.
- Developers and technical writers using English technical terms inside Arabic prose.
- Other users who regularly exchange bilingual Word documents.

## Primary workflow

Open an existing DOCX → inspect → review findings → apply safe repairs to a separate copy → preview → save or discard the result.

## Product principles

1. Local-first processing and privacy by default.
2. Diagnosis before modification.
3. Preserve text and document content; do not rewrite prose.
4. Conservative, explicit repairs; ambiguous cases require review or remain report-only.
5. Preserve the source file and create a separate repaired copy.
6. Distinguish structural correctness from rendered visual correctness.
7. Report unsupported cases instead of silently approximating them.

## Success definition

A successful MVP detects a documented set of common bilingual DOCX defects, applies a limited and tested set of safe repairs, preserves unrelated document content within the supported scope, and provides honest evidence about what was and was not visually verified.

## Governance

The project owner approves product scope and consequential technical decisions. Technical advisors may propose alternatives and review evidence; they do not silently finalize open decisions.
