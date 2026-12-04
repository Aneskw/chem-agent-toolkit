# NMR and Molecular Spectroscopy

Use this module for solution/solid-state NMR, IR, Raman, UV–Vis, fluorescence,
chiroptical spectroscopy, EPR, and related molecular-structure claims.

## Shared acquisition record

Link every spectrum to entity, sample/batch, preparation, concentration, solvent
or matrix, temperature, instrument/model, calibration/reference, acquisition
parameters, raw file, processing history, and operator/date. Preserve the
unprocessed signal and document baseline, phase, smoothing, subtraction,
normalization, fitting, and excluded regions.

## NMR

Record nucleus, field/frequency, probe, solvent and lock, temperature, pulse
sequence, spectral width, acquisition time, scans, relaxation delay, referencing,
apodization, zero filling, phase/baseline correction, and peak-picking policy.

- Assign peaks to explicit atoms or environments; mark overlaps and exchange.
- Use COSY/TOCSY for scalar networks, HSQC/HMQC for one-bond heteronuclear
  correlations, HMBC for longer-range constraints, and NOE/ROE only as
  distance-sensitive evidence under the relevant motional regime.
- Treat coupling, NOE, residual dipolar coupling, and chemical-shift calculations
  as constraints, not automatic stereochemical proof.
- For variable-temperature or exchange analysis, report equilibration, line-shape
  model, temperature calibration, populations, rate constants, and uncertainty.
- For DOSY, report gradient calibration, diffusion model, viscosity/temperature,
  convection controls, and signal overlap; similar diffusion does not prove one
  molecular assembly.
- For solid-state NMR, preserve spinning rate, rotor, pulse/decoupling, contact
  time, recycle delay, referencing, sideband identification, and fitting model.

### Quantitative NMR

Specify internal/external/calibrated-reference strategy, standard identity and
purity, mass/volume traceability, pulse angle, relaxation delay relative to the
slowest relevant `T1`, signal selection, integration limits, baseline method,
linearity, recovery, replicate preparations, and uncertainty. State whether the
result is mass fraction, amount fraction, concentration, or assay.

## Vibrational spectroscopy

For IR/Raman, preserve sampling mode (transmission, ATR, diffuse reflectance,
microscopy), substrate/window, path or penetration context, laser wavelength and
power, spectral range/resolution, scans, polarization, atmosphere, fluorescence,
heating/damage checks, and corrections.

Peak assignment should distinguish observed band, proposed vibration, reference
comparison, and calculation. Subtracted or normalized spectra cannot establish
component quantity without a validated model.

## Electronic, fluorescence, and chiroptical spectroscopy

Record optical geometry, path length, concentration, solvent/refractive index,
temperature, wavelength calibration, bandwidth/slits, scan rate, detector,
blank, absorbance range, excitation/emission correction, integration time, and
photostability.

- Check inner-filter effects, reabsorption, scattering, aggregation, oxygen,
  concentration dependence, and instrument response.
- For quantum yield or lifetime, state relative/absolute method, standard,
  excitation wavelength, fit model, instrument response, residuals, and
  uncertainty.
- For CD/ORD or CPL, preserve sign convention, cell orientation, baseline,
  concentration/path, enantiomeric composition, repeats, and anisotropy when used.
  Agreement with a calculated curve depends on conformer and method coverage.

## EPR and magnetic resonance

Record frequency band, field calibration, temperature, microwave power and
saturation check, modulation amplitude/frequency, gain/time constant, sample
orientation, spin standard, and simulation model. Separate detected paramagnetic
species from assignment, concentration, location, and productive relevance.

## Claim gate

```text
spectral feature | assignment | acquisition/processing dependency
orthogonal evidence | alternative assignment | support level
```

Never infer identity or purity from a visually plausible processed spectrum when
raw data, acquisition metadata, or sample linkage are missing.
