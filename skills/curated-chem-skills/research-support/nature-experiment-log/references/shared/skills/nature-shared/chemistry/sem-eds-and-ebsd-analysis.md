# SEM, EDS, and EBSD Analysis

Use this module for scanning-electron-microscopy images, morphology/particle
measurements, SEM–EDS spectra or maps, and EBSD orientation/phase analyses.

## Contents

- Define the claim and record specimen/acquisition conditions
- Validate image formation and artifacts
- Quantify morphology and particle populations
- Audit SEM–EDS and EBSD
- Produce a bounded SEM analysis report

## Define the claim before reading the image

Classify the requested conclusion:

```text
topography/morphology | particle or pore dimensions | dispersion/agglomeration
phase or compositional contrast | elemental identity/amount | crystallographic
orientation/grain structure | defect/failure evidence
```

Link every file to sample, batch, preparation, region, detector, acquisition
conditions, processing, and scale calibration. If only a screenshot or manuscript
panel is available, state that raw intensities, metadata, dynamic range, fields,
and processing cannot be audited.

## Specimen and acquisition record

Preserve substrate/stub, mounting adhesive, dispersion or cross-section method,
polishing/etching, drying, coating material/thickness, grounding, vacuum or
environmental mode, stage position/tilt/rotation, accelerating voltage, probe
current or aperture, working distance, spot size, scan/dwell, frame averaging,
pixel dimensions, field width, detector and bias, brightness/contrast/gamma,
image bit depth, and original file.

Choose conditions for the claim:

- **SE:** primarily surface/topographic sensitivity, with edge and detector-
  geometry effects.
- **BSE:** atomic-number, topographic, channeling and orientation contributions;
  brightness is not a unique composition map.
- Lower voltage can reduce interaction volume and charging but may reduce signal
  or alter contrast; higher voltage can sample substrate or buried phases.
- Coating improves charge control but can obscure fine features and contaminate
  EDS interpretation.

## Image-validity gate

Check and report:

- magnification/pixel-size calibration with a suitable reference over the working
  range;
- focus, astigmatism, drift, vibration, scan distortion, line noise, saturation,
  compression and resampling;
- charging, bright edges, shadowing, contamination deposition, hydrocarbon marks,
  beam damage, shrinkage, melting, phase transformation or knock-on change;
- whether claimed features recur after changing voltage, detector geometry,
  magnification, scan direction or a fresh region.

A scale bar embedded before resizing does not guarantee valid pixel calibration.
Do not quantify below a defensible size or sharpness limit.

## Morphology and particle analysis

1. Define the population, sampling frame, independent specimen/batch, field
   selection rule, magnification strata, inclusion/exclusion rules and target
   uncertainty before segmentation.
2. Preserve the original image; perform flat-field/background correction,
   denoising, thresholding, watershed/manual separation and morphological edits
   on copies with every parameter recorded.
3. Save masks, object IDs, rejected objects and overlay QC. Audit touching,
   overlapping, truncated, low-contrast and coating-bridged objects.
4. Report explicit measurands: projected area, equivalent-circle diameter,
   minimum/maximum Feret diameter, aspect ratio, circularity, perimeter, area
   fraction, nearest-neighbour distance, coating thickness or crack width.
5. State number-, area-, or volume-weighting; give distributions, quantiles,
   object/field/specimen counts and hierarchical variability.

Objects inside fields are subsamples, not independent experimental replicates.
Two-dimensional projections/sections do not automatically equal three-dimensional
particle, pore or grain sizes. Agglomerate size, aggregate size and primary
particle size are different measurands.

## SEM–EDS

Preserve detector/model and window, solid angle, take-off angle, working distance,
voltage/current, live/real time, dead time, total counts, energy calibration,
resolution check, spectrum mode, standards, correction model, coating/substrate,
background removal, peak fitting, lines used, maps/ROIs and software/version.

- Match voltage and interaction volume to feature size; an EDS result averages the
  excited volume, which can include substrate, coating and adjacent phases.
- Inspect peak overlaps, escape/sum peaks, pile-up, continuum/background,
  absorption, fluorescence, surface roughness and light-element limitations.
- Treat point spectra, area spectra, line scans and maps as different sampling
  objects. Element maps need adequate counts, drift correction, background/peak
  deconvolution and consistent normalization.
- Call an analysis “quantitative” only with stated mass/amount basis, complete
  element identification, standards or standardless status, matrix correction,
  normalization rule, replicates and uncertainty.
- Do not infer compounds, oxidation states, phases or chemical bonds from EDS
  elemental signals alone.

## EBSD

Record surface preparation, coating, geometry/tilt, voltage/current, working
distance, detector calibration/pattern centre, camera settings, binning,
background correction, step size, phases/structure files, indexing algorithm,
quality/confidence thresholds, unindexed fraction and software/version.

Preserve raw patterns when possible. Report every cleanup operation—wild-spike
removal, neighbour extrapolation, grain dilation, confidence filtering—and show
results before and after. Define grain-boundary misorientation, minimum grain
size, phase discrimination, pseudosymmetry handling and edge-grain rules. EBSD
sectional grain size and orientation maps are two-dimensional measurements unless
a justified stereological or serial-section reconstruction is used.

## Required output

```text
SEM question and claim scale:
Sample/batch and preparation:
Acquisition and calibration:
Contrast mechanism and artifacts:
Sampling/segmentation:
Morphology results and weighting:
EDS identity/quantification status:
EBSD indexing/cleanup status:
Representativeness and uncertainty:
Orthogonal evidence and unresolved alternatives:
```
