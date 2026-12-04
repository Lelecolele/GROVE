# Project website

Primary URL (GitHub Pages): https://lelecolele.github.io/GROVE/

Chinese: https://lelecolele.github.io/GROVE/?lang=zh

The project uses GitHub Pages' free `github.io` address. The obsolete user-site custom-domain binding was removed with the owner's approval, so this project and the personal homepage use their default GitHub Pages URLs. No domain purchase is required.

The static website lives in `site/`. English is the default; `?lang=zh` opens the Chinese version. There are no external font services, analytics, visitor accounts, or application backends.

## Content and data

- `site/index.html`: English page structure and copy.
- `site/app.js`: Chinese translations, metric selection, and copy interaction.
- `site/academic.css`: responsive GROVE layout customizations.
- `site/example.js`: bilingual teaching example with four hypothetical reference-search outcomes; no inference or database search.
- `site/assets/template.css` and `site/assets/bulma.min.css`: retained academic-template styles.
- `site/TEMPLATE_LICENSE.md`: template attribution, adaptation license, and third-party notices.
- `site/results.js`: generated six-system keyword statistics. Do not edit manually.
- `site/assets/workflow-current.svg`: byte-identical copy of the current paper/figures/figure1_editable.svg, synchronized on 5 December 2026.
- `site/assets/workflow.svg`: archived figure generated from the earlier public paper snapshot; not used by the current page.
- `site/EVIDENCE.md` and `site/evidence.json`: reported effects, current manuscript source hashes, and release-scope notes. Manuscript source files and supplementary-text excerpts are not hosted in this repository.

Regenerate the website assets from the released candidate tables:

```bash
python scripts/build_project_site.py
python scripts/update_manifest.py
```

The export calls the same aggregation used by `scripts/replay_results.py`; it performs no inference or reference searches. The interactive six-system chart still uses released candidate tables. The current page additionally summarizes the main-paper and supplement snapshot dated 5 December 2026. Its original-pair RC interval follows the main-paper table [0.057, 0.224]; the historical JSON and the supplementary hard-control table retain [0.057, 0.219]. See `site/EVIDENCE.md` for this source-specific distinction. Do not overwrite archived results to make these intervals match. New experiment summaries do not imply that every extended artifact is already public or covered by the historical CPU replay. The export script does not overwrite `workflow-current.svg` or the current evidence snapshot.

## Reading flow

The bilingual page introduces the research question in plain language before the full workflow figure. A clearly labeled hypothetical example explains why a high matching score is not enough. Expandable sections retain the paper abstract, metric definitions, counting rules, full study tables and evaluation settings. Main results, inconclusive findings, repetitive-sequence limitations and protocol sensitivity remain visible without expanding the details. The 5 December synchronization refreshes the abstract and author metadata. It adds arm-level MRR, individual-seed effects and text-pool sensitivity from the current paper. It also distinguishes historical and external ranking validity rules. Released candidate data and historical replay outputs remain unchanged.

The first-reader review adds explicit evaluation inputs and outputs, three hypothetical result patterns, and explanations of generator/scorer roles and separate study populations. The paired-result summary distinguishes the higher combined RC pass rate from the lower reference-check pass rate in that experiment. Public replay instructions explicitly describe recomputation from retained tables, not new sequence generation or scoring.

The complete worked example is collapsed by default and expands on demand. It follows an invented 80-residue sequence from fixed inputs through eligibility, target-control margin, reference search, full-pool ranking and the retained output record. Its four selectable reference outcomes distinguish a passing identity, a close match, a completed no-hit search and an incomplete search. All example sequences, scores and search results are explicitly hypothetical and separate from research results.

## Local preview

```bash
python -m http.server 8765 --bind 127.0.0.1 --directory site
```

Open http://127.0.0.1:8765/ and check desktop/mobile layouts, all three chart metrics, both languages, links, and the copy button. Use a local HTTP server rather than opening the HTML as a file.

## Publication

GitHub Pages publishes `site/` using `.github/workflows/pages.yml`. Reviewed changes to `site/` pushed to `main` trigger deployment automatically; the workflow can also be dispatched manually. It uploads only the static website, not the repository root, and does not regenerate research outputs. The repository Pages source is GitHub Actions, and the `github-pages` environment permits `main`.

Use relative asset paths so the site works under `/GROVE/`. Keep the README links, canonical URL and Open Graph URL aligned with the actual Pages address. Run `python scripts/update_manifest.py` after source changes and verify the manifest before committing.

The legacy Sites address at https://grove-aaai2027.kajiyuki02.chatgpt.site/ now issues permanent HTTP 308 redirects to https://lelecolele.github.io/GROVE/. Existing document and asset paths and query parameters are preserved; browsers also retain fragment anchors. The Sites checkout contains only the redirect Worker. Maintain all website content in `site/` and deploy it through GitHub Pages; do not copy the website back into the redirect checkout. Hosting credentials and deployment manifests stay outside this public repository.

The page links to result-source notes and public code/data. Full manuscript PDFs and LaTeX sources are maintained separately. Its author order, affiliations, and corresponding-author markers follow the user-confirmed manuscript author block. Only Leandro Yu Jin Liang links to the maintainer GitHub profile; coauthors are plain text. It does not invent a DOI, final bibliographic record, or camera-ready PDF URL. Original code follows the repository MIT license; manuscript and figure rights remain governed by `THIRD_PARTY_NOTICES.md`.


## Synchronizing with a new manuscript revision

Use the current main and supplement entry points together with their actual included source files. Record their hashes in site/evidence.json. Refresh both languages and both READMEs in the same update. Keep original study denominators and retain source-specific uncertainty estimates.

When translated copy changes, update the app.js version query in index.html. Preserve the existing figure version query unless the SVG changes. Validate translation coverage, local asset links and table values against the named sources before publishing. Check the Pages deployment and fetch the live files after it completes.
