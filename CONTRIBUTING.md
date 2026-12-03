# Contributing to BidiCraft

Thanks for your interest. BidiCraft is currently in pre-development, so the most useful contributions are focused on requirements, reproducible examples, research, and technical validation.

## Before opening an issue or pull request

- Read the [project brief](docs/PROJECT_BRIEF.md), [MVP scope](docs/MVP_SCOPE.md), and [open decisions](docs/OPEN_DECISIONS.md).
- Keep proposals aligned with the first-release focus: repairing existing Arabic-English DOCX files on Windows.
- Do not add implementation dependencies or broad features before the relevant technical decision is approved.
- Explain whether a proposed change affects document content, document structure, or only rendering metadata.
- Include evidence and a reproducible example where possible.

## Reporting a formatting issue

**Do not upload private, confidential, academic, or personally identifying documents to a public issue.** Create a small synthetic DOCX using invented text, or describe the issue without attaching the document.

Please include:

- Windows version.
- Microsoft Word / LibreOffice version and which application displayed the issue.
- The expected appearance and the actual appearance.
- Steps to reproduce the problem.
- Whether the file was structurally audited, rendered, or visually inspected.

## Pull requests

A pull request should describe the problem, proposed change, affected DOCX parts, tests performed, and any compatibility or licensing implications. Identify any operation that can change or remove user-authored content. Keep unrelated formatting changes out of the same pull request.

## Current project phase

The owner must approve consequential scope, architecture, reuse, and licensing decisions. A pull request does not imply that an open project decision has been approved.
