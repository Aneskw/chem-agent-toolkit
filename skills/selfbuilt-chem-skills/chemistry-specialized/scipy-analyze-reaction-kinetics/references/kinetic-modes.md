# Conditional kinetic comparisons

Use only the section matching the experimental design. Code blocks continue the imports and `fit_profile` definition in SKILL.md; they are templates using declared input objects, not standalone programs. Assemble one `fit_profile` result per eligible run first unless the selected mode bypasses that fit.

## Integrated-rate first-order diagnostic

Use a substrate-disappearance series where excess reagent makes its concentration effectively constant and other rate-changing effects are negligible over the selected window. The logarithmic model assumes first-order decay toward zero; a material offset in the common fit is a reason to reconsider this model, not to insert an arbitrary offset correction.

Use the fit's retained raw observations (or equivalently windowed raw arrays); its fitted concentrations are not the regression's observations. Supply the reaction's `C0_M` separately.

```python
# Inputs: fit from the common example; C0_M from calibration/run metadata.
def first_order_diagnostic(fit, C0_M):
    t, C = fit["t_s"], fit["C_M"]
    if not np.isfinite(C0_M) or C0_M <= 0 or np.any(C <= 0):
        raise ValueError("log(C/C0) needs strictly positive concentrations")
    y = np.log(C / C0_M)
    reg = linregress(t, y)
    predicted_log = reg.intercept + reg.slope * t
    return dict(
        k_app_s_inv=-reg.slope, slope_sd=reg.stderr,
        intercept=reg.intercept, R2=reg.rvalue**2,
        t_s=t, log_ratio=y, predicted_log=predicted_log,
        log_residual=y - predicted_log)
```

Plot logarithmic observations and residuals against time. Minus the slope is the apparent first-order constant; it should be positive for disappearance. Do not force the intercept to zero if mixing/time origin or initial concentration is uncertain. Report the intercept. Do not clip zero or negative concentrations to enable logarithms or silently drop them. A high R-squared supports linearity over that window, not a mechanism. Log transformation changes the error model; this regression need not agree with an unweighted concentration-space exponential fit.

## Controlled concentration series and inhibition

Use runs varying one initial concentration with temperature, catalyst, other reagents, acquisition/calibration basis and fitting convention comparable. Fit each profile in its justified window, then align initial concentration and rate by run ID. The retained list must document any failed/excluded runs and the sampled concentration range.

The following inputs are prepared from that aligned list: `initial_M` (the varied species), `kobs_s_inv` (one valid positive rate per run), and run IDs. A helper exposes the same unweighted SciPy regression results for all transformations:

```python
def compare_linear(x, y):
    x, y = np.asarray(x, dtype=np.float64), np.asarray(y, dtype=np.float64)
    if (x.ndim != 1 or y.shape != x.shape or x.size < 3
            or not np.isfinite(x).all() or not np.isfinite(y).all()
            or np.unique(x).size < 3):
        raise ValueError("Need paired finite values at >=3 distinct x values")
    r = linregress(x, y)
    pred = r.intercept + r.slope * x
    return dict(slope=r.slope, slope_sd=r.stderr, intercept=r.intercept,
                R2=r.rvalue**2, x=x, y=y, predicted=pred, residual=y-pred)

def concentration_dependence(initial_M, kobs_s_inv):
    q = np.asarray(initial_M, dtype=np.float64)
    k = np.asarray(kobs_s_inv, dtype=np.float64)
    if np.any(q <= 0) or np.any(k <= 0):
        raise ValueError("Logarithms require positive initial concentrations and rates")
    return compare_linear(np.log(q), np.log(k))

def product_inhibition_comparisons(product_initial_M, kobs_s_inv):
    p = np.asarray(product_initial_M, dtype=np.float64)
    if not np.isfinite(p).all() or np.any(p <= 0):
        raise ValueError("Reciprocal comparisons require positive added product")
    return dict(
        inverse_first=compare_linear(1.0/p, kobs_s_inv),
        inverse_half=compare_linear(1.0/np.sqrt(p), kobs_s_inv))
```

For example, given `series` dictionaries containing `id`, `time_s`, `concentration_M`, `window_s` and `varied_initial_M`, keep the handoff aligned:

```python
fits = [fit_profile(r["time_s"], r["concentration_M"], r["window_s"])
        for r in series]
initial_M = np.asarray([r["varied_initial_M"] for r in series], dtype=np.float64)
rates = np.asarray([f["kobs_s_inv"] for f in fits], dtype=np.float64)
order_result = concentration_dependence(initial_M, rates)
print(order_result["slope"], order_result["slope_sd"], order_result["R2"])
# For an added-product series, use the same aligned rates:
# inhibition = product_inhibition_comparisons(initial_M, rates)
```

