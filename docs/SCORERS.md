# Optional model and database scoring

The default verification command never calls these scripts. The `scripts/h20/` name is retained for compatibility with the manuscript's paths; it is not a requirement to use that GPU model.

These are historical research entry points, not a fully packaged end-to-end runner. This release checks their Python syntax and path plumbing, but does not claim new GPU/model validation. The numerical algorithms and original error handling are retained. Inspect output error fields and coverage before aggregating a new scoring run.

## Asset layout

Set `GROVE_ASSET_ROOT` to a directory containing the original ProTrek/ProteinDT checkouts, input manifests, and external assets. The default is `external/` in this repository. `GROVE_OUTPUT_ROOT` defaults to `results/`; create that directory and its `tmp/` child before using legacy entry points. Paths are resolved by `scripts/h20/grove_paths.py`. No machine-specific home or server path is required, and no third-party Hugging Face mirror is selected automatically.

| Entry point | External requirements | Main input/output overrides |
|---|---|---|
| `grove_target_specificity_protrek.py` | ProTrek checkout and complete checkpoint/backbone files | `GROVE_CANDIDATES`, `GROVE_TEXTS`, `GROVE_OUT_CSV`, `GROVE_OUT_JSON`, `GROVE_BATCH_SIZE` |
| `grove_w1_protrek_axis.py` | Same ProTrek environment | `GROVE_IN`, `GROVE_OUT` |
| `grove_method_hardneg_protrek.py` | ProTrek and hard-negative manifests | See environment variables in the script |
| `grove_w1_nn_identity.py` | MMseqs2 and reference FASTA | `GROVE_IN`, `GROVE_OUT`, `GROVE_MMSEQS`; reference FASTA under asset root |
| `grove_nn_identity_coverage.py` | MMseqs2 and reference FASTA | `GROVE_IN`, `GROVE_REFS`, `GROVE_OUT`, `GROVE_TMP`, `MMSEQS` |
| `grove_w1_fold_axis.py` | ESMFold checkpoint and compatible Transformers/PyTorch | `GROVE_IN`, `GROVE_OUT`, `GROVE_SHARD` |
| `grove_proteindt_clap_score.py` | ProteinDT checkout and four pretrained state dictionaries | `PROTEINDT_REPO`, `PROTEINDT_PRETRAINED`, `GROVE_CROSS_SCORER_MANIFEST`, `GROVE_CROSS_SCORER_OUT` |
| `grove_hmmer_pfam.py` | HMMER and pressed Pfam-A HMM database | `GROVE_IN`, `GROVE_OUT`, `GROVE_HMMSCAN`, `GROVE_EVALUE` |

The saved ranking manifests are in `data/processed/`; pass their paths explicitly through `GROVE_CANDIDATES` and `GROVE_TEXTS`. ProTrek is expected at `GROVE_ASSET_ROOT/ProTrek`, with the original `weights/ProTrek_650M` layout. Pfam is expected at `GROVE_ASSET_ROOT/datasets/pfam/Pfam-A.hmm`. The original simple identity scorer expects `GROVE_ASSET_ROOT/grove_w1_refs.fasta`.

The retained provenance JSON records the historical ProTrek source commit, checkpoint digest, Torch 2.0.1+cu118 / Transformers 4.28.0 environment, ESMFold snapshot, ProteinDT source commit, and MMseqs2/HMMER versions. Use those records to reconstruct the original scoring environment; `requirements.txt` only covers CPU replay.

Raw-input builders under `src/` expect the original PDFBench cache at `data/cache/pdfbench-src/`. This cache is excluded. Running the builders is optional and can overwrite retained tables, so use a separate copy for fresh data preparation.
