---
name: nature-chemistry
description: Route and execute chemistry research workflows across organic synthesis, inorganic and organometallic chemistry, physical and theoretical chemistry, analytical chemistry, materials and polymer chemistry, catalysis, electrochemistry, photochemistry, energy, environmental chemistry, chemical biology, medicinal chemistry, and process chemistry. Use for chemical literature searches, reaction or mechanism analysis, structure and purity evidence, spectra and characterization, kinetics and thermodynamics, computational chemistry, experiment planning or records, chemistry figures, manuscripts, peer review, chromatography data ingestion, automated peak analysis and plotting, data packages, presentations, patents, and Chinese requests such as 化学科研、化学论文、有机合成、 催化、表征、光谱、色谱分析、色谱绘图、电化学、高分子、材料化学、计算化学、反应机理.
---

## Local execution

Required local references and helper modules are included in this package. Run Python examples from the package directory; install the task-specific scientific dependencies stated below.

# Nature Chemistry

Use this skill as the chemistry-domain coordinator for the `nature-*` suite. Keep the
chemistry reasoning here and in shared chemistry references; delegate artifact-specific
work to the downstream skill that owns that artifact.

## Start every task

1. Identify the chemistry branch, task, supplied evidence, desired artifact, and claim level.
2. Read only the needed shared files:
   - Field selection or task routing: `references/shared/skills/nature-shared/chemistry/scope-and-routing.md`
   - Identity, purity, characterization, reaction, mechanism, and quantitative evidence:
     `references/shared/skills/nature-shared/chemistry/evidence-and-reporting.md`
   - Spectra, chromatography, diffraction, microscopy, composition, phase, or purity:
     `references/shared/skills/nature-shared/chemistry/structure-and-characterization.md`
   - NMR, IR/Raman, UV–Vis/fluorescence, chiroptical spectroscopy, or EPR:
     `references/shared/skills/nature-shared/chemistry/nmr-and-molecular-spectroscopy.md`
   - GC/LC/CE/SEC, MS/MS, ion mobility, impurity profiling, or hyphenated analysis:
     `references/shared/skills/nature-shared/chemistry/mass-spectrometry-and-separations.md`
   - Chromatography data upload, automated peak/integration analysis, quantification,
     QC, comparison, or plotting:
     `references/shared/skills/nature-shared/chemistry/chromatography-analysis-workflow.md`
   - Powder/total scattering, XPS/XAS, microscopy, particle size, area, or porosity:
     `references/shared/skills/nature-shared/chemistry/solid-state-surface-and-microscopy.md`
   - SEM morphology or particle measurements, SEM–EDS spectra/maps, or EBSD:
     `references/shared/skills/nature-shared/chemistry/sem-eds-and-ebsd-analysis.md`
   - TGA/DSC/DMA, elemental/trace analysis, water/volatile content, or composition:
     `references/shared/skills/nature-shared/chemistry/thermal-elemental-and-composition-analysis.md`
   - Synthesis, catalysis, reaction optimization, kinetics, isotope effects, or mechanisms:
     `references/shared/skills/nature-shared/chemistry/reactions-kinetics-and-mechanisms.md`
   - Sampling, calibration, validation, LOD/LOQ, quality control, or uncertainty:
     `references/shared/skills/nature-shared/chemistry/analytical-quality-and-metrology.md`
   - Detailed method validation, calibration design, decision limits, or uncertainty:
     `references/shared/skills/nature-shared/chemistry/validation-calibration-and-uncertainty.md`
   - Electronic structure, molecular simulation, cheminformatics, or chemical ML:
     `references/shared/skills/nature-shared/chemistry/computation-and-cheminformatics.md`
   - Materials, interfaces, catalysts, electrochemistry, photochemistry, or devices:
     `references/shared/skills/nature-shared/chemistry/materials-catalysis-and-electrochemistry.md`
   - Chemical data packages, identifiers, formats, provenance, or repositories:
     `references/shared/skills/nature-shared/chemistry/data-and-interoperability.md`
   - Definitions, reference data, standards, or official test guidance:
     `references/shared/skills/nature-shared/chemistry/authoritative-sources.md`
   - Hazard, scale-up, environmental, dual-use, and research-integrity checks:
     `references/shared/skills/nature-shared/chemistry/safety-and-integrity.md`
   - Names, formulae, structures, units, and terminology:
     `references/shared/skills/nature-shared/chemistry/nomenclature-and-units.md`
   Do not load all modules by default. Load the smallest set that covers the claim,
   measurement, and requested artifact.
