---
name: scipy-fit-descriptor-selectivity-correlations
description: Fit and inspect linear selectivity free-energy relationships with SciPy when supplied labeled data pair molecular descriptors or calculated free-energy differences with experimental differences.
---

# Linear selectivity free-energy fits

Use ordinary linear least squares with `scipy.stats.linregress` to obtain a slope, intercept, correlation, coefficient uncertainties and labeled residuals from one paired dataset.

## Prepare the analysis

Use **SciPy 1.18.1 with Python 3.12 or newer** in a compatible environment with NumPy available. Obtain the selected release from [official PyPI](https://pypi.org/project/scipy/1.18.1/); consult [SciPy installation guidance](https://scipy.org/install/) for environment setup. This is the selected analysis implementation; no author-supplied fitting software is required.

Choose a mode and fix the axis definitions before fitting:

| Mode | Predictor `x` | Response `y` | Meaning |
| --- | --- | --- | --- |
| Descriptor | One supplied molecular descriptor, e.g. Hammett sigma-p | Experimental selectivity free-energy difference | Association of descriptor with selectivity |
| Calculated comparison | Calculated selectivity free-energy difference | Experimental selectivity free-energy difference | Linear calibration of calculation against experiment |

For a comparison in the opposite orientation, exchange the columns and their names explicitly. Least squares minimizes residuals in `y`; reversing axes generally changes the fitted relationship.

Supply one row per matched observation: `id`, numeric `x`, numeric `y`. Match by chemical identity and conditions before constructing arrays; never sort the two columns separately. Within each column use one unit. For calculated comparison, convert both columns to the same energy unit and sign convention. Declare the ordered difference, such as `G(TS-S) - G(TS-R)`, and retain it throughout; do not substitute absolute values. For descriptor mode, give descriptor definition, substitution position and units (dimensionless when appropriate).

Descriptor acquisition, energy calculations and conversion from ee to free-energy differences are external preparation. Obtain those values with their temperature, provenance and sign convention established before using this skill. Do not infer the sign from the favored product alone or combine incompatible experimental conditions without a justified analysis design.

The workflow below is an unweighted, single-predictor fit with a free intercept. It does not incorporate supplied measurement errors or errors in both axes. If those are central to the requested inference, this fit alone does not fulfill that inference.

## Fit and retain the outputs

This complete adaptable example uses synthetic descriptor data, not study measurements. Replace `rows`, mode, names, units, sign definition and output directory together. For calculated comparison, supply calculated differences as `x`, update its name/unit and leave the common fitting core unchanged. Run in the analysis working directory; relative outputs go under `linear-fit/`.

Missing or nonfinite values fail by default. Set `missing_policy` to `omit` only after choosing complete-pair exclusion, and retain the excluded IDs in the report. Three retained pairs are required here to report uncertainty with positive residual degrees of freedom; a two-point line cannot provide that inference.

```python
import csv
import json
from pathlib import Path
import numpy as np
from scipy.stats import linregress

mode = "descriptor"  # or "calculated_comparison"
x_name, x_unit = "Hammett sigma-p", "dimensionless"
y_name, y_unit = "experimental selectivity difference", "kcal/mol"
sign_definition = "G(TS-S) - G(TS-R)"
rows = [("A", -0.30, -0.45), ("B", -0.10, -0.66),
        ("C", 0.00, -0.72), ("D", 0.20, -1.04),
        ("E", 0.50, -1.18)]
missing_policy = "raise"  # change to "omit" for deliberate pair exclusion
out_dir = Path("linear-fit")

if missing_policy not in {"raise", "omit"}:
    raise ValueError("Choose raise or omit")
labels = np.asarray([row[0] for row in rows], dtype=str)
x = np.asarray([row[1] for row in rows], dtype=float)
y = np.asarray([row[2] for row in rows], dtype=float)
valid = np.isfinite(x) & np.isfinite(y)
excluded = labels[~valid].tolist()
if excluded and missing_policy == "raise":
    raise ValueError(f"Missing/nonfinite paired observations: {excluded}")
labels, x, y = labels[valid], x[valid], y[valid]
if len(x) < 3:
    raise ValueError("Need at least three complete pairs for fit uncertainty")
if np.all(x == x[0]):
    raise ValueError("Constant predictor: slope cannot be identified")
if np.all(y == y[0]):
    raise ValueError("Constant response: correlation is undefined")

result = linregress(x, y, alternative="two-sided")
fitted = result.intercept + result.slope * x
residual = y - fitted
report = {
    "mode": mode, "n": len(x), "excluded_ids": excluded,
    "missing_policy": missing_policy,
    "x_name": x_name, "x_unit": x_unit,
    "y_name": y_name, "y_unit": y_unit,
    "free_energy_sign": sign_definition,
    "slope": float(result.slope), "intercept": float(result.intercept),
    "r": float(result.rvalue), "r_squared": float(result.rvalue**2),
    "p_value_two_sided": float(result.pvalue),
    "slope_stderr": float(result.stderr),
    "intercept_stderr": float(result.intercept_stderr),
}
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "fit.json").write_text(
    json.dumps(report, indent=2, allow_nan=False), encoding="utf-8")
with (out_dir / "observations.csv").open(
        "w", newline="", encoding="utf-8") as handle:
    writer = csv.writer(handle)
    writer.writerow(["id", "x", "y", "fitted_y", "residual_y_minus_fitted"])
    writer.writerows(zip(labels, x, y, fitted, residual))
print(json.dumps(report, indent=2, allow_nan=False))
```

## Inspect and interpret

Keep the `result` object: five-value tuple unpacking loses access to `intercept_stderr`. Deliver `fit.json` and `observations.csv` with the data provenance and experimental conditions. Slopes and their standard errors have units `y_unit/x_unit`; intercepts, their standard errors, fitted responses and residuals have `y_unit`. Correlation, R-squared and the p-value are dimensionless.

Inspect the labeled residuals against `x` and fitted response for curvature, systematic offsets, changing spread and individual influential observations. Investigate questionable observations against their original records; do not discard them simply to improve R-squared. Report the included sample count, exclusions and observed predictor range. Predictions outside that range require separate justification.

- `rvalue**2` describes linear fit strength for these observations; retain `rvalue` or the slope to show direction. It does not establish a molecular mechanism or out-of-sample predictive accuracy.
- `pvalue` tests the zero-slope null under the selected two-sided alternative. It is not a probability that a mechanism is correct. `stderr` and `intercept_stderr` are coefficient standard errors, not prediction intervals. SciPy specifies residual normality for these standard errors; assess independence and approximately constant residual variance before using ordinary regression inference.
- In calculated comparison mode, strong correlation can coexist with large systematic energy errors. Examine slope relative to 1, intercept relative to 0, and the paired differences `y - x` in the common energy unit. The fitted residual `y - fitted` measures deviation after linear calibration, not raw calculation error. No automatic agreement threshold is implied.

No pairs after exclusion means no fit. Constant predictors do not identify a slope; a constant response has no defined Pearson correlation. These are stopped explicitly above. If SciPy emits warnings or produces nonfinite results, resolve data degeneracy or numerical scale problems before interpreting the fit; the strict JSON output rejects nonfinite statistics. Do not report success from an output directory left by an earlier run.

For API details, consult the [version-pinned linregress source and docstring](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L10787-L10967).
