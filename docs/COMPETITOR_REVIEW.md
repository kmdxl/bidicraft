# Competitor and reference-project review

**Review date:** 2026-12-03  
**Purpose:** Identify relevant prior art and avoid rebuilding existing functionality. This is a focused review, not an exhaustive market survey. Facts below are based primarily on the linked project READMEs and visible repository documentation; implementation behavior must be tested locally before relying on it.

## 1. Arabic RTL Fixer AI Skill

Repository: https://github.com/ibadwi/arabic-rtl-fixer-ai-skill

Its README describes audit and repair commands for DOCX and PPTX. The DOCX tool audits and repairs Arabic paragraphs and runs across Word XML parts, including headers, footers, footnotes, and endnotes. It handles native paragraph/run direction, language metadata, and complex-script font slots. The project explicitly says structural repair does not prove visual correctness and requires rendering and inspection.

**Implication:** A basic DOCX RTL repair engine would overlap directly. BidiCraft must add value through a clearer desktop workflow, understandable findings, safe repair choices, and visible verification rather than merely wrapping the CLI.

## 2. Arabic Office Skills

Repository: https://github.com/asadeisa/arabic-office-skills

The README describes Python libraries and skills for PDF, DOCX, and PPTX. Its DOCX library exposes audit and repair functions, mixed-script handling, style and table work, plus a preview path rendered through Microsoft Word or LibreOffice. The README identifies the project as MIT-licensed; inspect the actual license file and dependency notices before any reuse.

**Implication:** This is a strong candidate for a technical spike. Its existing audit, repair, and preview capabilities mean we must establish whether its behavior and preservation guarantees are sufficient for our needs before deciding to reuse, wrap, or build independently.

## 3. Mirsam

Repository: https://github.com/aenawi/mirsam

The README describes a Rust CLI for diagnosing RTL, BiDi, and typography defects. At the reviewed repository state, it says `audit` reads DOCX, PPTX, XLSX, and HTML; `repair` writes DOCX, PPTX, and XLSX; and font shaping/coverage checks are available behind an option. It emphasizes evidence-based diagnostics, conservative repair, and preservation of unrelated package bytes. The README also says PDF support and packaged distribution are roadmap items and that no release has been tagged yet.

**Implication:** Mirsam is a substantial technical reference and a direct competitor for diagnostics and conservative repair. BidiCraft should not attempt to outbuild it as a general-purpose document engine in its first release.

## 4. Arabic Word Production

Repository: https://github.com/Bannovich/arabic-word-production

The README describes a JSON-driven DOCX builder, structural OOXML auditor, reusable guardrails, regression tests, and a Word template. It targets Arabic-first and bilingual Word-document workflows and provides a CLI/agent-skill route. Its README describes an alpha release and distinguishes structural audit from visual verification in Word.

**Implication:** There is prior art for structural validation and repeatable DOCX workflows. BidiCraft's first-use experience for non-technical users must be demonstrably more accessible and must avoid claiming verification that did not happen.

## 5. Online DOCX RTL Fixer

Website: https://www.anas-code.com/en/tools/docx-rtl-fixer/

The public page positions the tool as an upload-and-download fixer for AI-generated Arabic Word documents. Its page describes a file-size limit and notes that additional alignment adjustment may sometimes be required in Word.

**Implication:** The problem is already served by a simple web workflow. BidiCraft's local-first, reviewable desktop workflow must offer a clear advantage beyond being another interface.

## Preliminary gap hypothesis

A possible opportunity is a Windows-first, local workflow for non-technical users that combines:

- A plain-language pre-repair diagnosis.
- Conservative, reviewable repairs that preserve the original document.
- A practical before/after preview.
- Explicit reporting of what was structurally checked, rendered, visually inspected, or verified in Word.
- Clear handling of ambiguous or unsupported cases rather than silent changes.

This is a **hypothesis, not a proven market gap**. Several relevant projects already offer substantial audit and repair functionality. The hypothesis should be validated through a small usability and output-preservation comparison before substantial implementation.

## Reuse and licensing caution

Do not copy source code or bundle dependencies until the current `LICENSE`, notices, attribution requirements, dependency licenses, and compatibility are checked. A README statement about a license is not a substitute for reviewing the actual license files and third-party notices. Record the exact version or commit tested.
