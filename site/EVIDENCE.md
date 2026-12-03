# GROVE website evidence — manuscript snapshot, 3 December 2026

This website summarizes the current manuscript and supplementary analyses. It preserves the original academic-page layout and uses the exact Figure 1 referenced by the current manuscript, converted directly to SVG. No new generation, model scoring, reference search or statistical experiment was performed for this update.

## Source map

The following content excerpts omit the manuscript author/contact metadata. They are readable evidence excerpts, not a standalone compilable paper package. Figure and manuscript rights remain separate from the website template and software licenses. Source SHA-256 hashes and displayed effects are recorded in [evidence.json](evidence.json).

- [paper/main.tex](manuscript/main-content.tex)
- [paper/sections/extended_results_main.tex](manuscript/extended_results_main.tex)
- [paper/sections/extended_results_supplement.tex](manuscript/extended_results_supplement.tex)
- [paper/sections/extended_seeds_table.tex](manuscript/extended_seeds_table.tex)
- [paper/sections/extended_seed_rc_table.tex](manuscript/extended_seed_rc_table.tex)
- [paper/sections/extended_hard_table.tex](manuscript/extended_hard_table.tex)
- [paper/sections/extended_systems_table.tex](manuscript/extended_systems_table.tex)

- [Current supplementary artifact map](manuscript/supplement_artifact_map.tex).

- [Current Figure 1](assets/workflow-current.svg), from `paper/figures/figure1_grove_overview.pdf`.

The current supplement retains Sections L–Q and an R artifact map. The website follows that scope; previously drafted additional measurement/selection analyses are not presented as part of this manuscript.

## What the comparisons mean

- Historical 210-pair ESM3, the new 205-task three-seed experiment, CARE-derived ESM3, and ZymCTRL are distinct studies. Do not pool overlapping tasks, candidate rows or their effect sizes into one model ranking.
- Ranking effects are conditioned minus unconditioned except ZymCTRL, which compares correct with shuffled EC labels. All intervals shown for these studies are pointwise 95% task-cluster bootstrap intervals, retaining seeds and paired arms within a task.
- ZymCTRL expanded after pilot inspection and allows unequal realized lengths; its intervals are descriptive. The separate 16-task ESM3 result remains inconclusive.
- Extreme repetition affects the 615-pair cohort. The neither-repeating subgroup is post-hoc and changes the task/seed population. Eligibility is not a sequence-quality guarantee.
- No-hit means a completed search returned no hit. It is distinct from measured low identity and does not establish zero identity, global novelty or independence from training data. Incomplete searches do not pass RC.
- The current main-paper RC table reports +0.138 [0.057, 0.224] for the historical 210 pairs. The archived JSON and the supplement's hard-control table report an upper bound of 0.219. The website's original-pair panel follows the current main-paper table; archived results are preserved, not silently rewritten. These source-specific interval estimates must not be treated as identical bootstrap outputs.

## Public release and reproducibility scope

The existing [repository paper directory](https://github.com/Lelecolele/GROVE/tree/main/paper) is an earlier released source snapshot. The content excerpts above document the current-paper additions used by this page. The repository's CPU replay commands reproduce its released historical tables, not every later experiment summarized here. Paths in the research archive do not imply that all underlying extended artifacts have already been publicly released. No public PDF URL, DOI, final proceedings record, or new contributor attribution is inferred from local files.
