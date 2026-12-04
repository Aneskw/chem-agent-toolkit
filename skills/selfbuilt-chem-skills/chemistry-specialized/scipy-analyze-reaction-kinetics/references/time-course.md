# Concentration-time kinetic analysis

Use an offset-exponential profile fit as the common empirical estimator. Choose the comparison appropriate to the experiment in [kinetic modes](kinetic-modes.md):

| Question and required design | Route |
| --- | --- |
| Apparent rate from a concentration profile | Common fit below |
| First-order diagnostic with other reagents effectively constant through excess | Integrated-rate regression |
| Dependence on one controlled initial concentration, including inhibitor series | Run-level concentration regression |
| Catalyst order from otherwise comparable runs with catalyst constant within each run | Normalized-time comparison |
| Isotope effect from matched H and D experiments | Separate profile fits and rate ratio |

These results describe the selected conditions and window. An exponential fit alone does not assign an elementary reaction order or mechanism.

## Environment and data

Use the environment in [the main workflow](../SKILL.md). This branch uses `curve_fit` and returns paired profile/residual arrays.

Acquisition, spectral integration, concentration calibration, and uncertainty estimates are external preparation. Supply:

- Paired one-dimensional finite arrays `time_s`, `concentration_M` of equal length; seconds from a documented reaction origin and mol/L of an identified species. Sort pairs together. Do not fit spectral intensities as concentrations.
- Run identity, temperature, solvent, initial reagent/product/catalyst concentrations, isotope label, and an explicitly selected inclusive fitting window in seconds.
- Measured or independently supplied initial concentration `C0_M` when using conversion or integrated-rate analysis. The first retained point in a truncated window is not automatically the reaction's initial concentration.
- Optional paired positive concentration standard deviations `sigma_M`. Declare whether these are absolute measurement errors or relative weights. Calibration uncertainty shared across time points is not represented by independent standard deviations.

Choose the window before interpreting the fitted rate. Product buildup, inhibition or induction can make different intervals describe different kinetics. Use the supplied or scientifically justified interval and retain exclusions/reasons; do not adopt an example duration as a default.

## Common profile fit

The model is `C(t) = A * exp(-t/tau) + Cinf`, with `kobs = 1/tau` in s^-1. For numerical conditioning, the implementation below shifts time to the first retained point; `A` therefore refers to that point, while `tau` and `Cinf` retain their meanings. The offset is fitted, not silently subtracted or forced to zero. Do not interpret `tau*log(2)` as the time to halve the total concentration when the offset is nonzero.

This complete adaptable example defines the fit and accesses its outputs. The small input arrays and window are illustrative values to replace with calibrated data and metadata.