For the log-log result, `slope` is the empirical partial order and `slope_sd` its regression standard error. Logs use numerical concentrations in M and rates in s^-1 (equivalently ratios to 1 M and 1 s^-1); report these units and log convention. `linregress` supplies unweighted least squares; its slope SD assumes residual normality and does not propagate the uncertainty of fitted rates or initial concentrations. Avoid presenting it as a full experimental order uncertainty.

For added-product experiments, compare `kobs` against `1/[P]0` and `1/sqrt([P]0)`. Retain a zero-added-product control in the raw report but exclude it explicitly from reciprocal transformations, where it is undefined. Plot transformed observations, predictions and residuals; do not force intercepts to zero. For a varied reagent suspected to inhibit, an inverse-first comparison can likewise be formed with `compare_linear(1.0/q, k)` using the same positive aligned arrays. Relative correlation alone cannot distinguish an inhibition mechanism, especially with few concentrations and uncertain profile fits.

## Constant-catalyst normalized time

Use catalyst concentration constant within each run and varied between runs; other conditions and initial substrate concentrations must be comparable. This is the constant-concentration form `t * [cat]**c`, not an integration procedure for changing catalyst concentrations. Use actual molar catalyst concentration, not a mol-percent number.

Prepare `runs` as a list of dictionaries:
`id`, `time_s`, `concentration_M`, `C0_M`, `catalyst_M`.
Use raw calibrated profiles over documented comparable windows and a shared definition of reaction time zero. `trial_orders` is a supplied finite list of candidate exponents; values such as 0, 0.5, 1 and 1.5 are illustrative, not a mandatory search grid.

```python
def normalized_time_comparisons(runs, trial_orders):
    output = []
    for c in trial_orders:
        c = float(c)
        if not np.isfinite(c):
            raise ValueError("Trial order must be finite")
        for run in runs:
            t = np.asarray(run["time_s"], dtype=np.float64)
            C = np.asarray(run["concentration_M"], dtype=np.float64)
            cat, C0 = float(run["catalyst_M"]), float(run["C0_M"])
            if (t.ndim != 1 or C.shape != t.shape or t.size < 2
                    or not np.isfinite(t).all() or not np.isfinite(C).all()
                    or not np.isfinite([cat, C0]).all() or cat <= 0 or C0 <= 0):
                raise ValueError("Require paired profiles and positive cat/C0")
            idx = np.argsort(t)
            output.append(dict(
                id=run["id"], trial_order=c,
                normalized_time=t[idx] * cat**c,
                concentration_M=C[idx], conversion=1.0-C[idx]/C0))
    return output
```

For each trial order, overlay concentration or substrate conversion versus normalized time across runs. The returned axes have units s M^c and mol/L or dimensionless conversion. Keep concentration and conversion views consistent across runs. Conversion here is fractional disappearance of the measured substrate; it is not automatically product yield. Do not clip values outside [0,1]; investigate calibration, baseline or the supplied C0.

Improved visual superposition over overlapping conversion ranges supports a candidate catalyst order under these conditions. Curves that do not overlap sufficiently, altered initial conditions, changing catalyst abundance or deactivation prevent that inference. Report the trial orders and arrays, and describe overlay behavior; this route supplies no automatic overlay score or unique order estimate. Do not normalize using time shifted to each fit window's first point: preserve the reaction time origin.

## Matched H/D isotope pairs

Match substrate and catalyst concentrations, temperature, solvent, calibration basis and fitting model/window convention. Supply isotope identity, labeling site and run pairing. Sampling grids may differ; no point-by-point division or interpolation is needed. Fit each isotope profile separately and inspect both residual patterns and covariance before taking the ratio.

```python
# H_run/D_run contain time_s, concentration_M, window_s and matched metadata.
H = fit_profile(H_run["time_s"], H_run["concentration_M"], H_run["window_s"])
D = fit_profile(D_run["time_s"], D_run["concentration_M"], D_run["window_s"])
KIE = H["kobs_s_inv"] / D["kobs_s_inv"]
paired_result = dict(H=H, D=D, kH_over_kD=KIE)
```

Pass the corresponding sigma arguments when measurement errors are available, using the same uncertainty convention for the pair. Return both rates, their full fit diagnostics and the dimensionless H/D ratio. A ratio from failed or unidentifiable timescale fits is unresolved. If local covariance is adequate and H/D estimates are independent, optional first-order propagation is
`sd_KIE = KIE * sqrt((sd_kH/kH)**2 + (sd_kD/kD)**2)`.
This excludes shared calibration/systematic errors and is not a confidence interval or replicate-based uncertainty. Report repeats as individual matched pairs before any separately justified pooling. A small isotope effect by itself does not establish which elementary step limits the reaction.
