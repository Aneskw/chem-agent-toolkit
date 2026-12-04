---
name: scipy-check-catalyst-product-ee-linearity
description: Analyze paired catalyst and product enantiomeric excess measurements with SciPy to assess linearity
  in a nonlinear-effect experiment, returning a freely fitted line, uncertainty and residuals.
---

# Catalyst ee to product ee regression

Use a straight-line least-squares fit to describe paired measurements made under a consistent reaction protocol. The key choices are to use measured catalyst ee, keep its pairing with product ee, and fit an intercept. This workflow assesses the observed trend; it neither fits a nonlinear mechanistic model nor establishes the absence of nonlinear behavior.

## Environment and measurements

Use **SciPy 1.18.1 with Python >=3.12** and its compatible NumPy dependency (`numpy>=2.0.0,<2.8`). Follow the [official SciPy setup instructions](https://scipy.org/install/) to prepare an environment with `scipy==1.18.1`. No plotting library is required for the example. The [tagged linregress documentation and implementation](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py) defines the interface used here.

Supply one-dimensional, equal-length arrays and corresponding sample identifiers:

- `catalyst_ee`: measured catalyst ee, using a fixed reference enantiomer.
- `product_ee`: measured product ee for the corresponding reaction, using a fixed product reference enantiomer.
- `sample_id`: identifiers preserving the measurement pairing and provenance.

Use the same scale in both arrays: signed percent ee in [-100, 100], or signed fractional ee in [-1, 1]. Retain signs; do not take absolute values or independently sort either array. Record the scale, reference enantiomers, reaction protocol and source of catalyst measurements with the results. Catalyst mixing, chromatographic integration, enantiomer assignment and measurement of actual catalyst ee are external experimental preparation. Nominal mixing ee is not a substitute for measured catalyst ee.

## Fit and save labeled results

Prepare UTF-8 CSV columns `sample_id,catalyst_ee,product_ee`, with one unique identifier per paired observation. Readings from one experimental unit need their corresponding upstream aggregation/analysis design. Do not sort columns independently.

```sh
python <skill-dir>/scripts/fit_ee.py measured-ee.csv --scale percent --confidence 0.95 --output ee-fit
```

Use `--scale fraction` when both columns are fractions. The script fits a free intercept and saves `summary.json` with coefficients, standard errors, two-sided slope-zero P value, R-squared and t-based coefficient confidence intervals, plus `points.csv` with original pairs, fitted product ee and observed-minus-fitted residuals. It refuses an existing output directory and rejects missing/nonfinite values, repeated identifiers, invalid ee ranges and unidentifiable input. No input rows are silently removed.

An undefined statistic is JSON `null`, identified in `undefined_fields` and the result status; it is not zero or proof of no effect. The saved confidence intervals are regression-model intervals, not total experimental uncertainty. Retain reference-enantiomer identities and the measurement protocol alongside these outputs.

## Read the fit and residuals

Report the fitted equation, sample count, measured catalyst-ee range, R-squared and both standard errors. Access the result by attributes: five-value tuple unpacking loses `intercept_stderr`. The intercept, its standard error, fitted values and residuals use the declared ee scale; the slope is dimensionless when both axes use the same scale.

Inspect measured product ee and fitted values against catalyst ee, then inspect residuals against catalyst ee (the returned table is sufficient to start; a scatter plot can help). Residual means measured minus fitted product ee. Curvature, a systematic sign pattern, or isolated large residuals calls for checking pairing, preparation and adequacy of the straight line. Do not remove points simply to improve the fit. A high R-squared and small residuals describe agreement over the sampled range; they do not identify a unique catalytic mechanism or rule out nonlinear effects elsewhere. Retain the fitted intercept rather than imposing a line through zero.

`p_slope_zero` tests the null hypothesis of zero slope, with a two-sided alternative by default. It is **not a test of linearity**. The standard errors assume residual normality in the documented regression model; they do not incorporate measurement uncertainty in catalyst ee or supply a replicate-based lack-of-fit test. If uncertainty or replicates are absent, keep the conclusion descriptive and do not infer experimental precision from R-squared.

Identical catalyst ee cannot identify a slope; fewer than three pairs provide no positive residual degrees of freedom for the stated uncertainty summary. Resolve missing/nonfinite pairs explicitly rather than silently deleting one array's entries. Constant product ee can yield undefined correlation and inferential statistics in this version: report that degeneracy, retaining any finite fitted values and residuals, instead of treating a NaN R-squared as evidence for or against linearity. Flag any other nonfinite fit statistics for investigation. Avoid extrapolating beyond measured catalyst compositions.
