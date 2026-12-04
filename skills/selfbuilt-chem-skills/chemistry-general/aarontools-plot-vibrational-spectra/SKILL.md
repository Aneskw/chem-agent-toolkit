---
name: aarontools-plot-vibrational-spectra
description: Generate IR, VCD, or Raman spectrum figures from QM frequency outputs with AaronTools, including frequency scaling, line broadening, and optional measured CSV overlays.
---

# Plot computed vibrational spectra

Use AaronTools `plotIR.py` to turn a completed frequency calculation into an image. Choose the spectrum type from the data actually printed in the calculation. Multiple calculation inputs generate separate figures; this workflow does not average conformers or combine calculated spectra.

## Environment and inputs

Use **AaronTools 1.1** for Python 3 with NumPy, SciPy, and **matplotlib**. Obtain it from [PyPI](https://pypi.org/project/AaronTools/1.1/) and follow the official [installation guide](https://aarontools.readthedocs.io/en/latest/tutorials/install.html). The release's `extras` option includes matplotlib. Setup must be completed externally before plotting; no QM calculation is launched by this workflow.

Resolve `plotIR.py` from that environment's Scripts/bin directory. If it is outside PATH or Windows file associations discard arguments, invoke its full path through the same environment's Python: `python /path/to/plotIR.py ...`.

Supply a readable QM frequency output, for example Gaussian `frequency.log` or ORCA `frequency.out`, containing frequencies in cm^-1 and the mode-specific quantities below. Coordinates, energies, or a Hessian alone are insufficient for this command. Preparing the calculation and requesting its IR/VCD/Raman properties are external scientific preparation.

| Requested figure | Argument | Required parsed quantity |
| --- | --- | --- |
| IR absorbance | `-t absorbance` | IR intensities (`intensity`) |
| IR transmittance | `-t transmittance` | IR intensities; transformed to a normalized transmittance display |
| VCD | `-t vcd -na` | Signed rotational strengths (`rotation`) |
| Raman | `-t raman -na` | Raman activities (`raman_activity`) |

Confirm these properties occur in the output for the selected modes. A zero intensity can be physical; missing values are not zeros. Use a calculation/parser combination that supplies the requested property. Do not interpret a blank curve as evidence of no absorption.

## Common plotting path

Run in a working directory where the supplied input paths resolve. Create the output parent directory first; relative image and CSV paths also resolve from this directory.

```sh
plotIR.py frequency.log -t absorbance -p pseudo-voigt -fwhm 15 -o spectrum.png
```

This creates `spectrum.png` at 300 dpi. The filenames and 15 cm^-1 width are replaceable example choices. Without `-o`, the command opens an interactive plot instead of exporting an image.

Choose the settings before comparing figures:

| Option | Meaning and consequential default |
| --- | --- |
| `-p pseudo-voigt` | Default peak shape; alternatives `gaussian`, `lorentzian`, or `delta` (sticks without broadening). |
| `-fwhm 15` | Full width at half maximum in cm^-1, default 15; use a positive width for broadened curves. |
| `-m 0.5` | Gaussian fraction of pseudo-Voigt, default 0.5; use a fraction between 0 and 1. |
| `-l 0.04` | Apply multiplicative frequency scale 0.96 when `-q 0`; the CLI takes **1 minus the desired scale**, not the scale itself. Default 0 means no scaling. |
| `-q 0` | Quadratic correction, default 0. Centers become `nu' = nu - l*nu - q*nu^2`; specify only a scientifically justified correction. |
| `-na` | Force harmonic data. Otherwise parsed anharmonic data are preferred when available. |
| `-s 1` | Optional uniform sampling interval in cm^-1, positive; otherwise sampling is nonuniform and denser near peaks. |

Choose a scale appropriate to the calculation method and intended comparison; 0.96 illustrates the convention and is not a general calibration. Scaling changes computed peak centers, not measured CSV coordinates. Keep broadening and scaling choices with the delivered figure.

For harmonic IR even when the file contains anharmonic results, add `-na`. For anharmonic IR, omit it: the parsed anharmonic path can include fundamentals, overtones, and combination bands. In 1.1 these anharmonic tables populate IR intensities; use the harmonic path explicitly for VCD and Raman, rather than allowing automatic selection of data without their required properties.

The same invocation completes the other modes:

```sh
plotIR.py frequency.log -t transmittance -na -p lorentzian -fwhm 15 -o ir-transmittance.png
plotIR.py vcd.log -t vcd -na -p pseudo-voigt -fwhm 15 -o vcd.png
plotIR.py raman.log -t raman -na -p pseudo-voigt -fwhm 15 -o raman.png
```

For cropping, interrupted ranges, figure dimensions, or multiple inputs, read [display and output controls](references/display-and-output.md).

## Overlay measured traces

Supply comma-delimited **numeric** data with at least two rows and two columns: first column wavenumber in cm^-1, each remaining column a measured trace. Use no ordinary header or missing cells. Each trace becomes a separate observed curve. For example, this is an illustrative format, not measured data:

```text
1000,0.10,0.08
1001,0.12,0.09
1002,0.11,0.10
```

Prepare the trace in the same representation as the selected spectrum: absorbance for absorbance, percent transmittance for transmittance, signed VCD for VCD. **The tool plots CSV values unchanged**; it does not convert, baseline-correct, normalize, fit, or align them. Computed absorbance/VCD/Raman curves are normalized by their maximum absolute amplitude. For relative-shape comparison, supply measured traces already prepared on the intended compatible scale and record that preparation; raw absolute amplitudes do not become comparable merely by overlaying them.

```sh
plotIR.py frequency.log -t absorbance -na -p pseudo-voigt -fwhm 15 -l 0.04 -csv observed.csv -o spectrum-overlay.png
```

Keep all calculation filenames before `-csv`: this option consumes one or more CSV filenames until the next option. The same supplied traces overlay every calculated figure in a multi-input call.

## Inspect and hand off the result

Open the exported image and inspect the computed black curve and observed colored curves separately. Wavenumber decreases left to right by default (`-nr` reverses this convention). Report input calculation, spectrum type, harmonic/anharmonic choice, scale correction, peak shape, FWHM, displayed ranges, measured-trace preparation, and output path.

Absorbance and VCD amplitudes are arbitrary normalized values. VCD retains relative signs. Transmittance is calculated as `10^(2 - A_norm)` and displayed as percent; it is not calibrated absolute transmission. Raman displays normalized **activity**, with no laser-wavelength, temperature, or instrument-response conversion to measured Raman intensity. These are simulated spectra, and an overlay alone does not establish molecular identity or agreement within uncertainty.

Only positive-frequency modes enter the normal spectrum path. A plausible image therefore does not establish that the structure is a minimum; inspect the original calculation's imaginary modes separately when that matters. A missing `frequency` error, parser exception, `nothing to plot`, nonfinite/flat output, or missing required strengths means the requested result has not been obtained. Verify the calculation/property output and selected harmonic/anharmonic branch before changing plot aesthetics. All-zero strengths cannot yield a valid normalized curve.