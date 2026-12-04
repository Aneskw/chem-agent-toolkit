---
name: numpy-analyze-uv-vis-spectral-rank
description: Diagnose the effective rank of prepared time-resolved UV–vis absorbance matrices with NumPy, and optionally reconstruct a signal subspace when noise evidence justifies a retained rank.
---

# UV–vis spectral rank and signal reconstruction

Use singular-value decomposition (SVD) to inspect independent absorbing contributions across a measured spectral series. Run diagnostics first; reconstruct only after a retained rank is justified. This workflow assumes the prepared absorbance matrix approximately follows the Lambert–Beer model.

## Environment and prepared inputs

Use **NumPy 2.5.5 with Python 3.12–3.14**. Obtain NumPy through its [official installation instructions](https://numpy.org/install/); for an existing compatible Python environment:

```shell
python -m pip install numpy==2.5.5
```

Supply numeric `.npy` files and their axis units:

| File in the example | Contents |
| --- | --- |
| `absorbance.npy` | Real, finite, nonempty matrix D of shape (M, N): M time points × N wavelengths; absorbance values, not transmittance |
| `time.npy` | Length-M vector in the same row order as D; retain its supplied time unit |
| `wavelength.npy` | Length-N common wavelength vector in the same column order as D; retain its supplied wavelength unit |

Names and paths are replaceable. Instrument export, conversion to absorbance, wavelength alignment and baseline treatment are external preparation. Record that preparation and the units with the results. Missing entries must be resolved before this workflow; it supplies no imputation method.

Keep D uncentered and unscaled for this analysis. Centering or normalizing spectra changes the matrix whose rank is interpreted. Do not silently apply either operation.

## Compute and inspect the spectrum

Run this example in a Python session from the input directory, or replace the paths. Choose an unused output directory. Inputs are read without modification.

```python
from pathlib import Path
import numpy as np

D = np.load("absorbance.npy", allow_pickle=False)
time = np.load("time.npy", allow_pickle=False)
wavelength = np.load("wavelength.npy", allow_pickle=False)

if D.ndim != 2 or 0 in D.shape or D.dtype.kind not in "fiu":
    raise ValueError("D must be a nonempty real numeric 2D matrix")
if not np.isfinite(D).all():
    raise ValueError("D contains missing or nonfinite values")
M, N = D.shape
if time.shape != (M,) or wavelength.shape != (N,):
    raise ValueError("Axis lengths must match D")

U, s, Vh = np.linalg.svd(D, full_matrices=False)
out = Path("rank-analysis")  # replace with an unused output path
out.mkdir(parents=True, exist_ok=False)
np.save(str(out / "singular_values.npy"), s)
np.save(str(out / "time.npy"), time)
np.save(str(out / "wavelength.npy"), wavelength)

for component, value in enumerate(s, start=1):
    print(component, value)
```

For K = min(M, N), the factors have shapes U=(M, K), s=(K,), Vh=(K, N). Singular values are sorted largest first. Inspect their separation from noise; a plot against component number can help. Component numbers displayed above start at 1, while Python slices start at 0.

A noise criterion must apply to these singular values and this matrix preparation. An absorbance noise standard deviation is not automatically a singular-value cutoff. Do not substitute a floating-point matrix-rank tolerance for experimental noise evidence. If significant values cannot be separated from perturbations, report the singular spectrum and an **inconclusive retained rank**.

## Reconstruct when a rank is justified

In the same session, define the following function and call `reconstruct_and_save(r)` with the justified integer rank. The function uses the existing D, U, s, Vh and output directory; no new fitting or preprocessing occurs.

```python
def reconstruct_and_save(r):
    if type(r) is not int or not 0 <= r <= s.size:
        raise ValueError("r must be an integer from 0 through min(M, N)")
    reconstructed = (U[:, :r] * s[:r]) @ Vh[:r, :]
    residual = D - reconstructed
    np.save(str(out / "reconstructed.npy"), reconstructed)
    np.save(str(out / "residual.npy"), residual)
    return reconstructed, residual
```

Both arrays have D's shape, axis order and absorbance units. Repeated calls overwrite the two reconstruction files. Reload any saved array with `np.load(path, allow_pickle=False)`.

Alongside the arrays, report the selected r, supporting noise criterion/evidence, matrix preparation and axis units. If no rank is justified, retain only the diagnostic outputs and explicitly leave reconstruction unselected.

## Interpret the result

Under the model assumptions, significant singular values indicate linearly independent absorbing contributions. Rank does not uniquely count or identify chemical species: dependent contributions can remain unresolved, and instrumental or preparation effects can contribute structure. U and Vh are orthogonal factors, not uniquely determined concentration profiles or pure-species spectra.

The reconstructed matrix is a truncated signal approximation, not newly measured data. Inspect the residual across both time and wavelength for structured information discarded by the selected rank; a small residual alone does not establish a chemically correct rank.

A zero retained rank produces a zero reconstruction and residual D. It expresses no retained signal under the chosen criterion, not proof that no species are present. Retaining all K components reproduces D up to numerical precision and does not demonstrate noise removal.

If NumPy raises `LinAlgError`, SVD did not converge and no rank conclusion follows. A file-read or object-array loading error requires correcting the declared input rather than enabling pickle loading.

For interface details, consult [NumPy's version-2.5 SVD documentation](https://numpy.org/doc/2.5/reference/generated/numpy.linalg.svd.html) and [array loading documentation](https://numpy.org/doc/2.5/reference/generated/numpy.load.html).
