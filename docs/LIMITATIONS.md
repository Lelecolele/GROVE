# Interpretation and limitations

- GROVE is a computational diagnostic framework. Alignment, folding confidence, reference distance, and annotation matches do not establish binding, biochemical activity, or wet-lab function.
- Complete RC and same-task ranking answer different questions. Reference-distant unconditioned outputs can pass RC yet rank their assigned targets near chance.
- RC is conditional on the reference database, search settings, threshold, eligibility, and control text. A no-hit result is not a global novelty certificate.
- All six keyword systems share the text pool but not the same candidate/specification counts. Only the stated 210-pair ESM3 analysis is matched between its two conditions. Its original generation settings should not be described as a fully parameter/length-matched intervention.
- Conditioning improves the target margin while decreasing reference-gate passage. Both components are reported. Rankings can change with the reference database and threshold.
- Duplicate text strings and optimistic tie handling remain part of the frozen specification-level ranking protocol. The tie-free uniform MRR/Recall expectation is a reference calculation, not an exact null distribution for duplicated texts.
- Reranking metrics aligned with the selection objective are implementation diagnostics. Pfam presence and structural confidence are supporting evidence, not independent confirmation of the requested function.
- Some artifacts are retained aggregates; the release verifies their consistency without rerunning the external scorers. The full score matrices, raw caches, and model environments are not bundled.
- The manuscript files are the retained anonymous snapshot. Later review correspondence and exploratory experiments are not represented as manuscript results here.
