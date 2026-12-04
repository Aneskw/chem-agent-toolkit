# Mass Spectrometry and Separations

Use this module for GC, LC, IC, SEC/GPC, CE, MS, tandem MS, ion mobility, and
hyphenated-method identity, impurity, purity, and quantification claims.
For user data intake, automated trace processing, peak tables, calibration/QC,
comparisons, and figures, also load `chromatography-analysis-workflow.md`.

## Sample and system record

Preserve sample/batch, preparation, dilution, filtration/extraction, vial history,
injection order, blanks, pooled QC, standards, column/capillary, mobile phases,
additives, gradient/program, flow/pressure, temperature, injection, detector,
autosampler conditions, carryover checks, acquisition method, raw files, and
processing/integration version.

## Separation evidence

- Report retention time with method and tolerance, not as a free-standing identity.
- Preserve void/dead time, retention factor when used, selectivity, resolution,
  peak width/asymmetry, efficiency, and system-suitability acceptance criteria.
- Test co-elution using orthogonal detection, altered selectivity, peak-purity
  evidence, fraction analysis, or an authentic standard as appropriate.
- For SEC/GPC, state calibration chemistry, detector(s), solvent, temperature,
  concentration, dn/dc or response assumptions, and whether molar masses are
  relative or absolute.
- For chiral separations, state stationary phase, enantiomer assignment basis,
  resolution, detector response assumptions, and racemization controls.

One integrated peak is not universal purity evidence: non-eluting, non-absorbing,
co-eluting, volatile, involatile, ionic, oligomeric, or detector-insensitive
components may be missed.

## Mass-spectrometric identity

Record instrument/analyzer, inlet, ionization, polarity, resolving power
definition, calibration/lock mass, scan range/rate, source conditions, precursor
isolation, collision method/energy, charge, adduct, isotope pattern, calculated
and observed m/z, mass-error convention, and processing/library versions.

Build identity evidence cumulatively:

1. precursor composition and isotope pattern;
2. chemically interpretable fragments with alternatives considered;
3. MS/MS match acquired under comparable conditions;
4. retention and spectrum match to an authentic standard in the same method;
5. orthogonal structure evidence.

Control in-source fragments, adduct clusters, dimers, background ions, carryover,
isobaric/isomeric species, source-induced redox or exchange, and deconvolution
artifacts. Accurate mass alone does not establish connectivity or purity.

For ion mobility, report gas, pressure/temperature, field regime, calibration,
arrival-time processing, CCS convention and uncertainty. A library CCS match is
supportive only within compatible calibration and measurement conditions.

## Quantification

State analyte, matrix, internal-standard strategy, response basis, calibrator
traceability, number/range of levels, weighting/model, blanks, carryover,
recovery, matrix effect, ion suppression/enhancement, dilution integrity,
stability, replicate hierarchy, LOD/LOQ rule, and uncertainty.

Use isotope dilution only with checked isotopic purity, equilibration, shared
recovery behavior, interference, and correction for natural/isotopic overlap.

## Processing and library search

Preserve centroid/profile choice, smoothing, baseline, alignment, peak detection,
deisotoping, deconvolution, integration boundaries, manual edits, search library
and version, match metric, thresholds, decoy/false-discovery strategy where
applicable, and all rejected identifications.

## Audit object

```text
claim | separation evidence | precursor/adduct | fragment evidence
standard/library match | blank/QC | quantification status
unresolved co-elution/isomer/matrix risk | support level
```
