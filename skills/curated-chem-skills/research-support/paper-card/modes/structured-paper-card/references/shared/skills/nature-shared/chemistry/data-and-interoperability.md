# Chemical Data and Interoperability

Use this module when assembling, exchanging, depositing, or auditing chemistry
data and the links between samples, measurements, calculations, and claims.

## Core records

Assign stable identifiers to:

- chemical entities and formulations;
- samples, batches, fractions, devices, electrodes, and catalysts;
- reactions and processing steps;
- instruments, methods, calibrations, and runs;
- raw files, processed datasets, figures, calculations, and claims.

Maintain provenance edges:

```text
entity → sample/batch → preparation → measurement/calculation
→ processing code and parameters → reported value/figure → claim
```

## Structure representations

- Preserve an original connection table or deposited structure record.
- Use MOL/SDF for connection tables and record format/version.
- Use SMILES or InChI as exchange/search identifiers only with stereochemistry,
  isotope, charge, salt/mixture, tautomer, and protonation limitations stated.
- Do not silently convert a formulation, coordination compound, polymer,
  non-stoichiometric solid, or mixture into a single small-molecule identity.
- Keep contributor/source identifiers and the standardization procedure.

## Domain formats

Prefer an open, documented export alongside original instrument files:

| Data | Preferred exchange object |
|---|---|
| Crystal structure | CIF plus structure factors/refinement inputs when available |
| NMR/IR/Raman/UV–Vis | raw/vendor data plus JCAMP-DX or documented numeric export |
| Mass spectrometry | raw/vendor data plus mzML or community-standard open export |
| Chromatography | raw/vendor data plus time–signal table and integration method |
| Images/microscopy | original image, metadata, calibration, masks/ROIs and analysis settings |
| Computation | inputs, logs/outputs, structures/trajectories, environment and parsing code |
| Tabular results | UTF-8 CSV/TSV with data dictionary, units, missing-value codes and uncertainty fields |

## Integrity and provenance

1. Keep raw data immutable and never overwrite it with processed output.
2. Store checksums, file sizes, creation/acquisition time, software/version, and
   access restrictions in a manifest.
3. Record every transformation, parameter, exclusion, manual edit, and derived
   column in executable code or an audit log.
4. Link figure panels and manuscript values back to source rows/files.
5. Preserve negative and failed runs with status and reason.
6. Separate public, embargoed, restricted, proprietary, and sensitive data; do not
   promise openness that consent, law, license, or safety constraints prohibit.

## Minimal package

```text
README.md
manifest.csv
raw/
processed/
metadata/
code/
figures/
environment/
checksums.sha256
```

The README defines scope, identifiers, directory layout, dependencies, execution
order, expected outputs, licenses, access conditions, and known limitations.
