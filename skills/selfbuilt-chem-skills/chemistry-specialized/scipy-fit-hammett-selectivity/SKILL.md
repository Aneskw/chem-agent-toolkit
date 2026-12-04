---
name: scipy-fit-hammett-selectivity
description: Fit Hammett substituent/selectivity relationships with SciPy from signed ee, fixed-orientation enantiomer
  ratios, or explicitly prepared diastereomer log ratios, retaining transformations and residuals.
---

# Hammett selectivity regression

Fit the unweighted ordinary least-squares model `log10(S/R) = intercept + slope * sigma`. Use this for a matched substituent series measured under a consistent reaction protocol. Experimental measurement, absolute enantiomer assignment, and selection of the appropriate Hammett constant convention are supplied preparation.

## Environment and input contract

Use **SciPy 1.18.1**, Python **3.12 or later**, and compatible NumPy (**>=2.0.0,<2.8**). In a Python environment, the pinned setup command is:

```sh
python -m pip install "scipy==1.18.1"
```

Pip resolves the NumPy dependency. See the official [SciPy installation instructions](https://scipy.org/install/) for Python/environment setup. No plotting library is required. The [tagged linregress source and docstring](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L10789-L10965) describe the chosen interface.

Supply equal-length, one-dimensional lists of substituent labels, finite numeric constants, and selectivity values in matching order. Retain the constant convention and data provenance. Do not independently sort the lists or mix constant conventions in one fit. At least two observations and two distinct sigma values are needed to identify the line; inferential statistics require positive residual degrees of freedom (`n - 2`).

Choose one representation for the entire input vector:

| `mode` | Values supplied | Transformation to response `y` |
|---|---|---|
| `ee_percent` | Signed ee in percent, strictly between -100 and 100 | `e = values / 100`; `y = log10((1+e)/(1-e))` |
| `ee_fraction` | Signed ee fraction, strictly between -1 and 1 | Same expression with `e = values` |
| `ratio` | Finite positive numerical S/R ratios | `y = log10(values)` |
| `log10_ratio` | Finite log10(S/R) values | Use directly |

Here **`e = (S-R)/(S+R)`**: positive ee means S is in excess. Convert a supplied R/S ratio by reciprocal, or negate a supplied log10(R/S), before using this workflow. Unsigned ee or a major/minor ratio does not identify S/R: obtain the assignment first. Natural logarithms require explicit conversion to base 10 before the `log10_ratio` mode.

Perfect selectivity (ee = +/-100%, zero minor enantiomer, or an infinite log ratio) cannot enter a finite-data fit. Do not clip endpoints, invent a minor peak, or silently omit rows. Resolve the measurement or agree and report any exclusion before fitting. Values stated as detection limits remain bounds, not exact observations for this model.

## Complete adaptable example

The values below are a replaceable example drawn from SI Table S7 of [the study](https://doi.org/10.1038/s41467-025-57381-w); they are rounded published ee values. Replace all three paired lists and the convention for another series. The function supports every input mode in the table and returns data in the original order. Run the complete block in the declared Python environment; it uses no files or special working directory.

```python
import numpy as np
from scipy import stats


def fit_selectivity(labels, sigma, values, mode, sigma_convention):
    labels = list(labels)
    x = np.asarray(sigma, dtype=float)
    v = np.asarray(values, dtype=float)
    if x.ndim != 1 or v.ndim != 1 or len(labels) != x.size or v.size != x.size:
        raise ValueError("Labels, sigma, and values must be paired 1-D vectors")
    if x.size < 2 or not np.all(np.isfinite(x)) or not np.all(np.isfinite(v)):
        raise ValueError("Need at least two observations, all finite")
    if np.unique(x).size < 2:
        raise ValueError("Slope is unidentified with constant sigma")

    if mode in ("ee_percent", "ee_fraction"):
        e = v / 100.0 if mode == "ee_percent" else v
        if np.any(np.abs(e) >= 1):
            raise ValueError("Signed ee fraction must lie strictly inside (-1, 1)")
        y = np.log10((1 + e) / (1 - e))
    elif mode == "ratio":
        if np.any(v <= 0):
            raise ValueError("S/R ratios must be positive")
        y = np.log10(v)
    elif mode == "log10_ratio":
        y = v.copy()
    else:
        raise ValueError("Unknown selectivity mode")
    if not np.all(np.isfinite(y)):
        raise ValueError("Transformed response is not finite")

    result = stats.linregress(x, y)
    fitted = result.intercept + result.slope * x
    residual = y - fitted
    summary = {
        "n": int(x.size), "residual_df": int(x.size - 2),
        "mode": mode, "sigma_convention": sigma_convention,
        "response": "log10(S/R)", "ee_definition": "(S-R)/(S+R)",
        "slope": float(result.slope), "intercept": float(result.intercept),
        "r_squared": float(result.rvalue ** 2),
        "slope_stderr": float(result.stderr),
        "intercept_stderr": float(result.intercept_stderr),
        "pvalue_two_sided_slope_zero": float(result.pvalue),
    }
    rows = [
        {"label": label, "sigma": float(xi), "input_value": float(vi),
         "log10_S_over_R": float(yi), "fitted": float(fi), "residual": float(ri)}
        for label, xi, vi, yi, fi, ri in zip(labels, x, v, y, fitted, residual)
    ]
    return summary, rows


summary, rows = fit_selectivity(
    labels=["OMe", "Me", "H", "F", "Cl", "CF3"],
    sigma=[-0.27, -0.17, 0.0, 0.06, 0.23, 0.54],
    values=[81, 88, 90, 94, 95, 97],
    mode="ee_percent",
    sigma_convention="sigma_p",
)
print(summary)
for row in rows:
    print(row)
```

## Read and hand off the result

Return `summary` together with `rows`, preserving full precision until presentation. `fitted` and `residual` are in log10(S/R) units, with residual defined as observed minus fitted. Report the input mode, ratio orientation, constant convention, observation count, and any agreed exclusions alongside the coefficients. Keep the original input values so transformation choices remain auditable.

A positive slope means S/R increases as the supplied sigma increases; reversing S/R reverses the slope and intercept signs. The intercept is predicted log10(S/R) at sigma = 0. R-squared describes the linear fit on the transformed scale. Inspect labeled residuals for curvature or influential observations before treating one line as a useful description of the series.

`pvalue_two_sided_slope_zero` tests a zero slope using a t-based statistic. The coefficient standard errors assume residual normality; their usual inferential interpretation also relies on independent observations and the ordinary regression error model. This fit does not weight experimental uncertainties or propagate uncertainty in ee or sigma. Transformation makes errors near perfect selectivity especially consequential. Do not present the returned standard errors as total experimental uncertainty.

For two observations the line is descriptive only: residual degrees of freedom are zero and inference is unavailable. For constant transformed response, correlation/R-squared and inferential fields may be NaN even when the fitted constant line is meaningful. Report undefined fields as unavailable; do not substitute zeros or interpret NaN as evidence for a null mechanism. Input-validation errors require correction of the paired data or convention before rerunning.

The fit supports an electronic substituent/selectivity association under the supplied conditions. A small p-value or high R-squared alone does not establish an enantiodetermining step or mechanism. Fitting rounded published ee rather than original measurements or tabulated rounded log ratios need not reproduce the published coefficients exactly.

## Diastereomeric ratios

For a justified anti/syn or other fixed-identity diastereomer series, prepare `y = log10(anti/syn)` explicitly and fit it against matching substituent constants with the same free-intercept regression core. Retain that response name in every result; it is not S/R. Do not transform diastereomer ratios through the signed-ee equation. Major/minor ratios that change identity across the series do not define a common oriented response. Bounds such as `>20:1` require a censored-data analysis or an explicitly reported exclusion, not replacement by 20.

When comparing a published fit, supplied tabulated log ratios can differ from recomputation using rounded ee. Preserve which input representation was used; do not adjust data to force coefficient agreement.
