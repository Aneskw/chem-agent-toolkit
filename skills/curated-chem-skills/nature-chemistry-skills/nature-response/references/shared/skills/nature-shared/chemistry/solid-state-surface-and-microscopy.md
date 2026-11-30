# Solid-State, Surface, and Microscopy Characterization

Use this module for diffraction/scattering, surface spectroscopy, microscopy,
particle sizing, porosity, and heterogeneous-material structure claims.

## Specimen state

Link specimen to source batch, synthesis, storage, grinding/sieving, mounting,
orientation, environment, activation, hydration, temperature/pressure history,
and pre-/post-operando state. Distinguish bulk, surface, local, average, ex situ,
in situ, and operando information.

## Diffraction and scattering

For powder diffraction, preserve radiation/wavelength, geometry, optics, detector,
calibration standard, specimen preparation, scan range, step/bin, counting time,
rotation, atmosphere/temperature, raw counts, and corrections.

- For phase identification, record database/version, search restrictions, matched
  cards/structures, unmatched peaks, detection limits, preferred orientation,
  fluorescence, peak overlap, and amorphous background.
- For Rietveld refinement, provide structural models, profile/background,
  constraints/restraints, instrument broadening, preferred orientation,
  absorption/microabsorption, refined parameters and correlations, experimental,
  calculated and difference profiles, fit indicators, and uncertainty.
- A low residual does not validate an incorrect or non-unique model.
- Separate phase fraction, crystallite size, microstrain, particle size, and
  domain/coherence length.

For single-crystal diffraction, use the general characterization module and retain
CIF, structure factors, refinement alerts, disorder/occupancy, twinning, absolute
structure basis, and sample-to-bulk caveat.

For SAXS/WAXS, total scattering/PDF, or neutron methods, record q calibration and
range, resolution/smearing, background/empty-cell subtraction, contrast,
multiple-scattering checks, normalization, model, parameter covariance, and
real-space/reciprocal-space limits.

## Surface and local spectroscopy

For XPS/UPS/AES/SIMS, preserve source, analyzer/pass energy, take-off angle,
charge compensation/reference, vacuum, sputtering/cleaning, sensitivity factors,
background and peak shapes, constraints, residuals, damage and depth sensitivity.
Do not turn fitted components into unique oxidation states without standards and
orthogonal chemistry.

For XAS/XANES/EXAFS, record beamline, energy calibration, transmission/fluorescence
mode, self-absorption, reference, normalization, k/R ranges, window/weighting,
model paths, independent-point constraints, fit uncertainty, and radiation damage.
Linear-combination fractions depend on reference completeness.

## Microscopy and microanalysis

For optical, SEM/TEM/STEM, AFM, and coupled EDS/EELS:

- report preparation, support/coating/stain, acceleration/beam/dose, detector,
  working distance or camera length, focus/contrast processing, calibration,
  drift, vacuum/environment, and damage controls;
- predefine field/particle selection and report independent specimens, fields and
  objects separately;
- preserve original images, scale calibration, masks/ROIs, segmentation code,
  thresholds, exclusions, and blinded/manual decisions;
- distinguish a local lattice/fringe or elemental map from bulk phase,
  stoichiometry, dispersion, interface, or population claims.

For SEM image quantification, SEM–EDS, or EBSD, also load
`sem-eds-and-ebsd-analysis.md`.

## Particle size, area, and porosity

State whether the measurand is hydrodynamic diameter, projected size, equivalent
diameter, crystallite size, or pore size. For DLS, report intensity/volume/number
basis, viscosity, refractive index, temperature, concentration, filtering,
multimodality and correlogram quality. For gas sorption, report degassing, gas,
temperature, relative-pressure range, model/fit, consistency criteria, and
micropore/mesopore assumptions.

## Representativeness gate

```text
claim scale | method probing scale/depth | specimens/batches
selection rule | distribution | orthogonal bulk/local check
model dependence | unresolved heterogeneity
```
