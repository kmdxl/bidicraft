# Security and privacy

BidiCraft is intended to process documents locally. The initial product direction does not include uploading document contents to a remote service.

## Reporting a security issue

Please do not publish confidential documents, personal information, credentials, or exploitable details in a public issue. Until a private security-reporting channel is configured, contact the repository owner through a private channel before disclosing a suspected vulnerability.

## Document-handling principles

- Treat every input document as untrusted data.
- Never execute macros, embedded scripts, or external linked content during inspection or repair.
- Do not follow external relationships or fetch remote resources during normal document processing.
- Keep the source document unchanged by default and write repaired output to a separate path.
- Avoid logging document text or embedded personal data by default.
- Use synthetic or sanitized documents in tests and public reports.
- Fail safely on malformed, encrypted, unsupported, or unexpectedly large packages; do not silently produce a partially modified file.

## Scope note

These are project requirements and design constraints during planning. They do not imply that an application has already been implemented or security-audited.
