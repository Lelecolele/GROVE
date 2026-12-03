English | [简体中文](README.zh-CN.md)

# GROVE

[Project website](https://grove-aaai2027.kajiyuki02.chatgpt.site/) · [项目网页（中文）](https://grove-aaai2027.kajiyuki02.chatgpt.site/?lang=zh) · [Current-paper evidence](site/EVIDENCE.md)

Code, processed data, and evaluation tools for **GROVE: Rethinking Evaluation of Function-Conditioned Protein Design—Target Specificity or Reference Overlap?**, accepted at **AAAI 2027**.

**GROVE (Generator Reference-Overlap Vector Evaluation)** separates target specificity from reference overlap in function-conditioned protein design. A high protein–text alignment score may reflect response to the assigned function, resemblance to a known reference, or compatibility with many specifications. GROVE reports two complementary candidate-level audits and keeps structural and annotation evidence as separate supporting diagnostics.

[![Current paper Figure 1: GROVE inputs, reference control, same-task target ranking and candidate diagnostic vector](site/assets/workflow-current.svg)](site/assets/workflow-current.svg)

[View full-size Figure 1](site/assets/workflow-current.svg) · [Manuscript content excerpts and provenance](site/EVIDENCE.md)

This README follows the **3 December 2026 manuscript and the current supplement’s Sections L–Q plus the R artifact map**, consistent with the project website. The repository provides CPU replay for its released historical candidate tables. Later manuscript comparisons are documented in [the evidence snapshot](site/evidence.json); not every underlying extended artifact is publicly released or covered by those replay commands.

## Main findings

- **Alignment can favor exact retrieval.** On 131 shared keyword specifications, retrieval receives a mean ProTrek score of 10.73 versus CFP-Gen’s 7.50, yet every retrieved reference fails complete reference control.
- **Reference distance does not establish target specificity.** Of 620/780 CFP-Gen outputs passing the reference gate, only 154 (24.8%) place their assigned specification in the top five of the 260-entry pool. Unconditioned models pass the gate at rates of 0.950–0.988 while their MRR stays near the uniform-ranking baseline.
- **Conditioning improves average ranking in the tested settings; complete RC remains protocol-dependent.** Two scorers and separate generation studies support ranking gains. Stronger reference search or harder controls can remove or reverse complete-RC gains. The inconclusive comparison is retained below.

## Two complementary audits

| Audit | Question | Reported outcome |
|---|---|---|
| Reference control (RC) | Does the candidate favor its target over a fixed control while clearing a declared-reference gate? | Candidate-level conjunction of eligibility, positive target–control margin, and reference-gate passage |
| Same-task target ranking | Where does the assigned target rank against the complete same-task specification pool? | MRR, Recall@5, and median own-target rank |

Fix the scorer, control mapping, text pool, reference bank, and threshold before comparison. Complete RC keeps every prespecified candidate in its denominator; ineligibility, undefined margins, or incomplete searches count as non-passes. Ranking requires all K scores, uses the better tied rank, and is computed without filtering on RC passage. Complete RC is **not** the product of marginal passage rates.

A completed search with no returned hit passes the operational reference gate, but **no-hit is a distinct unresolved outcome, not measured zero identity**. ProteinCLAP cross-scorer checks, semantic-hard controls, ESMFold pLDDT/pTM, Pfam-A/Pfam2GO, and sequence repetition provide supporting evidence; they do not become additional terms in either core audit.

## Results

### Keyword comparison

The original six-system comparison uses ProTrek, cyclic +7 controls, PDFBench references, and identity threshold 0.5. All systems share a 260-entry ranking pool (195 distinct texts), but candidate counts and specification subsets differ. This is a diagnostic comparison, not a matched leaderboard.

| System | Candidates | Positive control margin | Reference gate | Complete RC | MRR |
|---|---:|---:|---:|---:|---:|
| Exact retrieval | 131 | 0.939 | 0.000 | 0.000 | 0.425 |
| CFP-Gen | 260 | 0.773 | 0.812 | 0.612 | 0.190 |
| ESM3 (InterPro-conditioned) | 210 | 0.724 | 0.876 | 0.633 | 0.152 |
| ESM3 (unconditioned) | 260 | 0.531 | 0.988 | 0.512 | 0.026 |
| ProGen2 (unconditioned) | 260 | 0.469 | 0.958 | 0.454 | 0.024 |
| ProtGPT2 (unconditioned) | 260 | 0.504 | 0.950 | 0.465 | 0.021 |

### Original task-matched ESM3 comparison

On 210 historical specification pairs under the original PDFBench protocol, InterPro conditioning changes:

| Metric | Unconditioned | InterPro-conditioned | Paired change [95% CI] |
|---|---:|---:|---|
| Positive control margin | 0.509 | 0.724 | +0.214 [0.133, 0.295] |
| Reference gate | 0.991 | 0.876 | −0.114 [−0.162, −0.067] |
| Complete RC | 0.495 | 0.633 | +0.138 [0.057, 0.224] |
| Target-ranking MRR | 0.021 | 0.152 | +0.131 [0.092, 0.171] |

These are task-matched outputs; the historical records do not establish equal decoding settings or lengths. The RC interval above follows the current main-paper table, as does the website. The archived audit JSON and the supplementary hard-control table retain an upper bound of 0.219; those source-specific estimates are preserved rather than overwritten. See [the estimate note](site/EVIDENCE.md#what-the-comparisons-mean).

### Ranking across scorers and tasks

Paired changes with pointwise 95% task-cluster bootstrap intervals; each resample retains paired arms and all seeds within a task. Contrasts are conditioned minus unconditioned except ZymCTRL, which compares correct with shuffled EC labels.

| Study | Scope | ProTrek ΔMRR [95% CI] | ProteinCLAP ΔMRR [95% CI] |
|---|---|---|---|
| Historical ESM3 | 210 task-matched pairs | +0.1305 [0.0920, 0.1713] | +0.0930 [0.0658, 0.1225] |
| Three-seed ESM3 | 205 tasks × 3 seeds · 615 pairs | +0.1449 [0.1141, 0.1778] | +0.0803 [0.0582, 0.1046] |
| CARE-derived ESM3 | 64 tasks × 2 seeds · 128 pairs | +0.3243 [0.2388, 0.4118] | +0.1114 [0.0548, 0.1760] |
| ZymCTRL: correct vs shuffled EC | 64 tasks × 2 seeds · 128 pairs | +0.6274 [0.5316, 0.7206] | +0.1269 [0.0639, 0.1960] |
| Separate ESM3 comparison | 16 tasks × 3 seeds · inconclusive | +0.0576 [−0.0647, 0.2087] | −0.0306 [−0.0962, 0.0206] |

The 205-task ESM3 study shares weights, random state, sequence length, temperature, and decoding steps within pairs; five toxin-activity tasks were excluded before generation. It is separate from the historical 210-pair cohort. The external studies use a fixed 137-text EC pool. ZymCTRL permits unequal realized lengths and expanded after pilot inspection, so its intervals are descriptive. Cohorts and contrasts differ; effect sizes do not establish a universal generator ordering.

**Sequence quality remains a limitation.** One residue supplies at least 90% of 431/615 unconditioned and 117/615 conditioned outputs. Removing pairs with either arm meeting that criterion leaves 153 pairs from 115 tasks. Task-weighted ΔMRR remains +0.2057 [0.1478, 0.2676] / +0.0981 [0.0590, 0.1425] for ProTrek / ProteinCLAP. This post-hoc subset changes the population and does not isolate the causal contribution of complexity.

### Reference-search and control sensitivity

The same 615 pairs use cyclic +7 controls and identity threshold 0.5. Differences below are conditioned-minus-unconditioned complete RC in **percentage points (pp)**, with 95% task-cluster intervals.

| Reference bank / search | ProTrek ΔRC (pp) [95% CI] | ProteinCLAP ΔRC (pp) [95% CI] |
|---|---|---|
| PDFBench · original | +12.20 [6.34, 18.21] | +13.66 [7.48, 20.16] |
| PDFBench · sensitive | +5.04 [−0.98, 11.22] | +5.37 [−0.65, 11.54] |
| Swiss-Prot · original | +5.20 [−0.65, 11.22] | +5.37 [−0.81, 11.54] |
| Swiss-Prot · sensitive | −12.52 [−18.37, −6.50] | −12.52 [−18.54, −6.67] |

Original search uses sensitivity 5.7 and at most 5 hits; sensitive search uses 7.5 and at most 300. PDFBench has 6,006 reference sequences; the fixed Swiss-Prot snapshot has 575,503. The threshold is unchanged. On the historical 210 pairs, replacing cyclic +7 with one semantic-hard control changes ProTrek’s PDFBench RC gain from +13.81 pp to −0.95 pp [−9.52, 7.62]. Full-pool ranking uses no sampled control and is unchanged by that control swap.

Sources: [current main-paper evidence](site/manuscript/extended_results_main.tex), [supplementary L–Q protocols](site/manuscript/extended_results_supplement.tex), [three-seed ranking](site/manuscript/extended_seeds_table.tex), and [RC sensitivity](site/manuscript/extended_seed_rc_table.tex).

## Released evaluation data

| Historical scope | Specifications | Candidate rows | Ranking pool |
|---|---:|---:|---:|
| Keyword system comparison | 260 | 1,381 | 260 specifications |
| Keyword output completion | 260 | 780 | 260 specifications |
| Description-guided evaluation | 300 | 900 | 300 specifications |

These **3,061 released candidate rows** describe the historical ranking table, not the total scope of the current paper. The original 210-pair ESM3 comparison is a subset of the keyword comparison; the 260-row and 780-row CFP-Gen cohorts overlap. Later studies may reuse tasks. Do not sum these scopes into one independent cohort.

Processed records are in `data/processed/`. Candidate IDs identify sequences; specification IDs are task-scoped. Raw benchmark caches, model weights, and full reference banks are obtained separately. See [data schemas and provenance](docs/DATA.md) and [the current artifact map](site/manuscript/supplement_artifact_map.tex).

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

# Verify release integrity and run the historical CPU replay suite.
python verify_package.py
```

The first command prints the result table and writes `results/keyword_results.json`. It joins sequence eligibility, target–control margins, declared-reference identities, and own-target ranks by candidate ID. Missing score records, duplicate IDs, and nonfinite values cause an error.

The verifier checks `MANIFEST.sha256`, runs the historical analyses in a temporary copy, and confirms that the released inputs remain unchanged. Output definitions and expected checks: [docs/REPRODUCIBILITY.md](docs/REPRODUCIBILITY.md).

## Historical analyses included in this release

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

## Running the scorers

Optional entry points in `scripts/h20/` cover ProTrek, ProteinCLAP, ESMFold, MMseqs2, and HMMER/Pfam. The directory name is historical and does not require a specific GPU model.

Set `GROVE_ASSET_ROOT` to the external asset directory and `GROVE_OUTPUT_ROOT` to the output directory, then configure the input/output variables for the selected scorer. The saved ranking input manifests are included under `data/processed/`. Checkpoint hashes, software versions, and script-specific settings are documented in [docs/SCORERS.md](docs/SCORERS.md). These scripts are separate from the CPU replay environment.

## What the verifier checks

1. Every manifest-listed payload matches its SHA-256 digest.
2. The 280 numerical/protocol assertions for the archived manuscript snapshot and 11 traceability assertions pass.
3. The structural scatter reconstructs 451 rows and the reported statistics.
4. The keyword RC aggregation and matched ESM3 bootstrap reproduce the retained outputs.
5. Eight regression/input-validation tests pass, including the published keyword table and missing-data checks.
6. Recomputed JSON fields match, allowing only finite-float absolute roundoff of `1e-14`; counts, types, keys, and hashes remain exact.
7. The released inputs are unchanged after replay.

Some checks read retained summaries; they do not rerun the underlying models. These checks cover the released historical analyses, not all experiments in the current manuscript, and do not constitute independent biological validation.

## Known limitations

- RC depends on the declared reference bank, search, threshold, eligibility, and control text. No-hit does not establish zero identity or global novelty; zero sentinels in archived data are not measured identities.
- Ranking is scorer-relative and uses optimistic ties over specification rows, including repeated texts. The tie-free uniform baseline is not an exact null for duplicated texts.
- The historical 210-pair cohort lacks verified matching of generation settings and lengths. The new three-seed cohort matches those settings but includes substantial extreme repetition. These limitations belong to different studies.
- ZymCTRL uses a different conditioning contrast and descriptive intervals after pilot expansion. The separate 16-task ESM3 result remains inconclusive.
- Computational diagnostics do not establish biological activity, de novo provenance, independence from training data, or a universal generator ordering. No new wet-lab measurements validate the generated candidates.
- CPU replay validates retained historical results. It neither reruns the underlying models nor reproduces every later manuscript study from bundled inputs.

Further interpretation: [limitations](docs/LIMITATIONS.md) and [current-paper source/estimate notes](site/EVIDENCE.md).

## Contributor

[Lelecolele](https://github.com/Lelecolele) is the sole contributor and maintainer of this repository. Please use [GitHub Issues](https://github.com/Lelecolele/GROVE/issues) for questions about the code or reproduction.

## License

Original GROVE code: [MIT License](LICENSE). Third-party software, benchmark-derived records, manuscript text, and paper figures retain their separate rights; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## Paper

**GROVE: Rethinking Evaluation of Function-Conditioned Protein Design—Target Specificity or Reference Overlap?** — AAAI 2027, accepted.

[Current manuscript content excerpts](site/EVIDENCE.md) document the results summarized here and on the website, without author/contact metadata. The anonymous [main source](paper/main.tex) and [supplement source](paper/supplement.tex) under `paper/` are an earlier released snapshot. The excerpts are evidence records, not a standalone compilable paper package. The final proceedings citation and public paper PDF will be linked when available.
