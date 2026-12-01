# Validation, Calibration, and Measurement Uncertainty

Use this module to design or audit quantitative analytical methods beyond the
compact checks in `analytical-quality-and-metrology.md`.

## Validation plan

Freeze before evaluation:

```text
intended use | analyte/measurand | matrices | range | sample types
decision/use | performance characteristics | experiment design
acceptance criteria | statistics | exclusions | revalidation triggers
```

Fitness for purpose is contextual. A method validated for one matrix, range,
instrument configuration, laboratory, or decision cannot be generalized silently.

## Calibration

- Use traceable calibrators with stated identity, purity/value, uncertainty,
  preparation, storage, expiry and commutability where relevant.
- Cover the working range with independently prepared levels and suitable
  replication; separate calibration and validation/QC materials when possible.
- Select linear/nonlinear model and weighting from measurement behavior,
  residuals, variance structure, lack-of-fit and prediction performance—not
  `R²` alone.
- Preserve blank treatment, transformations, forced intercepts, back-calculated
  residuals, leverage/influence, drift and recalibration rules.
- Do not extrapolate beyond the validated range without a separate justification.

## Performance characteristics

| Characteristic | Minimum evidence |
|---|---|
| Selectivity | Matrix blanks, interferents, co-elution/spectral overlap, carryover and confirmation logic |
| Trueness/bias | Certified/reference value, spike/recovery or comparison method with commutability and uncertainty considered |
| Precision | Repeatability plus relevant day/operator/instrument/batch components; state what `n` counts |
| Working range | Jointly acceptable calibration, bias, precision, uncertainty and sample integrity |
| Robustness | Deliberate variation of influential method factors using a justified design |
| Stability | Stock, processed sample, autosampler, freeze–thaw and storage intervals relevant to use |
| Dilution integrity | Accuracy/precision after dilution with matched matrix and validated factors |

Recovery need not equal trueness, and precision does not establish absence of bias.

## Detection and quantification limits

Define whether the goal is detection capability, critical value, minimum
detectable value, identification threshold, reporting limit, or quantification
with target uncertainty. State blank/low-level populations, alpha/beta risks,
calculation, heteroscedasticity, censoring, matrix, sample mass/volume and
verification. A signal-to-noise multiple without acquisition and decision context
is insufficient.

## Measurement uncertainty

1. Write a measurement model connecting inputs to the reported measurand.
2. Identify sampling, preparation, calibration, reference value, recovery/bias,
   precision, drift, resolution, matrix and model components.
3. Use bottom-up propagation, top-down validation/QC data, or a justified hybrid.
4. Avoid double counting correlated components; include covariance when material.
5. Report standard or expanded uncertainty, coverage factor/distribution and
   approximate coverage probability.
6. Verify that the estimate represents routine conditions and relevant batches.

For results near a specification, state the decision rule, guard band, applicable
uncertainty and false-accept/false-reject implications.

## Transfer and lifecycle

Separate full validation, verification of a standard method, laboratory/method
transfer, partial revalidation and ongoing performance monitoring. Predefine
triggers such as matrix/range change, new instrument or software, altered
preparation, persistent QC shift, reference-material revision, maintenance, or
unexpected interference.

## Validation conclusion

```text
intended use:
validated scope:
met/not-met criteria:
calibration model:
bias and precision:
LOD/LOQ or decision capability:
uncertainty:
QC and revalidation plan:
limitations:
```
