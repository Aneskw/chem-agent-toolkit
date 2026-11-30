# Structure, Composition, and Characterization

Use this module when a claim depends on chemical identity, composition, purity,
phase, morphology, or molecular/material structure.

## Load a specialist module when needed

| Evidence family | Specialist module |
|---|---|
| NMR, IR/Raman, electronic/fluorescence, chiroptical, or EPR | `nmr-and-molecular-spectroscopy.md` |
| GC/LC/CE/SEC, MS/MS, ion mobility, impurity or purity analysis | `mass-spectrometry-and-separations.md` |
| Diffraction/scattering, surface analysis, microscopy, size or porosity | `solid-state-surface-and-microscopy.md` |
| Thermal, elemental/trace, water/volatile, titrimetric or composition analysis | `thermal-elemental-and-composition-analysis.md` |

## Start from the claim

Record the entity or sample, batch, physical state, preparation history, and the
exact claim to be supported. Separate these questions:

1. What species or phase is present?
2. How much is present?
3. Is the sample homogeneous and representative?
4. Does the evidence establish connectivity, stereochemistry, composition,
   purity, phase, surface state, or only compatibility with a proposal?

No single technique is universally sufficient. Prefer orthogonal evidence whose
failure modes are different.

## Method-specific reporting minimums

| Method | Preserve | Do not overclaim |
|---|---|---|
| NMR | nucleus, field strength, solvent, temperature, reference, concentration when relevant, assignments, integration, multiplicity/coupling, acquisition/processing details for quantitative work | A plausible 1D spectrum alone does not resolve every regioisomer, stereoisomer, exchange process, or impurity |
| MS/HRMS | ionization, polarity, adduct/charge, calculated and found m/z, isotope pattern, resolving basis, principal fragments when used | Accurate mass establishes composition more readily than full connectivity or purity |
| IR/Raman | sampling mode, preparation, range, resolution, background/corrections, diagnostic bands | A matching band is usually supportive, not unique identification |
| UV–Vis/fluorescence | solvent, concentration, path length, temperature, excitation/emission settings, slit widths, correction, quantum-yield standard or absolute method | Intensity changes require controls for concentration, inner-filter effects, scattering, and photodegradation |
| Chromatography | column, mobile phases, gradient/isocratic program, flow, temperature, detector, injection, retention time, integration and response basis | One peak at one wavelength is not universal proof of identity or purity |
| Single-crystal diffraction | temperature, radiation, structure factors/CIF, refinement model, disorder/occupancy treatment, key quality indicators, absolute-structure basis when claimed | One crystal need not represent the bulk sample |
| Powder diffraction | geometry/radiation, range and step, sample preparation, background, phase references, refinement model and fit indicators | Peak matching alone may miss amorphous content, minor phases, texture, or non-unique assignments |
| XPS/XAS/electron spectroscopy | sample history, environment, calibration/reference, fitting constraints, background and sensitivity factors, probing depth | Surface-sensitive composition is not automatically bulk composition; fitted components are model-dependent |
| ICP/elemental analysis | digestion/preparation, calibration, blanks, reference materials, dilution, basis, recovery and uncertainty | Agreement with theory does not by itself establish molecular structure |
| Thermal analysis | sample mass, pan, atmosphere/flow, heating/cooling rate, cycles, baseline and onset definition | A thermal event is not automatically a unique chemical transformation |
| Microscopy | preparation, instrument/settings, number of fields/particles, selection rule, segmentation/statistics | A representative-looking image is not a population measurement |

## Orthogonality gate

For each structural conclusion, create a compact matrix:

```text
claim | method | observation | alternative explanation | control/orthogonal test
support level | sample/batch | source anchor
```

Use support levels:

- **Confirmed within scope:** orthogonal evidence excludes material alternatives.
- **Strongly supported:** evidence converges, with stated residual ambiguity.
- **Consistent with:** observations fit the proposal but meaningful alternatives remain.
- **Unresolved:** data are insufficient, conflicting, or not sample-matched.

When spectra, chromatograms, images, or refinement files are unavailable, state
that only reported values—not the underlying data—were checked.
