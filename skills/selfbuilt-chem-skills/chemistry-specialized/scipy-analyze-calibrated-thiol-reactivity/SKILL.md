---
name: scipy-analyze-calibrated-thiol-reactivity
description: Estimate calibrated pseudo-first-order thiol-addition disappearance rates and half-lives from integrated LC-MS tables, or compare supplied comparable rates within substituent series using Hammett regression.
---

# Calibrated thiol kinetics and substituent comparisons

## Select the starting point

Use **time-series mode** below when supplied calibration standards, reaction measurements and matched no-thiol controls have already been integrated. Use **substituent mode** in [Hammett analysis](references/hammett-analysis.md) when positive rate constants and substituent constants are supplied, including reviewed rates from time-series mode. Both routes use the rate-record contract below.

Raw LC-MS peak integration is external preparation. Obtain integrated analyte and internal-standard peak areas, actual elapsed times since reaction initiation, and replicate/batch identities. An injection index is not elapsed time, particularly with alternating reaction and control injections. Establish excess-thiol conditions sufficient for pseudo-first-order interpretation. Disappearance alone does not establish a thiol-specific reaction when no-thiol controls also decay.

## Environment and common contract

Use Python 3.12 or later with **SciPy 1.18.1** and its NumPy dependency. Official acquisition: [SciPy 1.18.1](https://pypi.org/project/scipy/1.18.1/). In the intended analysis environment, setup is `python -m pip install scipy==1.18.1`. No instrument software is called by these examples. API reference: [scipy.stats.linregress](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.linregress.html).

A rate record must retain:

| Field | Meaning |
|---|---|
| `compound`, `series` | Compound identity and chemically comparable series; keep cis/trans series separate |
| `conditions` | Stable identifier linked to solvent, pH/buffer, temperature, thiol identity/concentration and assay protocol |
| `rate_order`, `units` | E.g. `pseudo_first`, `min^-1`; supplied second-order rates instead use `second`, `M^-1 s^-1` |
| `replicate` | Run identity, or `mean` for the arithmetic mean of replicate rates |
| `k`, `n`, `k_sd` | Rate, number of contributing runs, sample SD across runs (blank when unavailable) |
| `status` | Fit/review state or reason a measurement is missing; missing is never zero |

Keep per-run slope errors separately from replicate SD. A pseudo-first-order rate is an observed disappearance rate under the recorded conditions. This skill does not convert it into second-order `kGSH`. Combine rates for substituent analysis only after establishing matching rate order, units, conditions, calibration basis and chemical series. Reduce replicate runs to one compound-level estimate before that fit.

## Time-series inputs

Work in an analysis directory containing these UTF-8 CSVs; generated outputs below go into `results/`. Replace paths/identifiers and measured values with the supplied experiment. These field names are the example interface, not an instrument export format.

* `standards.csv`: `calibration_id,concentration_uM,analyte_area,is_area`.
* `measurements.csv`: `calibration_id,compound,series,conditions,replicate,arm,time_min,analyte_area,is_area`; `arm` is `reaction` or `control`.
* A conditions ledger resolving every `conditions` identifier, and calibration provenance naming the standard analyte, internal standard and response-transfer justification.

Each run/compound must have a matched control. Associate every measurement with its appropriate calibration. Use real elapsed times for each arm. Areas and concentrations must be finite; internal-standard area must be positive. Fit area ratio versus known concentration with a free intercept, then invert that fit. Do not invert a separately fitted concentration-versus-ratio regression. Calibration must bracket the analyzed concentrations; resolve out-of-range values before interpreting a rate. The study used phenacetin and a shared lactam 19a response curve, assuming linear comparable response across analytes. That transfer assumption needs experimental justification in another assay.

The following complete analysis template reads the declared tables, fits each calibration/run, exports point residuals and retains control trends. It uses natural logarithms for kinetics. Three or more observations with distinct predictor values are needed here to inspect residuals and slope uncertainty; this is an analysis prerequisite, not a published fit-acceptance threshold.

```python
import csv
from collections import defaultdict
from pathlib import Path
import numpy as np
from scipy.stats import linregress

out = Path("results")
out.mkdir(exist_ok=True)
def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def write_csv(name, rows):
    if rows:
        with (out / name).open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)

def fit_line(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float)
    if (len(x) < 3 or not np.all(np.isfinite(x))
            or not np.all(np.isfinite(y)) or np.ptp(x) == 0):
        raise ValueError("Need finite paired data and a varying predictor")
    return linregress(x, y)

def area_ratio(row):
    a, s = float(row["analyte_area"]), float(row["is_area"])
    if not np.isfinite(a) or not np.isfinite(s) or a < 0 or s <= 0:
        raise ValueError("Invalid integrated areas")
    return a / s

std = defaultdict(list)
for row in read_csv("standards.csv"):
    std[row["calibration_id"]].append(row)
calibrations, cal_rows = {}, []
for cid, rows in std.items():
    x = np.array([float(r["concentration_uM"]) for r in rows])
    y = np.array([area_ratio(r) for r in rows])
    f = fit_line(x, y)
    if np.any(x < 0) or not np.isfinite(f.slope) or f.slope <= 0:
        raise ValueError(f"Invalid calibration: {cid}")
    calibrations[cid] = (f, x.min(), x.max())
    for xi, yi in zip(x, y):
        cal_rows.append(dict(calibration_id=cid, concentration_uM=xi,
            area_ratio=yi, fitted_ratio=f.intercept + f.slope*xi,
            residual=yi - (f.intercept + f.slope*xi), slope=f.slope,
            intercept=f.intercept, r_squared=f.rvalue**2,
            slope_stderr=f.stderr))

keys = ("calibration_id", "compound", "series", "conditions", "replicate")
groups = defaultdict(dict)
for row in read_csv("measurements.csv"):
    if row["arm"] not in ("reaction", "control"):
        raise ValueError("Unknown arm")
    key = tuple(row[k] for k in keys)
    groups[key].setdefault(row["arm"], []).append(row)
points, run_fits, rates = [], [], []
for key, arms in groups.items():
    if set(arms) != {"reaction", "control"}:
        raise ValueError(f"Missing matched arm: {key}")
    meta = dict(zip(keys, key))
    cal, lo, hi = calibrations[meta["calibration_id"]]
    for arm, rows in arms.items():
        rows = sorted(rows, key=lambda r: float(r["time_min"]))
        t = np.array([float(r["time_min"]) for r in rows])
        c = (np.array([area_ratio(r) for r in rows]) - cal.intercept) / cal.slope
        if (not np.all(np.isfinite(c)) or np.any(c <= 0)
                or np.any(c < lo) or np.any(c > hi)):
            raise ValueError(f"Nonpositive/out-of-range concentration: {key}, {arm}")
        y = np.log(c)
        f = fit_line(t, y)
        for ti, ci, yi in zip(t, c, y):
            points.append(dict(meta, arm=arm, time_min=ti, concentration_uM=ci,
                ln_concentration=yi, fitted_ln=f.intercept+f.slope*ti,
                residual_ln=yi-(f.intercept+f.slope*ti)))
        run_fits.append(dict(meta, arm=arm, n_points=len(t), slope=f.slope,
            intercept=f.intercept, r=f.rvalue, r_squared=f.rvalue**2,
            slope_stderr=f.stderr, pvalue=f.pvalue))
        if arm == "reaction":
            rates.append(dict(compound=meta["compound"], series=meta["series"],
                conditions=meta["conditions"], rate_order="pseudo_first",
                units="min^-1", replicate=meta["replicate"], k=-f.slope,
                n=1, k_sd="", status="pending_review"))
```
Continue in the same Python session to aggregate runs and save outputs. Replicate labels must uniquely identify runs within each compound/conditions combination, including across batches. Aggregate only comparable runs with the same calibration basis; repair labels or split the conditions identifier when needed.

```python
by_compound = defaultdict(list)
for r in rates:
    by_compound[(r["compound"], r["series"], r["conditions"])].append(r)
means = []
for key, rows in by_compound.items():
    if len({r["replicate"] for r in rows}) != len(rows):
        raise ValueError("Replicate identity repeated across calibrations")
    ks = np.array([r["k"] for r in rows])
    mean_k = float(np.mean(ks))
    means.append(dict(compound=key[0], series=key[1], conditions=key[2],
        rate_order="pseudo_first", units="min^-1", replicate="mean",
        k=mean_k, n=len(ks), k_sd=float(np.std(ks, ddof=1)) if len(ks)>1 else "",
        status="pending_review",
        t_half_min=float(np.log(2)/mean_k) if np.all(ks > 0) else ""))
write_csv("calibration.csv", cal_rows)
write_csv("time_points.csv", points)
write_csv("run_fits.csv", run_fits)
write_csv("replicate_rates.csv", rates)
write_csv("mean_rates.csv", means)
```

## Review and deliver

Inspect calibration measured/fitted ratios and residuals, and plot calibrated concentration, ln(concentration) versus time and residuals for both arms of every run. The coefficient of determination alone cannot establish model validity. Retain all observations and explain any scientifically justified time-window selection; do not automatically discard inconvenient points, clip nonpositive concentrations or force the intercept to zero. A constant normalization such as percent remaining changes the log intercept, not the slope.

A positive disappearance rate requires a negative fitted reaction slope. A flat, increasing or curved trace, appreciable no-thiol decay, poor calibration, or a response-transfer problem prevents interpreting the provisional result as a reliable thiol-addition rate. Resolve the cause or report it as unresolved with the measured trends; do not subtract the control slope without a separately justified kinetic model. Do not average away conflicting runs. No universal R-squared or outlier cutoff is established here.

After review, annotate each rate's `status` with `reviewed` or a concrete unresolved/exclusion reason. The exported half-life is provisional until the reaction model and replicate comparability are supported. It is `ln(2)/mean(k)` in minutes, not the mean of replicate half-lives. `k_sd` describes between-run variation; `slope_stderr` is conditional OLS uncertainty in log space, assuming residual normality. Neither includes calibration-transfer uncertainty or establishes a full uncertainty budget for half-life. One run provides no between-run SD.

Deliver the conditions/calibration ledger, calibration and point diagnostics, per-run rates, mean rates/half-lives and a brief interpretation of reaction versus control behavior. For substituent comparisons, use the reviewed mean-rate file, add supplied constants, and follow the linked reference. Preserve missing or unresolved measurements in the report; never manufacture a rate to fill a Hammett series.