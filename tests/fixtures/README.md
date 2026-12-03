# Test fixtures

Store only synthetic or properly sanitized DOCX files here. Never commit real assignments, reports, contracts, client documents, personal information, or raw AI conversations.

Suggested fixture groups:

- `mixed-paragraphs/` — Arabic prose containing English terms, acronyms, versions, URLs, and numbers.
- `headings-lists/` — mixed-language headings and list items.
- `tables/` — tables with explicitly documented intended column order.
- `styles/` — documents relying on inherited paragraph and run formatting.
- `headers-footers/` — Arabic-English headers and footers, once supported.
- `ambiguous-controls/` — explicit Unicode BiDi controls that must not be removed automatically.
- `assets/` — fixtures containing embedded images and hyperlinks.

For each fixture, document the expected behavior and the renderer/application used for visual verification. Keep the original fixture unchanged and record a hash when it is used in preservation tests.
