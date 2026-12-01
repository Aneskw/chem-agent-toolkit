# Chemistry workflow map

Load only the row that matches the requested artifact.

| Need | Primary skill | Chemistry handoff |
|---|---|---|
| Discover or verify papers, reactions, compounds, methods, or citations | `nature-academic-search`; `nature-citation`; `nature-downloader` | Carry names, formulae, CAS RN when verified, DOI, InChIKey/SMILES when supplied, reaction family, and property/condition filters. |
| Monitor a chemistry topic | `nature-literature-pipeline` | Score chemical relevance, evidence completeness, novelty, reproducibility, and access to supporting information. |
| Read, translate, or deeply analyze one paper | `nature-reader`; `nature-paper-card` | Preserve schemes, compound labels, equations, spectra, tables, SI anchors, conditions, and claim-evidence levels. |
| Plan, draft, or polish a manuscript | `nature-writing`; `nature-polishing`; `nature-proposal-writer` | Use the chemistry evidence ledger; keep Experimental/Methods, characterization, scope, limitations, and safety statements traceable. |
| Analyze quantitative evidence | `nature-statistics` | Define experimental unit, batch, technical repeat, calibration, uncertainty, fit model, normalization basis, and exclusion rules. |
| Analyze and plot chromatography data | `nature-chemistry`; `nature-statistics`; `nature-figure` | Prompt once for raw traces/peak tables/calibration and metadata; inventory, process, integrate, quantify or compare, then produce diagnostic and publication-ready figures with an audit trail. |
| Create a scientific figure or mechanism diagram | `nature-figure` | Preserve chemical structures and labels; encode conditions, uncertainty, normalization, and mechanistic status. |
| Prepare slides | `nature-paper2ppt` | Use scheme-to-evidence storytelling; do not crop away compound labels, legends, axes, or conditions. |
| Record experiments | `nature-experiment-log` | Capture batch/reagent identity, amounts, equivalents, conditions, work-up, observations, raw-data paths, yield, waste, and deviations. |
| Audit a manuscript or reply to reviewers | `nature-reviewer`; `nature-response`; `nature-ref-verifier` | Test identity/purity, controls, mass balance, characterization, scope, reproducibility, mechanism, uncertainty, and citation accuracy. |
| Prepare data availability and repositories | `nature-data` | Separate machine-readable structures, spectra, raw instrument data, processed data, scripts, and computational inputs/outputs. |
| Convert research into patent material | `nature-paper-to-patent` | Map every chemical entity, range, condition, effect, example, and claim feature to source evidence; do not generalize beyond support. |
