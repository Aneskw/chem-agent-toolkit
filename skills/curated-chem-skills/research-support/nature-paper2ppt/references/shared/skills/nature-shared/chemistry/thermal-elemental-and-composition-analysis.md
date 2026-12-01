# Thermal, Elemental, and Composition Analysis

Use this module for TGA, DSC/DTA, DMA/TMA, evolved-gas analysis, combustion
analysis, ICP/AAS, XRF, titration, water determination, and composition claims.

## Thermal analysis

Record sample/batch, mass and geometry, pan/crucible and lid, calibration,
atmosphere/purity/flow, temperature program, heating/cooling rate, modulation,
isothermal segments, baseline/reference, purge history, cycles, and data
processing.

- **TGA/DTG:** report mass basis, buoyancy/baseline correction, derivative method,
  onset/step boundaries, residue, repeats, and coupled-gas evidence. A mass loss
  is not a unique species assignment without orthogonal evidence.
- **DSC/DTA:** define onset, peak, midpoint or integral convention; calibration,
  enthalpy basis, thermal history, crystallization, glass transition, cure,
  polymorphism, and irreversible change.
- **DMA/TMA:** preserve mode/geometry, dimensions, preload/strain/stress,
  frequency, temperature program, atmosphere, linearity regime and conditioning.
  State the criterion used for transition temperature.
- For kinetic extraction, test multiple programs/rates, transport limitations,
  model alternatives, residuals, parameter covariance, and predictive validation.

## Elemental and trace analysis

For CHNS/O combustion, ICP-OES/MS, AAS, XRF, ion analysis, or titration, preserve
sample mass/basis, homogenization, digestion/extraction, reagents and vessels,
blanks, calibration, internal standards, spectral/isobaric/matrix interferences,
recovery, dilution, drift, reference materials, replicate preparations, and
uncertainty.

- Report results on explicit wet, dry, ash-free, elemental, oxide, or formula
  bases; provide conversions.
- Demonstrate digestion/extraction completeness and control volatile loss or
  contamination.
- For ICP-MS, document isotope selection, abundance/interference corrections,
  collision/reaction conditions, memory effects, and detection-limit procedure.
- For XRF, distinguish calibrated quantitative analysis from standardless or
  semi-quantitative estimates; account for particle size, heterogeneity,
  absorption/enhancement and fusion/pellet preparation.
- For titration, record reaction stoichiometry, titrant standardization,
  endpoint/detection, blank, side reactions, sample dissolution and uncertainty.

## Water, solvent, and volatile content

For Karl Fischer or loss-on-drying, state whether water or total volatile loss is
measured, method/reagent, drift/blank, extraction, side reactions, temperature,
endpoint, sample handling and basis. Headspace GC, TGA, KF and vacuum drying
answer different questions and should not be treated as interchangeable.

## Composition closure

When claiming formula, loading, substitution, dopant content, ash, residual metal,
or grafting degree:

1. define the expected components and analytical basis;
2. use orthogonal methods with different biases;
3. close mass/element/charge balance where feasible;
4. propagate uncertainty through conversions and difference calculations;
5. test batch and within-batch heterogeneity;
6. report unmeasured or assumed fractions explicitly.

## Audit object

```text
composition claim | sample basis | preparation/recovery
calibration/reference material | interference/blank | orthogonal method
balance closure | uncertainty | unresolved fraction
```
