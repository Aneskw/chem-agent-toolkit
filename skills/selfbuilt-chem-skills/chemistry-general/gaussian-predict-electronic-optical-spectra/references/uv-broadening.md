# Optional UV broadening

Read this only when a broadened absorption curve is requested. Use the converged transition energies and oscillator strengths from the reviewed transition table (wavelength in nm and dimensionless oscillator strength), after checking state coverage in [the main workflow](../SKILL.md).

The [Gaussian UV/Visible technical note](https://gaussian.com/uvvisplot/), Equation 5 and the subsequent band-sum prescription, defines this Gaussian-band construction:

```text
v_i = 10^7 / wavelength_i_nm                     [cm^-1]
v   = 10^7 / wavelength_grid_nm                  [cm^-1]

epsilon_i(v) = (1.3062974e8 * f_i / sigma)
               * exp(-((v - v_i) / sigma)^2)

epsilon(v) = sum_i epsilon_i(v)                 [L mol^-1 cm^-1]
```

Here `sigma` is positive and expressed in **cm^-1**. In this equation it is the **half-width at 1/e of the maximum**, despite the note's prose also calling it a standard deviation. The exponent has no factor of two. Its FWHM is `2*sqrt(ln(2))*sigma`; this relation follows directly from the printed equation. A conventional Gaussian standard deviation would instead be `sigma/sqrt(2)`. Do not substitute a width labelled FWHM or a wavelength width directly into this formula.

A spreadsheet is sufficient:

1. Make one row per desired positive wavelength. For example, 200 to 600 nm at 1 nm spacing is a replaceable display grid, not a required scientific range.
2. Set a single declared `sigma` in cm^-1. For example, 3000 cm^-1 is an illustrative width, not an experimentally determined value.
3. For each transition, calculate its band contribution at each grid wavelength with the formula above, then sum across **all** computed states. For spreadsheet functions, the contribution is `1.3062974E8*f_i/sigma*EXP(-((1E7/lambda_nm-1E7/lambda_i_nm)/sigma)^2)`.
4. Export `uv.csv` with `wavelength_nm,epsilon_L_mol_cm` and plot the summed epsilon against wavelength. Use a sufficiently fine grid to resolve the bands; refine if peak positions or heights change materially.

Broaden in wavenumber as defined above, evaluating the result on the desired wavelength grid. Do not replace it with Gaussians of constant width in nm. Keep the amplitude factor: simply normalizing every band to its oscillator strength as a peak height changes this prescription.

Deliver the raw transition table alongside the curve, plus width and its convention, grid, state count and calculation model. Epsilon is predicted molar absorptivity for the modelled molecular species, not measured absorbance. Any subsequent normalization or fitting must be labelled. This absorption formula uses oscillator strengths; it supplies no calibrated broadened ECD spectrum from rotatory strengths.
