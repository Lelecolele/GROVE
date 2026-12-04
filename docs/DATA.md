# Data and provenance

## Origin and boundaries

This release is assembled from the retained anonymous code/data and manuscript-source packages, plus local candidate-level input tables needed by the public replay commands. The data are computational protein-design outputs, reference-search results, text specifications, and derived scores; the release is not a clinical dataset.

`data/processed/grove_reproducibility_provenance.json` records source commits, checkpoint hashes, external reference hashes, search commands, and known provenance gaps. Raw PDFBench cache files, model weights, full Swiss-Prot/Pfam reference resources, and execution environments are not redistributed. Their upstream terms continue to apply.

## Table families

| Files | Meaning |
|---|---|
| `grove_w2_candidates_5sys.csv`, `grove_esm3_cond_cands.csv` | Candidate IDs, specification IDs, generator labels, sequences |
| `grove_w2_*protrek*.csv`, `grove_esm3_cond_protrek.csv` | Assigned-target/control alignment scores and margins |
| `grove_w2_*nn*.csv`, `grove_esm3_cond_nn.csv` | Returned-hit reference identity and identifiers |
| `grove_target_specificity_candidates.csv`, `grove_target_specificity_texts.csv` | Frozen scorer inputs; task and specification pools |
| `grove_target_specificity_protrek.csv` | 3,061 scored candidate rows across separate scopes; own-target ranks and margins |
| `grove_esm3_conditioned_paired_rows.csv` | 210 paired ESM3 rows; legacy proxy indicators require the sequence eligibility correction |
| `grove_esm3_conditioned_matched_audit.json` | Corrected complete-RC and paired ranking results |
| `grove_w1_*lg*.csv` | Structural/alignment join inputs |
| Other JSON summaries | Retained manuscript/supplement evidence and provenance |

Candidate IDs are join keys. Specification IDs are meaningful **within a task**; use `(task, spec_id)` when crossing task pools. A candidate row is not necessarily an independent biological sample.

The 260 keyword specification rows contain **195 distinct exact text strings**. The original released ranking protocol retains specification rows rather than deduplicating their text. The current paper separately reports exact-text deduplication and annotation-based pool sensitivity. The scorer uses rank = 1 + the number of strictly greater scores, so exact ties receive the best tied rank. Reinterpretations using deduplicated texts or pessimistic tie handling are different evaluation settings.

## Reference-search semantics

The main identity statistic is the maximum identity among hits returned by the declared MMseqs2 search. Some released historical tables encode a completed search with no returned hit using a zero sentinel. Read that sentinel with its hit/no-hit status; the current diagnostic record leaves identity unmeasured for no-hit. This is a censored search result, not a measured zero global sequence similarity. The declared-reference gate passes identity ≤ 0.5; the keyword eligibility range is 40–400 canonical residues and the description range 40–600.

## Historical and superseded summaries

`grove_w2_leaderboard_ext.json` and `grove_w2_leaderboard_4sys.json` predate the complete eligibility term; they carry `_superseded` notices. Do not use their RC rates as the final result. Use `grove_w2_leaderboard_5sys.json` and the public row-level replay.

Legacy names including `honest_success`, `pct_novel`, `grounded_success`, and `lc_proxy_pass` are retained for compatibility. They denote operational diagnostics, not demonstrated biological function or global novelty. The historical `grove_esm3_conditioned_eval.json` is a proxy result; the matched audit is the eligibility-aware source.

`grove_claim_rescue_reanalysis.json` is historical combined output; use `grove_rank_stability_final.json` for the final threshold/ranking summary. Historical records remain visible so that corrections and negative outcomes are not hidden.

## Known provenance gaps

The retained raw PDFBench cache has no published hashes in this package. Swiss-Prot has a snapshot timestamp and FASTA hash but no retained release identifier; Pfam-A has a content hash but no retained release label. These gaps prevent claiming bit-for-bit end-to-end regeneration from this repository alone.


## Current-paper extensions and public replay

The current paper reports new ESM3 generation on 205 tasks with three seeds and separate CARE-derived ESM3 and ZymCTRL contrasts on 64 tasks with two seeds. These reported summaries are recorded in site/evidence.json. Their full candidate sequences and score matrices are not all part of this public release.

The external contrasts keep all 128 planned outputs per arm. Invalid outputs contribute zero reciprocal rank and Recall@5. Their validity rules differ from the historical PDFBench length ranges. ZymCTRL permits canonical sequences of length 40–512, while ProteinCLAP truncates inputs above 510 residues. These conventions describe the manuscript experiments and do not change the historical replay tables.
