English | [简体中文](README.zh-CN.md)

# GROVE

[Project website](https://grove-aaai2027.kajiyuki02.chatgpt.site/) · [项目网页（中文）](https://grove-aaai2027.kajiyuki02.chatgpt.site/?lang=zh)

Code, processed data, and evaluation tools for **GROVE: Rethinking Evaluation of Function-Conditioned Protein Design—Target Specificity or Reference Overlap?**, accepted at **AAAI 2027**.

A protein sequence can score well against a functional description because it responds to the target, resembles a known reference protein, or matches many descriptions equally well. **GROVE separates these explanations.** Given generated sequences, their assigned specifications, a shared scorer, and a declared reference database, it reports two complementary audits: reference control and same-task target ranking. Structural and annotation evidence stays visible as supporting context.

[![GROVE: reference control and same-task target ranking, with separate structural and annotation diagnostics](docs/assets/workflow.svg)](docs/assets/workflow.svg)

[View full-size figure](docs/assets/workflow.svg) · [PDF](paper/figures/figure1_workflow_static.pdf) · [PNG](docs/assets/workflow.png)

This repository contains the manuscript-aligned processed tables, scorer entry points, analysis scripts, and figure builders. The released ranking table contains **3,061 candidate rows** across three evaluation scopes. The main results can be checked on a CPU using the retained scores; new model scoring requires external assets.

## Install

Requirements: **Python 3.10 or later** and `git`. CPU replay is tested locally on Windows and in GitHub Actions on Linux. A GPU, model checkpoints, and API credentials are not required for the commands below.

```bash
git clone https://github.com/Lelecolele/GROVE.git
cd GROVE
python -m venv .venv
source .venv/bin/activate          # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

The pinned dependencies cover CPU replay and figure generation. Historical model-scoring environments are recorded separately in [the provenance file](data/processed/grove_reproducibility_provenance.json).

## Quickstart: reproduce the keyword comparison

```bash
# Recompute the six-system comparison from retained candidate-level scores.
python scripts/replay_results.py

# Verify release integrity and run the complete CPU replay suite.
python verify_package.py
```

The first command prints the result table and writes `results/keyword_results.json`. It joins sequence eligibility, target–control margins, declared-reference identities, and own-target ranks by candidate ID. Missing score records, duplicate IDs, and nonfinite values cause an error.

The verifier checks `MANIFEST.sha256`, runs the historical analyses in a temporary copy, and confirms that the released inputs remain unchanged. Output definitions and expected checks: [docs/REPRODUCIBILITY.md](docs/REPRODUCIBILITY.md).

## Evaluation data

| Scope | Specifications | Candidate rows | Ranking pool |
|---|---:|---:|---:|
| Keyword system comparison | 260 | 1,381 | 260 specifications |
| Keyword output completion | 260 | 780 | 260 specifications |
| Description-guided evaluation | 300 | 900 | 300 specifications |

The matched ESM3 analysis uses **210 specification pairs** from the keyword comparison. The 260 keyword specification rows contain **195 distinct text strings**; the frozen protocol ranks specification rows without deduplicating their text. Candidate counts and repeated outputs must be considered when comparing systems.

Processed records are in `data/processed/`. Candidate IDs identify sequences; specification IDs are task-scoped. Raw benchmark caches, model weights, and full reference databases are obtained separately. Table schemas, search semantics, and provenance gaps: [docs/DATA.md](docs/DATA.md).

## Reproducing the paper

| Result | Entry point | Retained result |
|---|---|---|
| Six-system keyword comparison | `scripts/replay_results.py` | Table below |
| Five-system complete reference control | `src/grove_w2_leaderboard_5sys.py` | `grove_w2_leaderboard_5sys.json` |
| Matched ESM3 conditioning comparison | `src/grove_esm3_conditioned_matched_audit.py` | 210 pairs; complete RC 0.495 → 0.633 |
| Structural/alignment scatter | `paper/figures/build_fig3_data.py` | 451 rows; Spearman 0.5365 |
| Supplementary figures | `paper/figures/gen_fig_supplement.py` | Four figure PDFs |

`python verify_package.py` runs the first four analyses and their checks in an isolated copy. To also rebuild the supplementary figures, install a working `pdflatex` with the required Times/newtx fonts and run:

```bash
python verify_package.py --figures
```

Historical scripts can overwrite their output tables when run directly. The verifier avoids modifying the released inputs. See the [reproduction guide](docs/REPRODUCIBILITY.md) for individual commands and bootstrap conventions.

### Keyword comparison

All six systems use the same 260-specification ranking pool, but their candidate/specification subsets differ.

| System | Candidates | Positive control margin | Reference gate | Complete RC | MRR |
|---|---:|---:|---:|---:|---:|
| Exact retrieval | 131 | 0.939 | 0.000 | 0.000 | 0.425 |
| CFP-Gen | 260 | 0.773 | 0.812 | 0.612 | 0.190 |
| ESM3 (InterPro-conditioned) | 210 | 0.724 | 0.876 | 0.633 | 0.152 |
| ESM3 (unconditioned) | 260 | 0.531 | 0.988 | 0.512 | 0.026 |
| ProGen2 (unconditioned) | 260 | 0.469 | 0.958 | 0.454 | 0.024 |
| ProtGPT2 (unconditioned) | 260 | 0.504 | 0.950 | 0.465 | 0.021 |

Complete RC is the fraction of candidates satisfying **all three conditions**: sequence eligibility, positive control margin, and reference-gate passage. It is not the product of the aggregate column rates.

On the 210 matched ESM3 pairs, InterPro conditioning raises complete RC from 0.495 to 0.633 and MRR from 0.021 to 0.152. Reference-gate passage falls from 0.991 to 0.876: the specificity gain comes with greater resemblance to known reference proteins.

## Running the scorers

Optional entry points in `scripts/h20/` cover ProTrek, ProteinCLAP, ESMFold, MMseqs2, and HMMER/Pfam. The directory name is historical and does not require a specific GPU model.

Set `GROVE_ASSET_ROOT` to the external asset directory and `GROVE_OUTPUT_ROOT` to the output directory, then configure the input/output variables for the selected scorer. The saved ranking input manifests are included under `data/processed/`. Checkpoint hashes, software versions, and script-specific settings are documented in [docs/SCORERS.md](docs/SCORERS.md). These scripts are separate from the CPU replay environment.

## What the verifier checks

1. Every manifest-listed payload matches its SHA-256 digest.
2. The 280 manuscript numerical/protocol assertions and 11 traceability assertions pass.
3. The structural scatter reconstructs 451 rows and the reported statistics.
4. The keyword RC aggregation and matched ESM3 bootstrap reproduce the retained outputs.
5. Eight regression/input-validation tests pass, including the published keyword table and missing-data checks.
6. Recomputed JSON fields match, allowing only finite-float absolute roundoff of `1e-14`; counts, types, keys, and hashes remain exact.
7. The released inputs are unchanged after replay.

Some checks read retained summaries; they do not rerun the underlying models. These are reproducibility checks, not independent biological validation.

## Known limitations

- Reference passage is conditional on the declared database and search. A completed search with no returned hit is encoded as zero identity, not established global novelty.
- Target ranking uses optimistic tie handling over specification rows, including repeated texts.
- Generator rankings depend on the threshold and reference database. The matched ESM3 comparison does not establish a fully parameter/length-matched intervention.
- Selection-aligned reranking metrics, predicted structure, and annotation matches do not establish the requested biological function.
- This release supports retained-data replay. It does not bundle all assets needed for fresh end-to-end scoring.

Further interpretation and provenance boundaries: [docs/LIMITATIONS.md](docs/LIMITATIONS.md).

## Contributor

[Lelecolele](https://github.com/Lelecolele) is the sole contributor and maintainer of this repository. Please use [GitHub Issues](https://github.com/Lelecolele/GROVE/issues) for questions about the code or reproduction.

## License

Original GROVE code: [MIT License](LICENSE). Third-party software, benchmark-derived records, manuscript text, and paper figures retain their separate rights; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## Paper

**GROVE: Rethinking Evaluation of Function-Conditioned Protein Design—Target Specificity or Reference Overlap?** — AAAI 2027, accepted.

The retained anonymous [manuscript source](paper/main.tex) and [supplement source](paper/supplement.tex) are included. The final proceedings citation and camera-ready PDF will be added when available.
