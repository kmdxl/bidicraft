# Test fixtures

Store only synthetic or properly sanitized DOCX files here. Never commit real assignments, reports, contracts, client documents, personal information, or raw AI conversations.

The intended coverage and required assertions are documented in the [DOCX regression test plan](../../docs/REGRESSION_TEST_PLAN.md).

## Generate the baseline fixture

From the repository root, with the project virtual environment active:

    python tools/create_fixtures.py

This creates:

- tests/fixtures/arabic_bilingual_baseline.docx

The document contains mixed Arabic-English paragraphs, Latin-first lines, versions, dates, percentages, punctuation, a hyperlink, a table with a documented intended Arabic reading order, a generated embedded image, header/footer text, and explicit BiDi control characters. The control-character example must not be automatically stripped by a repair tool.

The generator uses only python-docx and the Python standard library. It does not use real student documents or personal data. Re-running it recreates the baseline fixture.

## Suggested fixture groups

As the test suite grows, organize additional synthetic files under:

- mixed-paragraphs/ — Arabic prose containing English terms, acronyms, versions, URLs, and numbers.
- headings-lists/ — mixed-language headings and list items.
- tables/ — tables with explicitly documented intended column order.
- styles/ — documents relying on inherited paragraph and run formatting.
- headers-footers/ — Arabic-English headers and footers, once supported.
- ambiguous-controls/ — explicit Unicode BiDi controls that must not be removed automatically.
- assets/ — fixtures containing embedded images and hyperlinks.

For each fixture, document the expected behavior and the renderer/application used for visual verification. Keep the original fixture unchanged and record a hash when it is used in preservation tests.
