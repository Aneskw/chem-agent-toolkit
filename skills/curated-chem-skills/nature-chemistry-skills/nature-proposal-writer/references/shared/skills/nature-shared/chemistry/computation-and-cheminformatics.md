# Computational Chemistry and Cheminformatics

Use this module for electronic-structure calculations, molecular simulation,
reaction modeling, property prediction, cheminformatics, and chemical machine
learning.

## System definition

Preserve chemical structure, stereochemistry, isotopes, protonation/tautomeric
state, charge, multiplicity, electronic state, conformer, aggregation, explicit
species, counterions, environment, boundary conditions, and reference state.
Database identifiers are pointers, not substitutes for a checked structure.

## Electronic-structure reporting

Record software and version, method, functional/wavefunction, basis sets or
pseudopotentials, dispersion and relativistic treatment, solvation/environment
model, integration/grid and convergence settings, frozen constraints, starting
structures, conformer search, and thermochemical corrections.

- Verify minima by the expected frequency pattern.
- Verify transition structures by the intended imaginary mode and, when needed,
  intrinsic reaction coordinate or equivalent connectivity evidence.
- State standard-state and concentration/pressure corrections.
- Compare like quantities: electronic energy, enthalpy, free energy, vertical or
  adiabatic excitation, and solution- or gas-phase values are not interchangeable.
- Report sensitivity to plausible conformers, spin states, protonation states, and
  model choices when conclusions depend on small energy differences.

## Molecular simulation

Record force field and parameters, charges, system construction, box/boundary,
solvent/ions, ensemble, thermostat/barostat, timestep, constraints, cutoffs,
long-range treatment, equilibration criteria, production length, replicas,
sampling method, convergence diagnostics, and uncertainty.

Time-series length alone is not convergence. Inspect independent replicas,
autocorrelation/effective sample size, state transitions, and initialization
sensitivity.

## Chemical machine learning

1. Define structures, labels, assay conditions, units, censoring, duplicates, and
   provenance before featurization.
2. Prevent leakage from duplicates, salts, stereoisomers, scaffolds, time, batches,
   plates, or near-neighbor measurements.
3. Match the split to the intended use: random, scaffold, temporal, group, or
   external.
4. Report baselines, hyperparameter-selection boundary, repeated evaluation,
   uncertainty/calibration, class imbalance, applicability domain, and failure
   analysis.
5. Keep a truly untouched external or prospective set when making generalization
   claims.
6. Do not claim physical mechanism from feature importance or correlation alone.

## Structure and data handling

Preserve the original record plus a documented standardized representation.
Specify handling of salts, mixtures, aromaticity, stereochemistry, tautomers,
protonation, isotopes, and disconnected fragments. Use canonical identifiers for
deduplication only with the standardization policy recorded.

## Reproducibility package

Include input structures/files, parameters, environment and dependency versions,
random seeds, executable workflow, raw outputs, parsing scripts, failed jobs,
checksums, and a machine-readable results table linked to every calculation.
