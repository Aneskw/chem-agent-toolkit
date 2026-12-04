---
name: aarontools-calculate-thermochemistry
description: Calculate temperature-dependent RRHO, quasi-RRHO, full quasi-RRHO, and quasi-harmonic corrections and corrected energies from completed QM frequency outputs with AaronTools, optionally using a matching single-point energy.
---

# Extract thermochemistry from QM frequency outputs

Use AaronTools `grabThermo.py` to produce gas-phase thermal corrections and corrected total energies from an existing frequency calculation. It calculates all four treatments together; choose the reported column that matches the intended thermochemical model. This workflow does not generate calculations or predict ensemble selectivity.

## Prepare the environment and files

Use **AaronTools 1.1**, available from [official PyPI](https://pypi.org/project/AaronTools/1.1/) with [project setup documentation](https://github.com/QChASM/AaronTools.py). External environment preparation is:

```text
python -m pip install AaronTools==1.1
```

Use an environment containing Python 3 (package metadata requires Python >=3.5,<4), NumPy and SciPy. Run the installed `grabThermo.py` from that environment's executable directory on PATH. If the shell does not resolve Python scripts, invoke the installed script with that environment's Python and its full script path. No QM executable is needed for this post-processing step.

Supply completed QM output containing electronic energy, coordinates, molecular mass, multiplicity, rotational information/symmetry number and frequencies. File readers accept frequency-output formats `log`, `out`, and `dat`; the ordinary example uses a Gaussian `.log`. For a nonstandard extension, specify the matching reader with `-if log`, `-if out`, or `-if dat`. Coordinate-only files cannot supply the required thermochemistry.

Before processing, inspect calculation completion and the vibrational modes. Positive frequencies contribute to the corrections; imaginary and zero modes are excluded. Confirm that the imaginary modes fit the intended stationary point, rather than treating a printed free energy as evidence of a valid minimum or transition state. The tool recalculates ZPE, so small differences from the QM program's printed corrections can occur.

## Calculate and save results

Work in the directory containing the input files, or use explicit paths. For a harmonic frequency calculation:

```text
grabThermo.py frequency.log -t 298.15 -w0 100 -csv comma -o thermo-298K.csv
```

Replace the filename, temperature, cutoff and destination for the task. Temperature is in **K**; `-w0` is in **cm^-1**. The example values are illustrative, not a universal scientific choice. If `-t` is omitted, the temperature comes from the file, falling back to 298.15 K; `-w0` defaults to 100 cm^-1. For temperature dependence, repeat at each requested temperature with a separate destination and retain the temperature/cutoff alongside the results: CSV rows do not contain those settings.

**Choose a new output path for each invocation.** `-o` appends, and the writer strips the final newline, so reruns can join the next header to the previous row. Several harmonic files can be supplied together before the options to obtain one table in one invocation.

Open the saved CSV and check its source columns against the intended files. For an audit showing the temperature, cutoff and rotational symmetry number, omit `-csv comma` and use a fresh `.txt` destination. Without `-o`, results print to stdout.

### Optional single-point refinement

Use a separate electronic energy only when it corresponds to the **same geometry and intended molecular state** as the frequency calculation:

```text
grabThermo.py frequency.log -sp single-point.log -t 298.15 -w0 100 -csv comma -o refined-298K.csv
```

Put the frequency file before `-sp`; the latter consumes subsequent filenames until another option. The single-point file must contain a readable energy and geometry. The resulting totals use `E_single-point + correction_frequency`; the frequencies and thermal corrections still come from the frequency file. Use one explicit pair per invocation with a fresh output path for reliable pairing. Batch pairing is positional after file expansion (single-point filenames are sorted), not a match by basename.

Inspect the geometry-mismatch warning. The CLI warns when its aligned geometry RMSD is not close to zero with absolute tolerance 1e-5, **but still writes results**. Resolve a mismatch before accepting refined totals; the warning check does not establish matching charge, multiplicity or scientific settings.

### Anharmonic frequency information

If the parsed frequency data include anharmonic information, use **text output**:

```text
grabThermo.py frequency.log -t 298.15 -w0 100 -o thermo-anharmonic-298K.txt
```

This reports the separately calculated `E+ZPE(anh)` and `ZPE(anh)` alongside the usual models. AaronTools 1.1's anharmonic CSV header lacks two correction labels although those values are written, so do not map that CSV by its header. Text avoids that schema defect. The other thermal H/G models remain based on the harmonic positive-frequency treatment; an anharmonic ZPE column does not make them fully anharmonic thermochemistry. This text route also accepts the optional `-sp` pair.

## Interpret the quantities

All energies and corrections below are in **hartree (Eh)**. A corrected total already includes `E`; do not add it again.

| Output | Meaning |
| --- | --- |
| `E` | Electronic energy from the frequency file, or the supplied single-point file. |
| `ZPE`, `E+ZPE` | Zero-point correction and its sum with E. |
| `dH(RRHO)`, `H(RRHO)` | RRHO enthalpy correction (including ZPE) and corrected total. |
| `dH(Quasi-RRHO)`, `H(Quasi-RRHO)` | Damped low-frequency vibrational enthalpy correction and corrected total. |
| `dG(RRHO)`, `G(RRHO)` | RRHO enthalpy minus T times RRHO entropy, as correction and total. |
| `dG(Quasi-RRHO)`, `G(Quasi-RRHO)` | RRHO enthalpy with Grimme quasi-RRHO entropy, blending low-frequency oscillator and rotor entropy. |
| `dG(full_Quasi-RRHO)`, `G(full_Quasi-RRHO)` | Quasi-RRHO enthalpy with quasi-RRHO entropy. |
| `dG(Quasi-harmonic)`, `G(Quasi-harmonic)` | RRHO enthalpy with entropy evaluated by raising positive frequencies below the cutoff to the cutoff (Truhlar treatment). |
| `SP_File`, `Thermo_File` | Energy-source and frequency-source paths. Without refinement both refer to the frequency file. |

These are **1 atm gas-phase** corrections. The CLI exposes neither a pressure option nor a solution concentration correction; a solvent calculation's electronic energy does not change that thermal standard state. No frequency scaling factor is exposed. Rotational symmetry normally comes from the parsed file; add `-pg` only when you intentionally want AaronTools to determine the point group and symmetry number from the geometry instead, and inspect the text report.

For energy differences, compare the same model at consistent temperature, cutoff, electronic-energy convention and standard state. The printed six decimal places are formatting precision, not an uncertainty estimate.

A file with no parsed frequencies emits `no frequencies ... skipping` and contributes no result row. Check every requested input is represented; a missing row is not a zero correction. Parsing or missing molecular-data errors require a complete compatible output, not invented defaults. Retain warnings with the results and report the chosen model, temperature, cutoff, energy source and any skipped inputs in the final handoff.