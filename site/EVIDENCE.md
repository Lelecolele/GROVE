# GROVE website evidence — manuscript snapshot, 3 December 2026

This website summarizes the current manuscript and supplementary analyses. It preserves the original academic-page layout and uses the exact Figure 1 referenced by the current manuscript, converted directly to SVG. No new generation, model scoring, reference search or statistical experiment was performed for this update.

## Source identities and released data

Manuscript PDFs, LaTeX sources, and supplementary-text excerpts are no longer distributed in this code repository. Historical source SHA-256 hashes and displayed effects remain recorded in [evidence.json](evidence.json); the source paths identify the research archive and are not downloadable repository files.

The website retains its project overview, result summaries, and [workflow illustration](assets/workflow-current.svg). Released input tables and replay coverage are described in the repository's [data guide](https://github.com/Lelecolele/GROVE/blob/main/docs/DATA.md) and [reproduction guide](https://github.com/Lelecolele/GROVE/blob/main/docs/REPRODUCIBILITY.md).

## What the comparisons mean

- Historical 210-pair ESM3, the new 205-task three-seed experiment, CARE-derived ESM3, and ZymCTRL are distinct studies. Do not pool overlapping tasks, candidate rows or their effect sizes into one model ranking.
- Ranking effects are conditioned minus unconditioned except ZymCTRL, which compares correct with shuffled EC labels. All intervals shown for these studies are pointwise 95% task-cluster bootstrap intervals, retaining seeds and paired arms within a task.
- ZymCTRL expanded after pilot inspection and allows unequal realized lengths; its intervals are descriptive. The separate 16-task ESM3 result remains inconclusive.
- Extreme repetition affects the 615-pair cohort. The neither-repeating subgroup is post-hoc and changes the task/seed population. Eligibility is not a sequence-quality guarantee.
- No-hit means a completed search returned no hit. It is distinct from measured low identity and does not establish zero identity, global novelty or independence from training data. Incomplete searches do not pass RC.
- The current main-paper RC table reports +0.138 [0.057, 0.224] for the historical 210 pairs. The archived JSON and the supplement's hard-control table report an upper bound of 0.219. The website's original-pair panel follows the current main-paper table; archived results are preserved, not silently rewritten. These source-specific interval estimates must not be treated as identical bootstrap outputs.

## Public release and reproducibility scope

The repository's CPU replay commands reproduce its released historical tables, not every later experiment summarized here. Paths in the research archive do not imply that all underlying extended artifacts have been publicly released. This repository now distributes code, data and documentation; manuscript files are maintained separately. No public PDF URL, DOI, or final proceedings record is inferred from local files.