3. Build a chemistry evidence ledger before drafting conclusions:

```text
claim_id | chemical entity/system | sample/batch | claim | evidence
method/condition | replication | uncertainty/limit | source anchor
support level | unresolved risk
```

4. Select the downstream workflow from [references/workflow-map.md](references/workflow-map.md).
5. Preserve chemical identifiers and experimental conditions through every handoff.

When a chromatography-analysis request contains no usable data, use the upload prompt
from `chromatography-analysis-workflow.md`. Once sufficient data arrive, continue through
inventory, analysis, tables, and supported figures without asking the user to restate the task.

## Chemistry reasoning contract

- Distinguish observed results, data-derived interpretations, proposed mechanisms, and
  speculation. Do not promote one level into the next.
- Treat structure, composition, purity, yield, selectivity, performance, stability, and
  mechanism as separate claims with separate evidence requirements.
- Preserve temperature, pressure, atmosphere, concentration, solvent, time, electrode
  configuration, irradiation conditions, instrument settings, and computational level
  whenever they affect reproducibility or interpretation.
- Use the correct denominator and basis: isolated versus assay yield, conversion versus
  selectivity, mass versus molar concentration, geometric versus electrochemically active
  area, gravimetric versus areal capacity, dry versus wet basis, and so on.
- Keep negative results, failed controls, batch variability, spectral ambiguity, and
  measurement limits visible.
- Never invent structures, spectra, peaks, yields, conditions, accession identifiers,
  safety facts, software settings, or literature support.

## Cross-direction routing

Classify by the dominant evidence chain, not only by a discipline label:

- **Synthesis and molecular chemistry:** precursor → conditions → transformation →
  isolation → identity → purity → yield/selectivity → scope.
- **Catalysis and mechanisms:** catalyst state → controlled conditions → rate/selectivity →
  controls → intermediates → kinetic/isotopic/computational support → bounded mechanism.
- **Materials, polymers, and interfaces:** synthesis/processing → composition/structure →
  morphology → property → device/performance → stability → failure mode.
- **Analytical chemistry:** measurand → sampling → calibration → selectivity →
  sensitivity/LOD/LOQ → precision/accuracy → matrix effects → uncertainty.
- **Physical and computational chemistry:** model/system → assumptions → observable →
  fit/convergence → uncertainty → comparison with experiment → applicability boundary.
- **Electrochemistry, photochemistry, and energy:** cell/light configuration → protocol →
  normalization → controls → efficiency/selectivity → degradation → reproducibility.
- **Environmental and process chemistry:** feed/matrix → transformation/separation →
  mass balance → emissions/by-products → scale and energy basis → safety and lifecycle boundary.
- **Chemical biology and medicinal chemistry:** chemical identity and exposure →
  target engagement or assay response → selectivity → orthogonal validation →
  pharmacological or biological boundary. Use biomedical guidance only for the biological
  portion; chemistry evidence remains mandatory.

## Output

Return the requested artifact plus a compact chemistry QA block:

```text
Chemistry scope:
Evidence basis:
Identity/purity status:
Conditions and normalization basis:
Mechanistic claim level:
Reproducibility/uncertainty:
Safety or scale-up flags:
Missing author input:
Downstream skill(s) used:
```

Do not expose the router mechanics when the user only wants a clean final artifact; retain
the QA findings in an appendix or handoff note instead.


## Source

Adapted from [taobaoaz/nature-chemistry-skills](https://github.com/taobaoaz/nature-chemistry-skills/blob/b5add3b9744017f93ce602f1cc5b47bd6d87d417/skills/nature-chemistry/SKILL.md) at `b5add3b9744017f93ce602f1cc5b47bd6d87d417`. Local changes cover package paths, required support files, and the selected workflow scope.

Upstream terms: [LICENSE](LICENSE), [NOTICE](NOTICE).
