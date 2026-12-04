# GROVE results: sources and scope

The website summarizes the manuscript and supplementary analyses dated 3 December 2026. Reported estimates and source hashes are recorded in [evidence.json](evidence.json).

Figure 1 was synchronized with the current editable manuscript SVG on 5 December 2026.

## Source identities and released data

Source paths in the evidence record identify files in the research archive. The public repository hosts code and data; manuscript files are maintained separately.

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
