---
name: scipy-analyze-reaction-kinetics
description: 'Analyze calibrated reaction time courses or prepared rate series with SciPy: fit depletion, extract
  initial rates, compare isotope effects, and distinguish log-log apparent orders from raw concentration-rate slopes.'
---

# Reaction kinetics with SciPy

Choose the analysis from the data and scientific question. Calibration, experimental-unit definitions, units, kinetic-model justification and selection of valid time windows are supplied preparation. Never infer an elementary mechanism solely from a successful fit.

| Available data and goal | Read |
| --- | --- |
| Calibrated concentration-time traces; apparent depletion timescales, concentration/inhibition comparisons, constant-catalyst time normalization or matched H/D curves | [Time-course analysis](references/time-course.md), then its linked mode only when needed |
| Short low-conversion concentration-time windows; initial slopes and H/D initial-rate comparisons | [Initial-rate extraction](references/initial-rates.md) |
| Prepared positive rates versus one independently varied concentration/pressure; estimate a power-law exponent | [Prepared rate series: order mode](references/prepared-rate-series.md) |
| Prepared rate versus concentration or catalyst loading; test a raw-scale affine/proportional trend | [Prepared rate series: linear mode](references/prepared-rate-series.md) |

Use Python >=3.12 and SciPy 1.18.1 with its compatible NumPy dependency; follow [SciPy installation](https://scipy.org/install/). Use the bundled `scripts/fit_rate_series.py` for prepared rate tables; the selected reference supplies its complete CSV/CLI contract. Time-course and initial-rate extraction have different input models and retain their own examples. Use the same environment throughout an analysis.

## Preserve the measurement model

- Keep paired arrays/rows and identifiers together. Use actual time values and consistent units, and retain the original time zero unless the selected model explicitly reparameterizes it.
- A log-log slope is a dimensionless apparent order over the supplied range. A raw rate/concentration slope has rate-unit per concentration-unit; it is **not** the reaction order. Logging changes the error model.
- Fit an intercept unless the scientific protocol independently constrains it. Constant/nonvarying factors cannot identify a slope. Do not insert small positive values for zero, missing or censored rates to enable logarithms.
- When fitting depletion, distinguish fixed-zero and fitted baselines and the meaning of the amplitude after shifting time. A fitted positive timescale is an apparent model parameter, not automatic evidence of first-order mechanism.
- Independent experiments, repeated reads and multiple sampled times are different replication levels. Preserve them in uncertainty and isotope-effect comparisons.

## Deliver the analysis

Return the chosen model and input transformation, source identifiers, fitted coefficients with units, uncertainty convention, fitted values/residuals and any exclusions. Save outputs under distinct names for different series/models. An error or undefined statistic is not zero dependence. Inspect residual structure and parameter identifiability before interpretation; fit statistics do not include all calibration, x-variable or model-selection uncertainty.

All references are alternative entry routes within the same analysis task. Read the route appropriate to supplied data; do not refit every model merely because it is documented.
