# Project website

Public URL: https://grove-aaai2027.kajiyuki02.chatgpt.site/

The static website lives in `site/`. English is the default; `?lang=zh` opens the Chinese version. There are no external font services, analytics, visitor accounts, or application backends.

## Content and data

- `site/index.html`: English page structure and copy.
- `site/app.js`: Chinese translations, metric selection, and copy interaction.
- `site/academic.css`: responsive GROVE layout customizations.
- `site/assets/template.css` and `site/assets/bulma.min.css`: retained academic-template styles.
- `site/TEMPLATE_LICENSE.md`: template attribution, adaptation license, and third-party notices.
- `site/results.js`: generated six-system keyword statistics. Do not edit manually.
- `site/assets/workflow.svg`: copy of the manuscript figure in `docs/assets/workflow.svg`.

Regenerate the website assets from the released candidate tables:

```bash
python scripts/build_project_site.py
python scripts/update_manifest.py
```

The export calls the same aggregation used by `scripts/replay_results.py`; it performs no inference or reference searches. The displayed matched ESM3 numbers and confidence intervals come from `data/processed/grove_esm3_conditioned_matched_audit.json`. If those results are intentionally revised, update the paired-comparison text in both languages as well.

## Local preview

```bash
python -m http.server 8765 --bind 127.0.0.1 --directory site
```

Open http://127.0.0.1:8765/ and check desktop/mobile layouts, all three chart metrics, both languages, links, and the copy button. Use a local HTTP server rather than opening the HTML as a file.

## Publication

The public page is hosted independently with Sites; it does not depend on the account's GitHub Pages custom domain. Website source remains in this repository. To publish an update, regenerate the assets, copy the reviewed `site/` payload into the existing Sites deployment checkout's `dist/`, and publish a new version of that same Site. Keep the deployment manifest and all hosting credentials outside this public repository. Committing here alone does not publish a new hosted version.

The page links to released manuscript sources. It does not invent a DOI, final bibliographic record, author list, or camera-ready PDF URL. Original code follows the repository MIT license; manuscript and figure rights remain governed by `THIRD_PARTY_NOTICES.md`.
