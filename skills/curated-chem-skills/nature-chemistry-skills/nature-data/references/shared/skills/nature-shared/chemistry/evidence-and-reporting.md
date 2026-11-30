# Chemistry evidence and reporting

## Claim ladder

Label every consequential statement:

1. **Observed:** directly recorded signal, value, image, phase, product, or behavior.
2. **Assigned:** identity, structure, composition, state, or process inferred from specified evidence.
3. **Interpreted:** relationship or explanation supported by multiple observations or analysis.
4. **Mechanistic:** causal sequence supported by discriminating controls, intermediates, kinetics,
   isotopes, operando evidence, computation, or perturbation.
5. **Speculative:** plausible proposal not uniquely established.

Do not silently move upward on this ladder.

## Universal evidence gates

### Chemical identity

- Preserve compound/material labels and map them to names, formulae, structures, and source anchors.
- State which methods support identity; one method is rarely universal.
- Distinguish bulk composition, local structure, surface state, active state, and post-use state.

### Purity and composition

- State the purity claim, method, sample basis, and detection limitations.
- For molecules, consider chromatographic purity plus structural characterization.
- For materials, consider phase purity, elemental composition, spatial heterogeneity, residual
  precursors/solvents, and batch variation.

### Quantity, yield, and selectivity

- Identify numerator, denominator, basis, internal/external standard, response factor, and whether
  the result is isolated, assay, spectroscopic, gravimetric, or inferred.
- Keep conversion, yield, selectivity, productivity, activity, and efficiency distinct.
- For multicomponent systems, check mass or atom balance when the claim depends on it.

### Conditions and controls

- Record temperature, pressure, atmosphere, concentration, solvent/electrolyte, pH when relevant,
  time, mixing/transport, light or potential/current program, geometry, and work-up.
- Match every causal claim to negative, positive, blank, background, matrix, or perturbation controls
  appropriate to the system.

### Replication and uncertainty

- Separate independent synthesis/batch/cell/sample replicates from repeated readings or injections.
- Report summary statistic, dispersion/uncertainty, `n`, exclusion rule, and fitting/model assumptions.
- Do not infer reproducibility from dense technical sampling of one preparation.

### Mechanism

- Distinguish catalyst precursor from resting/active/deactivated states.
- Treat a computed pathway, correlation, trapping result, or ex situ intermediate alone as support,
  not definitive proof.
- Ask what rival mechanism the evidence excludes and what observation would discriminate remaining rivals.

## Direction-specific minimums

| Direction | Minimum reporting objects |
|---|---|
| Molecular synthesis | stoichiometry/equivalents, conditions, work-up/purification, isolated basis, identity, purity, stereochemical assignment, failed or bounded scope where relevant |
| Catalysis | catalyst loading/state, conversion/yield/selectivity basis, time, rate/TOF definition if used, controls, deactivation/reuse evidence, mass balance where feasible |
| Materials/polymer | synthesis and processing history, batch, composition, structure/morphology, distribution not only mean, property protocol, normalization, durability/failure |
| Analytical | sampling, standard/calibration model and range, blanks, selectivity, matrix effect, recovery, precision/accuracy, LOD/LOQ definition, uncertainty |
| Electrochemistry | cell type, electrodes and areas/loadings, reference calibration, electrolyte, compensation, protocol, normalization, replicate cells/electrodes, product quantification, stability |
| Photochemistry | source spectrum/power, geometry/distance, absorbed versus incident basis, temperature, optical path, actinometry or photon basis when efficiency is claimed |
| Computation | starting structures, method/basis/functional/force field, environment, constraints, convergence, sampling, corrections, code/version, uncertainty, experiment comparison |
| Process/environment | feed and sample basis, mass/energy balance, residence time/transport, impurities/by-products, scale, emissions/waste, uncertainty, boundary conditions |

## Manuscript and artifact handoff

Every downstream artifact should preserve:

- entity/compound mapping;
- source anchors and raw-data locations;
- exact conditions and normalization basis;
- claim-ladder level;
- unresolved identity, purity, balance, control, replication, or safety gaps.
