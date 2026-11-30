# `nature-shared/` - shared support package for nature-* skills

This is an installable support package, not a standalone user workflow. It keeps the shared definitions and references used by multiple `nature-*` skills in one place so those sources stay consistent and update together. A complete `npx skills` installation discovers and manages it alongside the user-facing skills.

Sibling skills reference these files through relative paths such as:

```yaml
always_load:
  - ./core/reader-workflow.md
```

## Contents

| File | Consumers |
|---|---|
| `core/reader-workflow.md` | `nature-polishing`, `nature-writing` |
| `core/paper-type-taxonomy.md` | `nature-polishing`, `nature-writing` |
| `core/ethics.md` | `nature-polishing`, `nature-writing` |
| `core/terminology-ledger.md` | `nature-polishing`, `nature-writing`, `nature-reader`, `nature-paper2ppt` |
| `journal-formats/nat-comms.md` | `nature-polishing`, `nature-writing` |
| `chemistry/scope-and-routing.md` | `nature-chemistry` and all chemistry tasks |
| `chemistry/evidence-and-reporting.md` | Chemistry search, reading, writing, statistics, figures, review, and patent tasks |
| `chemistry/safety-and-integrity.md` | Experiment, scale-up, environmental, and research-integrity checks |
| `chemistry/nomenclature-and-units.md` | Chemical entity, structure, name, formula, equation, and unit consistency |
| `chemistry/structure-and-characterization.md` | Molecular/material identity, purity, composition, phase, and orthogonal characterization |
| `chemistry/nmr-and-molecular-spectroscopy.md` | NMR, vibrational/electronic/fluorescence/chiroptical spectroscopy, and EPR |
| `chemistry/mass-spectrometry-and-separations.md` | Chromatography/electrophoresis, MS, ion mobility, impurities, and quantification |
| `chemistry/chromatography-analysis-workflow.md` | Chromatography data request, automated processing, integration, quantification, QC, comparison, and plotting |
| `chemistry/solid-state-surface-and-microscopy.md` | Diffraction/scattering, surface spectroscopy, microscopy, particle size, and porosity |
| `chemistry/sem-eds-and-ebsd-analysis.md` | SEM imaging/morphometry, EDS spectra/maps, and EBSD grain/orientation analysis |
| `chemistry/thermal-elemental-and-composition-analysis.md` | Thermal, elemental/trace, water/volatile, and composition-closure analysis |
| `chemistry/reactions-kinetics-and-mechanisms.md` | Reaction records, kinetics, controls, intermediates, and rival mechanisms |
| `chemistry/analytical-quality-and-metrology.md` | Sampling, calibration, validation, quality control, and measurement uncertainty |
| `chemistry/validation-calibration-and-uncertainty.md` | Method validation, calibration models, detection capability, uncertainty, and decision rules |
| `chemistry/computation-and-cheminformatics.md` | Electronic structure, simulation, cheminformatics, and chemical machine learning |
| `chemistry/materials-catalysis-and-electrochemistry.md` | Materials, catalysis, electrochemistry, photochemistry, and energy-device evidence |
| `chemistry/data-and-interoperability.md` | Chemical identifiers, formats, provenance, integrity, and interoperability |
| `chemistry/authoritative-sources.md` | Routing to authoritative terminology, standards, reference data, and test guidance |

## When to Put Files Here

Only place a file here when two or more skills need to reuse the same content. If the content serves only one skill, keep it in that skill's own `static/` or `references/` directory.

## When to Keep Content Local

The shared layer should hold definitions and references only, such as paper-type classifications, reader workflows, ethics rules, terminology ledgers, or chemistry evidence standards. Skill-specific diagnosis, drafting, modification, and output logic should remain in each skill's own files.

## Relationship With Other Skills

`nature-shared/` is not a standalone workflow. It is a shared dependency package that other `nature-*` skills read on demand.
