---
name: orca-validate-molecular-minima
description: Optimize prepared molecular geometries with ORCA and use vibrational frequencies to assess whether
  the results are local minima. Use when coordinates, charge and multiplicity are supplied and both optimized structures
  and minimum verification are needed.
---

# Optimize geometries and verify local minima with ORCA

Use an unconstrained geometry optimization followed by a frequency calculation at the same level of theory. A converged geometry can still be a saddle point; frequency analysis supplies the curvature check.

## Prepare the calculation

Use **ORCA 6.1.1**. Obtain the platform installer through the ORCA forum identified in the [official installation instructions, section 1.2](https://www.faccts.de/docs/orca/6.1/manual/_static/pdf/orca.pdf); forum registration is required. Install the platform package and resolve the full path to its `orca` executable (`orca.exe` on Windows). The example below is serial and needs no parallel configuration.

Supply Cartesian coordinates, total integer charge and spin multiplicity (2S+1). Choose the molecular composition, counterions, protonation and starting conformer before running. This workflow assesses a local minimum for that supplied model; conformer searches and crystal-environment preparation are separate tasks.

Use a dedicated working directory and a fresh job basename. The example is a gas-phase water calculation. Replace its atoms, coordinates, charge and multiplicity with the intended molecule. Coordinate units are Angstrom unless explicitly changed.

Save `start.xyz` as a standard XYZ file: atom count, comment line, then element and x/y/z records:

```text
3
Water starting geometry, Angstrom
O   0.0000   0.0000   0.0626
H  -0.7920   0.0000  -0.4973
H   0.7920   0.0000  -0.4973
```

Save this complete input as `optimize.inp` in the same directory:

```text
! B3LYP/G def2-TZVP def2/J D3BJ RIJCOSX TightSCF Opt TightOpt Freq

* xyzfile 0 1 start.xyz
```

The method line makes consequential choices explicit:

- `B3LYP/G` selects the Gaussian definition of B3LYP; ORCA's `B3LYP` selects a different convention.
- `def2-TZVP` is the orbital basis; `def2/J` is the Coulomb-fitting auxiliary basis used by `RIJCOSX`.
- `D3BJ` requests D3 dispersion with Becke-Johnson damping.
- `Opt TightOpt` requests optimization with tight geometry thresholds; `TightSCF` controls electronic convergence.
- `Freq` requests the analytical frequency calculation after optimization for this supported DFT method. It is synonymous with `AnFreq`.

For inline coordinates instead, replace the final `xyzfile` line with a `* xyz charge multiplicity` block, put the element/x/y/z records inside it, and close it with `*`. Omit the XYZ atom-count and comment lines from that block. Keep the same model and method for optimization and frequencies.

## Run and inspect

Run from the directory containing the input and `start.xyz`, replacing only the executable path.

Linux/macOS shell:

```sh
/absolute/path/to/orca optimize.inp > optimize.out 2>&1
```

Windows PowerShell:

```powershell
& 'C:\path\to\orca.exe' optimize.inp > optimize.out 2>&1
```

Read `optimize.out` after completion. Check these results together:

1. Confirm `THE OPTIMIZATION HAS CONVERGED` and inspect the final geometry-convergence table. `ORCA TERMINATED NORMALLY` alone is insufficient: ORCA can print it after exhausting optimization cycles.
2. Confirm the frequency calculation completed and inspect `VIBRATIONAL FREQUENCIES`, in cm^-1. Translations and rotations are normally projected out and printed as zero; those zeros do not measure Hessian accuracy.
3. Assess the remaining vibrational modes. Positive vibrational frequencies support a local minimum for the chosen electronic state and model. Negative values marked `imaginary mode` require investigation. Do not apply a universal small-negative-frequency cutoff.
4. Inspect the final molecular structure for unintended connectivity or conformation changes. Minimum verification establishes neither a global minimum nor suitability of the chosen electronic-structure model.

If optimization has not converged, continue from the latest coordinates and reach convergence before interpreting frequencies. If SCF or frequency analysis failed, report the result as incomplete.

For small imaginary frequencies, tighten geometry/SCF convergence and integration grids as needed, then repeat optimization and frequencies consistently. For a substantial imaginary mode, inspect its displacement, perturb the geometry along it and reoptimize. ORCA's `NORMAL MODES` output identifies the motion; the bundled utility can export it as an XYZ animation:

```sh
/absolute/path/to/orca_pltvib optimize.out 7
```

Here `7` is an example: substitute the exact zero-based mode index printed beside the frequency of interest. This creates `optimize.out.v007.xyz` for that index. Use the displacement to diagnose the structure; a generated animation does not itself validate a minimum.

## Retain and report the result

Files use the input basename `optimize`:

| File | Role |
| --- | --- |
| `optimize.out` | Convergence, electronic energy, frequencies and mode displacements; retain for the validation decision. |
| `optimize.xyz` | Final geometry for subsequent calculations; treat as validated only after the checks above. |
| `optimize_trj.xyz` | Optimization trajectory for diagnosing structural changes. |
| `optimize.gbw` | Binary geometry/basis/wavefunction data for orbital reuse and subsequent ORCA work. |
| `optimize.hess` | Hessian and vibrational data for frequency post-processing. |

Preserve `start.xyz` and `optimize.inp` with these results. Report the charge, multiplicity, method/settings, convergence status, lowest vibrational frequencies and any unresolved imaginary modes. Pass `optimize.xyz` to subsequent geometry-based work and retain the matching GBW/Hessian/log rather than pairing artifacts from different runs.

For settings or recovery beyond this example, consult the [ORCA manual](https://www.faccts.de/docs/orca/6.1/manual/_static/pdf/orca.pdf), sections 1.7.14, 4.1 and 4.6, or the [geometry optimization tutorial](https://www.faccts.de/docs/orca/6.1/tutorials/prop/geoopt.html).
