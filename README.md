# GROVE

**GROVE: Rethinking Evaluation of Function-Conditioned Protein Design—Target Specificity or Reference Overlap?**

**Accepted at AAAI 2027.** Official code and retained-data release.

[Reproduction guide](docs/REPRODUCIBILITY.md) · [Data and provenance](docs/DATA.md) · [Scorer setup](docs/SCORERS.md) · [Limitations](docs/LIMITATIONS.md) · [MIT license](LICENSE)

GROVE (**G**enerator **R**eference-**O**verlap **V**ector **E**valuation) separates two questions in function-conditioned protein design:

1. **Reference control:** does a usable sequence favor its assigned specification over a fixed control while passing a declared-reference identity gate?
2. **Same-task target ranking:** does the assigned specification outrank the other specifications in the task?

Structure and annotation scores provide additional context. GROVE reports these diagnostics separately rather than collapsing them into a biological-validity score.

![GROVE evaluation workflow](docs/assets/workflow.png)

## Quick start

CPU replay requires Python 3.10 or later. No model downloads, GPU, or API credentials are needed.

```bash
git clone https://github.com/Lelecolele/GROVE.git
cd GROVE
python -m venv .venv
# Linux / macOS
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python verify_package.py
```

The verifier checks release hashes and runs all analyses in a temporary copy, leaving the released inputs unchanged. It checks 280 manuscript numerical/protocol assertions, 11 traceability assertions, the 451-row structure scatter, the keyword RC aggregation, the 210-pair ESM3 bootstrap, and regression tests. These are reproducibility checks, not independent scientific validation.

To print the keyword comparison and save it to `results/keyword_results.json`:

```bash
python scripts/replay_results.py
```

## Selected results

The following values are recomputed from the released candidate-level tables. Every candidate in this comparison is ranked against the same 260-specification keyword pool; candidate counts differ by system. This is not a matched-specification comparison across all six systems.

| System | Candidates | Positive control margin | Reference gate | Complete RC | MRR |
|---|---:|---:|---:|---:|---:|
| Exact retrieval | 131 | 0.939 | 0.000 | 0.000 | 0.425 |
| CFP-Gen | 260 | 0.773 | 0.812 | 0.612 | 0.190 |
| ESM3 (InterPro-conditioned) | 210 | 0.724 | 0.876 | 0.633 | 0.152 |
| ESM3 (unconditioned) | 260 | 0.531 | 0.988 | 0.512 | 0.026 |
| ProGen2 (unconditioned) | 260 | 0.469 | 0.958 | 0.454 | 0.024 |
| ProtGPT2 (unconditioned) | 260 | 0.504 | 0.950 | 0.465 | 0.021 |

Complete RC is the **candidate-level conjunction** of sequence eligibility, positive control margin, and reference-gate passage. It is not the product of the aggregate column rates. Passing the reference gate is relative to the declared search and database; it does not establish global novelty.

On **210 matched ESM3 specification pairs**, complete RC increases from 0.495 to 0.633 and MRR from 0.021 to 0.152 with InterPro conditioning. Reference-gate passage decreases from 0.991 to 0.876: conditioning improves specificity while increasing resemblance to known proteins. The negative component is retained alongside the net gain.

## What this release reproduces

| Component | Included | Verification scope |
|---|---|---|
| Processed candidate, score, rank, and summary tables | Yes | Hashes, consistency checks, selected row-level recomputation |
| Keyword comparison and matched ESM3 analysis | Yes | CPU replay and field-wise comparison with retained result JSON |
| Structural scatter and supplementary figure builders | Yes | CPU replay; supplementary rendering also requires LaTeX |
| Historical scorer entry points | Yes | Portable path configuration; no fresh model inference in release validation |
| Manuscript and supplement source snapshot | Yes | Retained anonymous submission source, not a camera-ready edition |
| Raw benchmark cache, checkpoints, full reference databases | No | Must be obtained separately; see provenance and scorer setup |
| Later review correspondence and internal experiments | No | Outside this manuscript-aligned release |

## Repository layout

```text
data/processed/       retained evidence and scorer input manifests
src/                  manuscript audits and historical analysis/build scripts
scripts/              public result replay
scripts/h20/          optional historical scorer entry points
paper/                manuscript snapshot and figure assets/builders
docs/                 reproduction, provenance, limitations, release notes
tests/                numerical regression and input-validation tests
verify_package.py     isolated CPU verification
MANIFEST.sha256       release file checksums
```

## Paper and citation

The paper has been accepted at **AAAI 2027**. This release retains the anonymous manuscript sources in [paper/main.tex](paper/main.tex) and [paper/supplement.tex](paper/supplement.tex). The final author-formatted citation, proceedings URL, DOI, and camera-ready PDF are not included in this release; no placeholder author list or invented publication identifier is supplied. The title above identifies the paper in the meantime.

## License and questions

Original GROVE code is available under the [MIT license](LICENSE). Third-party software, benchmark-derived records, and paper materials are covered separately in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). Please use [GitHub Issues](https://github.com/Lelecolele/GROVE/issues) for reproducibility questions.
