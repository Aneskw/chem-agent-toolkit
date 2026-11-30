# `nature-chemistry` Skill

[中文说明](README.md)

The chemistry-wide research coordinator: build a chemical evidence chain first, then invoke search, writing, figure, statistics, review, data, presentation, or patent skills to produce a verifiable artifact.

## What To Use It For

- Organic, inorganic, physical, analytical, materials, polymer, catalytic, electrochemical, photochemical, environmental, computational, chemical-biology, medicinal, and process chemistry
- Reaction routes, structure characterization, purity, mechanism, kinetics, thermodynamics, spectroscopy, electrochemistry, and materials-performance analysis
- Chemistry manuscripts, reviews, figures, slides, experiment records, reviewer responses, data packages, and patents

## Typical Requests

- `Audit the evidence chain for this catalytic reaction and separate observed intermediates from a proposed mechanism.`
- `Turn these NMR, HRMS, and chromatography results into a publication-ready compound-characterization section.`
- `Prompt me to upload HPLC/GC/IC/SEC data, then automatically run peak analysis, quantification, and matching plots.`
- `Design the search, statistics, figure, and writing workflow for an electrocatalysis paper.`
- `Review whether the structure-property claims in this polymer paper are supported.`

## What You Need To Provide

Provide any available paper, lab record, reaction scheme, spectrum, data table, computational output, reviewer comment, or research goal. Missing critical conditions are listed explicitly rather than guessed.

## Workflow

The skill identifies the chemistry branch and evidence chain; loads only the needed
module for characterization, reaction/kinetics/mechanism, analytical metrology,
computation/cheminformatics, materials/catalysis/electrochemistry, chemical data, or
authoritative sources; checks identity/purity, conditions, normalization,
reproducibility, uncertainty, and safety boundaries; and routes the task to the most
suitable `nature-*` skill.

## Chemistry Knowledge Modules

| Module | Coverage |
|---|---|
| Structure and characterization gate | Identity, purity, composition, phase, morphology, orthogonal evidence, and claim levels |
| NMR and molecular spectroscopy | Solution/solid-state and quantitative NMR, IR/Raman, UV–Vis/fluorescence, chiroptical spectroscopy, and EPR |
| Mass spectrometry and separations | GC/LC/IC/CE/SEC, HRMS/MS, ion mobility, impurity profiles, and quantification |
| Automated chromatography workflow | Request traces/peak tables/calibration and QC data once, then run baseline, peak, integration, quantification, comparison, and plotting workflows |
| Solid state, surface, and microscopy | Powder/total scattering, XPS/XAS, SEM/TEM/AFM, particle size, area, and porosity |
| SEM, EDS, and EBSD | SE/BSE contrast, imaging artifacts, morphology/particle statistics, elemental quantification, and grain/orientation analysis |
| Thermal, elemental, and composition | TGA/DSC/DMA, CHNS, ICP/AAS/XRF, water/volatiles, titration, and composition closure |
| Reactions, kinetics, and mechanisms | Reaction records, yield/selectivity, transport controls, kinetic design, isotope evidence, and rival mechanisms |
| Analytical quality, validation, and metrology | Sampling, calibration models, selectivity, LOD/LOQ, precision/trueness, uncertainty, decision rules, and transfer |
| Computation and cheminformatics | Electronic structure, molecular simulation, structure standardization, leakage, applicability, and reproducibility |
| Materials, catalysis, and electrochemistry | Sample lifecycle, structure–property chains, activity normalization, electro/photochemistry, and stability |
| Data and interoperability | Chemical identifiers, open formats, raw data, provenance, checksums, and submission packages |
| Authoritative sources | On-demand routing to IUPAC, NIST, IUCr, PubChem, OECD, and Eurachem |

## Outputs

It returns the requested research artifact with compact chemistry QA covering evidence basis, characterization status, conditions and normalization, mechanistic claim level, reproducibility, uncertainty, and unresolved risk.

Chromatography tasks also return a data inventory, processing record, processed
traces, peak table, supported quantification/QC results, raw overlays, normalized
annotated traces, and calibration, residual, or QC plots when the inputs support them.

## Boundaries

It does not invent structures, spectral peaks, yields, reaction conditions, computational settings, or citations. High-hazard operations, scale-up, unknown compatibility, or environmental release require explicit risk flags and professional safety review.

## Related Skills

The coordinator invokes `nature-academic-search`, `nature-reader`, `nature-paper-card`, `nature-writing`, `nature-polishing`, `nature-statistics`, `nature-figure`, `nature-reviewer`, `nature-response`, `nature-data`, `nature-paper2ppt`, `nature-experiment-log`, or `nature-paper-to-patent` as the task requires.
