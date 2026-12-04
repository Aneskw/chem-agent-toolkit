---
name: easyspin-simulate-frozen-solution-epr
description: Simulate or fit frozen-solution CW EPR spectra with EasySpin using a supplied spin-Hamiltonian model,
  experimental settings and optional measured data. Use for spectral shapes and parameter estimation, not automatic
  species identification or absolute spin quantification.
---

# Frozen-solution CW EPR modelling

Use `pepper` for the rigid-limit spectrum of a disordered frozen solution. Simulation needs a proposed spin system and experimental settings; fitting additionally needs a measured spectrum and justified parameter ranges. For a tumbling liquid, the rigid-limit model is inappropriate.

## Environment

Use **EasySpin 6.0.15** with licensed **MATLAB R2021b or later** on Windows, Linux or macOS. Obtain the toolbox distribution from [EasySpin](https://easyspin.org); the [6.0.15 release](https://github.com/StollLab/EasySpin/releases/tag/v6.0.15) identifies the target version. Follow the [installation guide](https://easyspin.org/easyspin/documentation/installation.html): unpack the distribution, remove older EasySpin directories from MATLAB's path, and add only its `easyspin` subdirectory through Home → Set Path. Run `easyspin` to inspect the active version. Precompiled MEX files are normally supplied; if compilation is required, configure a supported C compiler with `mex -setup C`, then use `easyspin compile`. Basic MATLAB suffices; Octave is unsupported.

## Model and experimental contract

External preparation supplies the proposed electronic/nuclear spin model, tensor assignments and measurement metadata. Do not infer the measured microwave frequency from the nominal band alone.

| Input | Meaning |
|---|---|
| `Sys.S` | Electron spin quantum number; specify explicitly for high-spin systems. |
| `Sys.g` | Dimensionless g principal values. |
| `Sys.Nucs`, `Sys.A` | Isotope labels and hyperfine principal values in MHz; for several nuclei, rows of A correspond to the listed nuclei. |
| `Sys.D` | Zero-field splitting in MHz; `[D E]` gives axial/rhombic parameters for one electron spin. 1 cm⁻¹ ≈ 29979 MHz. Omit for S=1/2. |
| `Sys.AFrame`, `Sys.DFrame` | Tensor orientations relative to the molecular frame, Euler angles in radians. Omitting them assumes aligned frames. |
| `Sys.HStrain` | Anisotropic residual Gaussian FWHM values in MHz. |
| `Sys.gStrain` | Dimensionless Gaussian FWHM values of g distributions. The derivative approximation requires widths small relative to the parameters. |
| `Exp.mwFreq`, `Exp.Range`, `Exp.nPoints` | Measured GHz, `[low high]` field limits in mT, and point count. Remove `CenterSweep` if using `Range`: it takes precedence otherwise. |
| `Exp.Temperature` | K; includes Boltzmann population differences. Omission assumes equal population differences. |
| `Exp.Harmonic`, `Exp.ModAmp` | Detection harmonic (1 for first harmonic); modulation peak-to-peak amplitude in mT. With ModAmp absent/zero, the harmonic uses differentiation. |

Choose broadening by its physical meaning. `HStrain` and parameter strains provide orientation-dependent broadening. For a near-isotropic S=1/2 system, `Sys.lwpp` provides phenomenological convolutional peak-to-peak widths in mT; do not transfer that model indiscriminately to a high-spin system with large zero-field splitting. See [broadening definitions](https://easyspin.org/easyspin/documentation/broadenings.html) when changing the broadening model.

## Simulate and retain the result

This complete example is an illustrative S=3/2, 59Co model. All numerical settings are replaceable inputs, not a reproduction or an assignment to an unknown sample. The D value is a chosen hypothesis, not a measured result.

```matlab
Sys = struct;
Sys.S = 3/2;
Sys.g = [2.17 2.15 2.06];
Sys.Nucs = '59Co';
Sys.A = [200 30 30];                   % MHz
D_MHz = 1.0 * 29979;                   % illustrative 1 cm^-1
Sys.D = [D_MHz 0.13*D_MHz];
Sys.HStrain = [30 30 50];              % MHz, residual FWHM
Sys.gStrain = [0.02 0.02 0.01];        % dimensionless FWHM

Exp = struct;
Exp.mwFreq = 9.35;                     % GHz: replace with measurement
Exp.Range = [0 700];                   % mT
Exp.nPoints = 2048;
Exp.Temperature = 10;                  % K
Exp.Harmonic = 1;
Exp.ModAmp = 0.05;                     % mT peak-to-peak: replace
Exp.mwMode = 'perpendicular';
[B,sim] = pepper(Sys,Exp);
plot(B,sim); xlabel('Magnetic field (mT)'); ylabel('Simulated signal (a.u.)');
save('simulation.mat','Sys','Exp','B','sim');
writematrix([B(:) sim(:)],'simulation.csv'); % columns: mT, simulated signal
```

Relative filenames resolve in MATLAB's current folder. Both outputs are newly written files; the MAT file retains model/settings and the CSV provides numerical access. `pepper` with outputs does not plot automatically. Frozen solutions are orientationally averaged; no crystal orientation is needed.

For experimental fitting, retain the shared model and read [Fit a measured spectrum](references/fitting.md) for loading, grid alignment, fitting and result export.

## Interpret the spectrum

Compare line positions, relative intensities and broadening over the measured field window. The simulated amplitude is not an absolute concentration calibration. A zero/near-zero spectrum in a selected window calls for checking field units/range, frequency, spin transitions, temperature and microwave mode; it does not alone establish absence of a chemical species.

Errors about input fields or failed MEX loading require correcting the model or environment before interpreting the result. Unresolved sharp numerical features should prompt review of the powder simulation's numerical convergence using the installed `pepper` documentation, rather than fitting them as physical structure.

An apparently good shape match does not make all parameters identifiable. For example, a large-D high-spin X-band spectrum can become insensitive to further changes in D. Report the supported range or constraint, rather than an exact D inferred from an insensitive fit.
## Experimental/model variants

- For X/Q-band comparison of the same Hamiltonian, read [multiple bands](references/multiple-bands.md). Use actual frequencies/field windows for each experiment; independent normalization discards cross-band amplitude information.

These are conditional pepper workflows. Fluid isotropic solution simulations require the corresponding physical model, not merely different broadening of a rigid-limit spectrum.

## High-spin numerical controls

For a high-spin Hamiltonian needing an explicit full-matrix calculation, set `Opt.Method='matrix'`; perturbative methods restricted to S=1/2 are unsuitable. A documented orientation-grid example is `Opt.GridSize=[61 0]`; pass Opt as the third `pepper` argument and increase the grid until consequential line features stabilize. Increase `nPoints` for inadequate field sampling. Narrow built-in strain approximations do not model arbitrarily broad parameter distributions; consult the linked broadening guide for explicit averaging. Keep transition-intensity calculation enabled; `Opt.Intensity='off'` gives incorrect relative intensities.

For a measurement overlay, require finite paired field/intensity arrays, matching detection convention and nonzero maxima before separate normalization. Separate normalization discards amplitude information; preserve raw arrays and phase rather than changing sign to force agreement.
