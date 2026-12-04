# GROVE results: sources and scope

The website and both READMEs summarize the main paper and supplement updated on 5 December 2026. Reported estimates and source hashes are recorded in [evidence.json](evidence.json).

Figure 1 was synchronized with the current editable manuscript SVG on 5 December 2026.

## Source identities and released data

Source paths and SHA-256 values in the evidence record identify the current main paper and the supplement files it uses. The main paper now contains the new-generation results directly; the unused older extended-main fragment is not listed as a current source. The public repository hosts code and data; manuscript files are maintained separately.

Released input tables are described in the [data guide](https://github.com/Lelecolele/GROVE/blob/main/docs/DATA.md). Commands and replay coverage are listed in the [reproduction guide](https://github.com/Lelecolele/GROVE/blob/main/docs/REPRODUCIBILITY.md).

## What the comparisons mean

- The historical 210-pair ESM3 comparison and the 205-task three-seed experiment are separate studies. CARE-derived ESM3 and ZymCTRL use further cohorts. Task overlap and differing contrasts prevent pooling these studies into one model ranking.
- Ranking effects are conditioned minus unconditioned except ZymCTRL, which compares correct with shuffled EC labels. All intervals shown for these studies are pointwise 95% task-cluster bootstrap intervals, retaining seeds and paired arms within a task.
- ZymCTRL expanded after pilot inspection and allows unequal realized lengths. Its intervals are descriptive. The separate 16-task ESM3 result remains inconclusive.
- Extreme repetition affects the 615-pair cohort. Excluding pairs with either sequence meeting the repetition criterion is a post-hoc analysis of a different task/seed population. Sequence eligibility and sequence quality are assessed separately.
- No-hit records a completed search with no returned match. Identity remains unmeasured and broader novelty or training-data overlap remains unresolved. An incomplete search is recorded as an RC non-pass with its reason retained.
- The main-paper RC table reports +0.138 [0.057, 0.224] for the historical 210 pairs. The archived JSON and the supplement's hard-control table report an upper bound of 0.219. The website follows the main-paper table. Both estimates are retained with their respective sources because they come from different bootstrap outputs.

## Public release and reproducibility scope

The CPU replay commands reproduce the released historical tables from stored scores. Full inputs for some later experiments summarized on the website are not yet included in the public release.


## Current paper-to-website map

The source locators below refer to the separately maintained manuscript. They identify the reported evidence and do not imply that manuscript files or all underlying experiment inputs are bundled in this repository.

| Website / README content | Current paper source | Scope |
|---|---|---|
| Abstract and author information | Main abstract; authors.tex; main Acknowledgments | 5 December 2026 revision; author order, affiliations and funding follow the manuscript |
| Reference control and ranking rules | Main GROVE Method; Experimental Setup | RC retains its audit denominator; historical and external ranking validity rules are stated separately |
| Reference calibration | Main Same-Task Ranking and Alignment Favors Exact Retrieval | 131 keyword and 325 description tasks; separate 780-output CFP-Gen ranking analysis |
| Historical conditioning comparison | Main InterPro Conditioning Improves Both Core Audits; Supplement L | 210 pairs; RC, MRR, Recall@5 and median rank |
| New-generation arm means and effects | Main table labelled tab:new-ranking; Supplement O–P | 615 ESM3 pairs and two separate 128-pair external contrasts |
| Individual random seeds | Supplement extended_seeds_table.tex | Three seeds × two scorers; 205 pairs per seed |
| Text-pool sensitivity | Main Ranking Gains Survive Pool Changes; Supplement L / extended_ranking_table.tex | All 210 historical pairs under each pool policy |
| Low-complexity sensitivity | Main Gains Persist Beyond Extreme Repetition; Supplement O | Post-hoc 153-pair subset from 115 tasks; equal task weights |
| Supplied-label response | Main Ranking Gains Extend Across Settings; Supplement P | The same ZymCTRL shuffled outputs evaluated against their supplied labels |
| Reference and control sensitivity | Main Robustness; Supplement M–O | Bank, search and control changes remain separate from unfiltered ranking |

## Ranking validity and scorer robustness

Historical ranking uses complete within-task score vectors with minimum ranks for ties. External studies retain all 128 planned outputs per arm and assign zero reciprocal rank and Recall@5 to invalid outputs. The external protocols use average ranks for ties. No target-score ties occur in their reported matrices, so valid-output ranks coincide with the minimum-rank convention.

ProteinCLAP repeats margin and ranking analyses with another scorer and supports RC sensitivity checks. Semantic-hard controls change the fixed-control comparison. These are protocol variants for robustness analysis. ESMFold confidence, Pfam annotations and sequence repetition remain supporting evidence.

The original 260-entry keyword pool contains 195 distinct texts. Deduplication and annotation exclusions are separate sensitivity policies. Arm differences are compared within each policy because removing alternatives can raise absolute MRR mechanically.
