# Reproduction guide

## Supported entry points

Run `python verify_package.py` from the repository root after installing `requirements.txt`. The command works without model inference and uses a disposable copy of all manifest-listed files. Legacy scripts may write reports or overwrite result files in that copy; the released checkout is checked again afterward.

`python scripts/replay_results.py` reads candidate-level CSV files and writes only `results/keyword_results.json`. Missing score records, duplicate candidate IDs, nonfinite scores, recorded scorer errors, and out-of-range identities/ranks fail instead of being silently accepted.

| Analysis | Source | Expected result |
|---|---|---|
| Manuscript numerical/protocol assertions | `src/grove_final_manuscript_claim_gate.py` | 280/280 |
| Traceability and claim wording | `src/grove_reviewer_audit.py` | 11/11; no forbidden affirmative overclaim matches |
| Structural scatter | `paper/figures/build_fig3_data.py` | 451 rows; Spearman 0.5365; 130 opposing quadrants, split 65/65 |
| Five-system complete RC | `src/grove_w2_leaderboard_5sys.py` | All fields match; floating-point tolerance 1e-14 |
| Matched ESM3 | `src/grove_esm3_conditioned_matched_audit.py` | 210 pairs; complete RC 0.495238 → 0.633333 |
| Six-system keyword table | `scripts/replay_results.py` | README table reproduced from rows |

The original audit names are historical filenames. Some assertions inspect retained summaries rather than regenerating underlying scores. Passing them does not imply all results have been independently recomputed.

## Dependencies

The default requirements pin the versions tested for this public release: NumPy 2.1.3, pandas 2.2.3, and Matplotlib 3.10.0. They are the CPU replay environment, not the historical model-scoring environment. See `data/processed/grove_reproducibility_provenance.json` for the retained scorer versions and checkpoint hashes.

## Figures

```bash
python verify_package.py --figures
```

This additionally rebuilds four supplementary figures in the temporary copy. A working `pdflatex` and the Times/newtx font packages used by the figure generator are required. To retain rendered outputs, run `python paper/figures/gen_fig_supplement.py` in a separate working copy; that historical script overwrites figure files. Pre-rendered PDFs are included.

The manuscript snapshot can be compiled from `paper/` using `pdflatex`, `bibtex`, then two further `pdflatex` passes for `main.tex` and `supplement.tex`. Compiling does not turn this anonymous snapshot into a camera-ready edition.

## Paired bootstrap conventions

The matched ESM3 audit uses 10,000 specification-level bootstrap resamples, base seed 20260722. It reproduces the complete-RC difference +0.138095 with interval [0.057143, 0.219048]. The main-paper component decomposition reports [0.057, 0.224] from a different seed on the same pairs; the supplement explicitly records both. Do not silently substitute one interval for the other. The paired MRR difference is +0.130547 and the Recall@5 difference +0.204762.

## Maintenance

`MANIFEST.sha256` covers every released payload except itself. Intentional edits require regenerating the manifest before verification. Use `python scripts/update_manifest.py`, then review the diff and rerun the verifier. Regenerating hashes certifies bytes, not scientific correctness.

## Cross-version numerical equality

Python 3.10 and 3.12+ can differ in the last floating-point bits when summing the same retained scores. The release check compares every JSON field, requires exact types, counts, keys, strings, and hashes, and allows an absolute tolerance of 1e-14 for finite floating-point values only. A local Python 3.10 reproduction found two differences in the paired MRR summary, at most 5.56e-17. No reference thresholds, bootstrap samples, candidate counts, or published precision change.
