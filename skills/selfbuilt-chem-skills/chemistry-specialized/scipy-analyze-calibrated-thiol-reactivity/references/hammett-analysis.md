# Hammett comparison of supplied rates

Read this reference when supplied rates, rather than chromatographic time series, are the starting point, or after reviewing time-series results. Use the environment and rate-record contract in [SKILL.md](../SKILL.md).

## Prepare one estimate per compound

Create `hammett_rates.csv` in the analysis directory with the common rate fields plus `sigma_p_minus`. Use `replicate=mean` for a compound-level estimate, `status=reviewed` for usable rates and an explicit reason for missing/unresolved rates. Carry `n` and `k_sd` when available. For the time-series handoff, copy `mean_rates.csv`, retain its rate order/units, add the supplied sigma constants by compound and series, and complete review status. Keep conditions and calibration provenance with the file.

The example below expects positive **k**, not log(k). If the source supplies `log_kGSH` in base 10, transform once with `k = 10.0 ** log_kGSH` and retain the source's units. Do not treat a tabulated `kpseudo 1st (x10^-3 min^-1)` coefficient as an unscaled rate: multiply by `1e-3` before recording `min^-1`. These are input-format transformations, not a conversion between rate orders.

For the study-specific route, Table 2 supplies sigma-p-minus constants and log kGSH (M^-1 s^-1). Its N-aryl cis and trans series are separate fits. N-unsubstituted compounds without a para-substituent constant are not invented sigma=0 entries. Missing 23a/23b rates remain missing. For another series, the user must supply the appropriate constants and comparable rates; do not silently substitute sigma-p or pool different scaffolds.

Before fitting, verify comparability within each series. Different conditions, rate orders or units must be harmonized with documented evidence or explicitly analyzed as different groups. The code stratifies by the exact series/conditions/order/units tuple. Each group must have at least three measured compound rates and varying sigma for residual and slope-error diagnostics. There is no automatic scientific fit-acceptance threshold.

## Fit and export

This complete template reads the prepared CSV. It saves the actual points alongside their fitted values, residuals and a sorted line grid for plotting. Missing rates/constants are recorded in `hammett_excluded.csv`; an unresolved nonmissing rate stops the analysis instead of being silently selected. File paths and grid density are replaceable formatting choices.

```python
import csv
from collections import defaultdict
from pathlib import Path
import numpy as np
from scipy.stats import linregress

out = Path("results")
out.mkdir(exist_ok=True)
with open("hammett_rates.csv", newline="", encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))

def save(name, records):
    if records:
        with (out / name).open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(records[0]))
            w.writeheader()
            w.writerows(records)

groups, excluded = defaultdict(list), []
for r in rows:
    if not r["k"].strip() or not r["sigma_p_minus"].strip():
        excluded.append(dict(r, exclusion_reason="missing rate or sigma"))
        continue
    if r["replicate"] != "mean" or r["status"] != "reviewed":
        raise ValueError("Supply reviewed compound-level estimates")
    k, sigma = float(r["k"]), float(r["sigma_p_minus"])
    if not np.isfinite(k) or k <= 0 or not np.isfinite(sigma):
        raise ValueError("Hammett fit needs finite positive k and finite sigma")
    key = tuple(r[n] for n in ("series", "conditions", "rate_order", "units"))
    groups[key].append((r, sigma, k))

fits, points, lines = [], [], []
for key, data in groups.items():
    if len({r["compound"] for r, _, _ in data}) != len(data):
        raise ValueError("Duplicate compound estimate within a group")
    x = np.array([sigma for _, sigma, _ in data])
    y = np.log10([k for _, _, k in data])
    if len(x) < 3 or np.ptp(x) == 0:
        raise ValueError(f"Insufficient series for diagnostics: {key}")
    f = linregress(x, y)
    meta = dict(zip(("series", "conditions", "rate_order", "units"), key))
    fits.append(dict(meta, n=len(x), rho=f.slope, intercept=f.intercept,
        r=f.rvalue, r_squared=f.rvalue**2, rho_stderr=f.stderr,
        intercept_stderr=f.intercept_stderr, pvalue=f.pvalue))
    for (r, sigma, k), yi in zip(data, y):
        pred = f.intercept + f.slope*sigma
        points.append(dict(meta, compound=r["compound"], sigma_p_minus=sigma,
            k=k, log10_k=yi, fitted_log10_k=pred, residual=yi-pred))
    for xi in np.linspace(x.min(), x.max(), 100):
        lines.append(dict(meta, sigma_p_minus=xi,
            fitted_log10_k=f.intercept + f.slope*xi))
save("hammett_fits.csv", fits)
save("hammett_points.csv", points)
save("hammett_lines.csv", lines)
save("hammett_excluded.csv", excluded)
print(f"Fitted {len(fits)} groups; retained {len(excluded)} missing entries")
```

Plot `hammett_points.csv` as measured scatter and overlay the corresponding group from `hammett_lines.csv`; retain separate series labels and label the ordinate `log10(k / [declared unit])`. Also inspect residuals versus sigma and identify every omitted compound/reason. An empty input or all-missing data yields no fitted groups, not evidence of zero substituent effect; fresh output filenames/directories avoid mistaking older files for current results.

The fit is `log10(k) = intercept + rho*sigma_p_minus`, not a natural-log regression and not necessarily a fit through the origin. For a consistent rate unit, rho describes within-series sensitivity to substituent electronics. A positive rho means higher rates with increasing supplied sigma; it does not independently identify a mechanism. Changing the common rate unit shifts the intercept but not rho. Comparing intercepts across mismatched units or conditions is invalid. If a reference rate k0 is introduced, a fit to log10(k/k0) has a different intercept definition; do not mix it with this output.

Report rho, intercept, r, R-squared, slope standard error, sample coverage, excluded measurements and residual behavior. This unweighted OLS reproduces the supported regression form; its standard errors assume residual normality and do not propagate supplied k uncertainties. No mechanistic classification, outlier rejection or minimum R-squared rule is automated. The paper's cis/trans slopes are contextual observations, not acceptance targets for new measurements or fits reconstructed from rounded table values.