```python
import warnings
import numpy as np
from scipy.optimize import curve_fit, OptimizeWarning
from scipy.stats import linregress

def offset_exp(t, A, tau, Cinf):
    return A * np.exp(-t / tau) + Cinf

def fit_profile(time_s, concentration_M, window_s,
                sigma_M=None, absolute_sigma=False):
    t = np.asarray(time_s, dtype=np.float64)
    C = np.asarray(concentration_M, dtype=np.float64)
    if (t.ndim != 1 or C.shape != t.shape or
            not np.all(np.isfinite(t)) or
            not np.all(np.isfinite(C)) or np.any(C < 0)):
        raise ValueError("Require paired finite 1-D time and concentration arrays")
    lo, hi = map(float, window_s)
    if not np.isfinite([lo, hi]).all() or hi <= lo:
        raise ValueError("Specify an increasing finite window in seconds")
    sig = None
    if sigma_M is not None:
        sig = np.asarray(sigma_M, dtype=np.float64)
        if (sig.shape != C.shape or not np.isfinite(sig).all()
                or np.any(sig <= 0)):
            raise ValueError("sigma_M must contain paired positive finite SDs")
    elif absolute_sigma:
        raise ValueError("Absolute uncertainty requires supplied sigma_M")
    order = np.argsort(t)
    t, C = t[order], C[order]
    if sig is not None:
        sig = sig[order]
    keep = (t >= lo) & (t <= hi)
    t, C = t[keep], C[keep]
    if sig is not None:
        sig = sig[keep]
    if t.size <= 3 or np.unique(t).size < 4:
        raise ValueError("Need more observations than three parameters and time coverage")
    x = t - t[0]
    span = float(x[-1])
    amplitude = float(C[0] - C[-1])
    scale_C = float(np.max(np.abs(C)))
    if scale_C == 0 or np.ptp(C) == 0:
        raise ValueError("No observed concentration change to estimate a timescale")
    p0 = [amplitude, span / 2, float(C[-1])]
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always", OptimizeWarning)
        popt, pcov = curve_fit(
            offset_exp, x, C, p0=p0,
            bounds=([-np.inf, 0.0, -np.inf], [np.inf, np.inf, np.inf]),
            method="trf", x_scale=[scale_C, span, scale_C],
            sigma=sig, absolute_sigma=absolute_sigma)
    predicted = offset_exp(x, *popt)
    residual = C - predicted
    tau = float(popt[1])
    covariance_finite = bool(np.isfinite(pcov).all())
    covariance_condition = (float(np.linalg.cond(pcov))
                            if covariance_finite else np.inf)
    sd_tau = (float(np.sqrt(pcov[1, 1]))
              if covariance_finite and pcov[1, 1] >= 0 else np.nan)
    return dict(
        t_s=t, C_M=C, predicted_M=predicted, residual_M=residual,
        time_origin_s=float(t[0]), requested_window_s=(lo, hi),
        popt=popt, pcov=pcov, kobs_s_inv=1.0 / tau,
        kobs_sd_local=sd_tau / tau**2,
        covariance_condition=covariance_condition,
        warnings=[str(w.message) for w in caught],
        absolute_sigma=absolute_sigma)

fit = fit_profile(
    [0, 100, 200, 300, 500, 700, 900, 1200],
    [0.200, 0.180, 0.162, 0.149, 0.125, 0.108, 0.094, 0.082],
    window_s=(0, 1200))
print(fit["kobs_s_inv"], fit["kobs_sd_local"])
# Access paired arrays for concentration/fit and residual/time panels:
profile_columns = np.column_stack(
    (fit["t_s"], fit["C_M"], fit["predicted_M"], fit["residual_M"]))
```

The time and concentration scales set optimizer conditioning, not scientific priors. Positive `tau` is imposed; `A` and `Cinf` remain free. This also permits a growing product profile with negative `A`, but such a timescale represents substrate loss only when the experimental stoichiometry supports that connection. For substrate-disappearance rates prefer the measured substrate profile.

## Assess and deliver the result

Inspect the measured/predicted concentrations and residuals against time. Systematic curvature, drift, changing scatter or strong dependence on reasonable initial guesses/window choices weakens the single-timescale interpretation. A nearly flat profile, little observed decay, or a window too short to constrain the offset can make `A`, `tau`, and `Cinf` poorly identifiable. A finite covariance matrix alone does not resolve this: bounded `trf` uses a pseudoinverse for rank-deficient problems. Report large covariance condition numbers and parameter correlations without inventing a universal acceptance cutoff. Inspect physically implausible offsets or the wrong amplitude sign for the measured species.

`RuntimeError` indicates fit failure; `ValueError` indicates invalid data/options. Preserve these failures with the run ID instead of substituting a zero rate. Retain `OptimizeWarning` messages and nonfinite covariance; withhold uncertainty claims when covariance is unidentifiable. `kobs_sd_local` is only first-order propagation of the local covariance through `1/tau`, conditional on an adequate fit. With default `absolute_sigma=False`, covariance is scaled using residual variance; it is not a calibrated measurement-error estimate. Strongly nonlinear or poorly determined fits invalidate the local SD interpretation.

Deliver a run-level table of model, species, temperature/conditions, requested and actual sampled window, number of points, `A`, `tau`, `Cinf`, `kobs`, uncertainty convention and diagnostics. Retain `pcov` in parameter order `[A, tau, Cinf]`, warnings and the paired profile/residual arrays. Attach the selected mode's transformed arrays and comparison results. Record the fitting choices and empirical limitations alongside estimates; downstream comparisons require comparable models, conditions and windows.
