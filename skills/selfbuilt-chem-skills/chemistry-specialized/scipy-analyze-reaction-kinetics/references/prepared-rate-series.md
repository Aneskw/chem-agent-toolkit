# Prepared rate series: choose the regression scale

Start after calibration and initial-rate extraction, using the [main workflow's environment](../SKILL.md). One series varies one factor under otherwise fixed conditions; pressure, concentration and catalyst loading must be labeled with their actual units. Separate conditions into distinct series. This procedure does not infer a rate law from instrument intensities.

## Input and direct execution

Prepare UTF-8 CSV with these columns; the numbers are illustrative:

```csv
sample_id,series,factor,rate
A1,substrate,0.02,0.0011
A2,substrate,0.04,0.0019
A3,substrate,0.08,0.0042
```

Keep replicates as separate observations with distinct identifiers. Series names and sample IDs retain pairing; do not sort the columns independently. Each series requires at least three points and varying factors. The helper rejects missing/nonfinite values and repeated identifiers rather than silently dropping observations.

```sh
python <skill-dir>/scripts/fit_rate_series.py rates.csv --mode order --factor-name substrate --factor-unit mol/L --rate-unit mol/L/s --output order-fit
```

Replace units and factor name for a pressure or loading series. To inspect a raw-scale linear trend, use `--mode linear` and another output directory. `--confidence` defaults to 0.95. Choose the mode from the scientific analysis plan, not the better-looking R-squared.

## Distinguish the models

| Mode | Fitted equation | Meaning |
| --- | --- | --- |
| `order` | `ln(rate/r_ref) = intercept + slope*ln(factor/f_ref)` | Slope is a dimensionless apparent power-law order over the supplied range |
| `linear` | `rate = intercept + slope*factor` | Slope is rate-unit per factor-unit; it is not a reaction order |

Order mode requires positive factors and rates. The first observation supplies the saved positive reference values; changing units or fixed references shifts intercept conventions, not the order. Both logarithms use the same sign. No zero replacement, clipping or censored-data fit is performed. Logging changes the residual/error model; the fit does not propagate factor uncertainty or shared reference uncertainty.

Linear mode accepts nonnegative factors and finite measured rates, including negative noisy rates when their measurement model permits them. A nonzero intercept is an affine trend; high R-squared alone does not establish proportionality or first-order kinetics. Loading-based slopes are not automatically s^-1.

## Outputs and interpretation

The helper refuses an existing output directory and leaves the source CSV unchanged. It computes every group before writing:

- `summary.csv`: per-series coefficients, units, n, residual df, standard errors, two-sided slope-zero P value, R-squared and Student-t slope interval.
- `points.csv`: original IDs/factors/rates plus transformed x/y, fitted y and observed-minus-fitted residuals, in original row order.
- `results.json`: the same summaries with software version/model identity; unavailable statistics are null, not zero.

Residual/fitted values are in log-ratio units for order mode and rate units for linear mode. Preserve source conditions, extraction windows and the units record with the files. Constant responses retain a descriptive slope/intercept but leave inferential fields unavailable: rounded identical rates do not establish exact zero uncertainty or exact zero order.

Inspect residuals for curvature, heteroscedasticity and influential observations. Standard errors and intervals are conditional on an adequate ordinary regression error model. A slope-zero P value does not test order one. Neither fit establishes an elementary reaction or a unique mechanism. If a series fails validation, resolve it before rerunning rather than accepting stale outputs.

API definitions: [SciPy linregress](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.linregress.html).
