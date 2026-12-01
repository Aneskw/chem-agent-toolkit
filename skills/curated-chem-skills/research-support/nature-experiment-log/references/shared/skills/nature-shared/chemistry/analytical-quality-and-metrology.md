# Analytical Quality and Metrology

Use this module when a chemical conclusion depends on sampling, calibration,
quantification, method validation, quality control, or measurement uncertainty.
For a complete validation plan, calibration-model audit, detection-capability
study, uncertainty budget, decision rule, or transfer protocol, also load
`validation-calibration-and-uncertainty.md`.

## Define the measurement

Before interpreting a number, record:

```text
measurand | matrix | sampling unit | sample preparation | method
calibration model | result and unit | uncertainty/coverage | decision rule
```

The measurand must specify chemical form, matrix, basis (wet/dry, mass/volume,
total/dissolved, free/bound), and conditions when these affect the result.

## Measurement chain

1. **Sampling:** population, plan, increments, preservation, transport, hold time,
   homogenization, subsampling, and traceability.
2. **Preparation:** extraction/digestion, recovery, dilution, derivatization,
   contamination and loss controls.
3. **Calibration:** standards and traceability, blank, range, number and placement
   of levels, replicates, response model, weighting, residuals, and back-calculated
   performance.
4. **Selectivity:** interferents, resolution, confirmation ions/transitions,
   spectral overlap, carryover, and matrix effects.
5. **Performance:** trueness/bias, recovery, repeatability, intermediate precision,
   reproducibility where relevant, range, robustness, and stability.
6. **Sensitivity:** define the exact LOD/LOQ procedure and decision meaning; never
   report a bare multiple of noise without the calculation and validation context.
7. **Uncertainty:** include sampling when material, calibration, precision,
   recovery/bias, reference values, preparation, instrument drift, and model terms.
8. **Ongoing QC:** blanks, duplicates, spikes, reference materials, check standards,
   control charts, acceptance rules, and out-of-control actions.

## Validation logic

- Use **validation** to establish fitness for an intended purpose and matrix.
- Use **verification** to show that a laboratory can meet an established method's
  performance under its own conditions.
- Do not transplant performance claims across matrices, instruments, ranges, or
  laboratories without evidence.
- Report both statistical performance and practical decision consequences near
  specifications or regulatory thresholds.

## Replication and uncertainty

Distinguish technical injections, preparation replicates, sample replicates,
batches, and independent experiments. State what `n` counts. Give an uncertainty
or interval with its construction, coverage factor or confidence level, and
included components.

## Audit output

```text
Fitness-for-purpose decision:
Sampling representativeness:
Calibration/selectivity:
Precision/trueness:
LOD/LOQ definition:
Uncertainty and traceability:
QC status:
Unresolved matrix or decision risk:
```
