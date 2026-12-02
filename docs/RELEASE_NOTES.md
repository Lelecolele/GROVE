# Public release — 2026-12-02

## Source basis

This release uses the retained manuscript-aligned anonymous packages:

- Code/data archive SHA-256: `beabd4aea5cec7075d76e3ff1ffb48c6cb515ccc02382f1b51a8e545a1b85045`.
- Manuscript-source archive SHA-256: `f8416a8a247329bf99ef97f35b0e01c654c1a83c79ffad25c6ffa19581c9d28c`.

All 48 processed-data files in the original code/data archive are byte-identical in this release. Additional candidate-level inputs and original aggregation scripts support the public replay commands. Manuscript sources retain their anonymous submission form. AAAI 2027 acceptance is stated on the project owner's confirmation; no proceedings metadata is fabricated.

## Public-release changes

- Added an English project overview, result table, reproducibility guide, data dictionary, scorer setup, limitations, and licensing scope.
- Added MIT licensing for original software and a candidate-level comparison entry point with regression/input-validation tests.
- Added a manifest-based verifier that runs legacy analyses in a temporary copy and checks that inputs remain unchanged.
- Replaced machine-specific scorer paths with configurable asset/output roots; removed the forced Hugging Face mirror default. Scoring algorithms were retained, with no new inference claims.
- Removed PDF author/creator/timestamp metadata and rendered the existing workflow figure for the README.
- Excluded internal correspondence, local run logs, credentials, server details, caches, and the private development Git history. The existing public repository's initialization commit is retained.
- Added CPU replay CI for Python 3.10 and 3.12. Workflow configuration is not itself evidence that hosted CI has completed.

## Local verification

Validated on Windows with Python 3.13.5, NumPy 2.1.3, pandas 2.2.3, and Matplotlib 3.10.0:

- 280/280 manuscript numerical/protocol assertions.
- 11/11 traceability assertions and no affirmative forbidden-overclaim matches.
- 451-row scatter reconstruction: Spearman 0.5365; 130 opposing quadrants, split 65/65.
- Five-system leaderboard and 210-pair ESM3 output JSON exactly match the released results after regeneration.
- Six-system keyword comparison recomputed from candidate-level data; six regression/input-validation tests pass.
- Four supplementary figures rebuilt successfully in an isolated copy.
- Main and supplementary manuscript sources compile to 8 and 13 pages in an isolated copy.
- Text privacy/credential scan and PDF metadata scan found no flagged payload items; local Markdown links resolve.

These checks establish release integrity and the stated replay results. They do not establish biological validity, independent scientific review, or fresh end-to-end model regeneration.
