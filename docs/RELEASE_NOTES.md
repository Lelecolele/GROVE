# Paper and website synchronization — 2026-12-05

- Synchronized the English and Chinese website and READMEs with the current main paper and supplement.
- Updated the abstract, manuscript date, complete affiliation details, funding acknowledgment and source-file hashes.
- Added the description-task calibration, historical Recall@5 and median rank, new-generation arm means, individual ESM3 seeds and text-pool sensitivity.
- Clarified external-study validity rules, tie handling, ProteinCLAP truncation and the distinction between robustness checks and supporting diagnostics.
- Retained the separate inconclusive comparison, reference/control sensitivity and low-complexity analysis.
- Kept all historical processed data, replay scripts and generated chart data unchanged. Full manuscript files remain outside the public repository.

# Code-focused update — 2026-12-05

- Removed manuscript and supplement sources, AAAI formatting files, paper PDFs, and website manuscript excerpts from the current repository tree.
- Retained all processed data, scorer and analysis code, and the project website. Figure-generation code and scatter data now live in `scripts/figures/`.
- Removed paper-download links and updated the public verifier to run without manuscript files. Manuscript-only audit scripts remain available for use with separately supplied historical sources; their old results below are historical records.
- Git history is retained. This update does not purge earlier commits.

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
- Six-system keyword comparison recomputed from candidate-level data; eight regression/input-validation tests pass.
- Four supplementary figures rebuilt successfully in an isolated copy.
- Main and supplementary manuscript sources compile to 8 and 13 pages in an isolated copy.
- Text privacy/credential scan and PDF metadata scan found no flagged payload items; local Markdown links resolve.

These checks establish release integrity and the stated replay results. They do not establish biological validity, independent scientific review, or fresh end-to-end model regeneration.

## Cross-version verification correction

The initial hosted run passed on Python 3.12 but failed exact JSON equality on Python 3.10 after all scientific checks passed. Local Python 3.10 reproduction isolated two floating-point differences in paired MRR (5.56e-17 and 2.78e-17). Result comparison now checks all fields and allows only finite-float absolute roundoff of 1e-14; discrete values, structure, input hashes, and the scientific protocols remain exact. Regression tests reject larger numeric changes and mismatched counts/types.
