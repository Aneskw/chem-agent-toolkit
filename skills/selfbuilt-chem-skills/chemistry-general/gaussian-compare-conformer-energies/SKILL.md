---
name: gaussian-compare-conformer-energies
description: Optimize prepared molecular conformers with Gaussian, verify minimum character using harmonic frequencies,
  and compare geometries and electronic or corrected energies.
---

# Compare optimized molecular conformers

Use supplied starting conformers of the same molecule and a supplied, scientifically appropriate electronic-structure method and basis. This workflow finds local minima reachable from those starts. Conformer generation and electronic-state selection are external preparation; the results do not establish exhaustive coverage or reaction regioselectivity.

## Environment and inputs

Use licensed **Gaussian 16 Rev. C.02, Linux x86_64 AVX2 binary** on an OS listed in the [official platform matrix](https://gaussian.com/g16/g16_plat.pdf). Obtain access through [Gaussian](https://gaussian.com/techsupport/) and follow its [UNIX binary installation instructions](https://gaussian.com/g16/g16bin_install.pdf). GPU execution additionally requires a supported GPU and drivers compatible with CUDA 11.2; the example uses ordinary CPU execution.

Initialize a Bourne-compatible shell as described in [Running Gaussian](https://gaussian.com/running/), replacing the paths with the installed location and an existing writable scratch directory:

```sh
export g16root=/path/to/parent-of-g16
export GAUSS_SCRDIR=/path/to/scratch
. "$g16root/g16/bsd/g16.profile"
cd /path/to/conformer-work
```

For each conformer supply all atoms, including hydrogens, as element and Cartesian x/y/z coordinates in Angstroms, plus total integer charge and spin multiplicity. If starting from XYZ files, omit their atom-count and comment lines when inserting the coordinate rows. Preserve atom correspondence across inputs to make structural comparisons clear.

Keep the same molecule, charge, multiplicity, method, basis, isotope choices and numerical settings across comparisons. Frequency analysis must use the method and basis used for optimization, including consistent electron-correlation settings.

## Prepare and run each conformer

Save the following complete input as `conf-a.gjf`. Its ethane coordinates illustrate the format; replace the whole geometry, title, charge/multiplicity and model chemistry with the supplied case. HF/6-31G(d) is an example, not a recommendation for every molecule.

```text
%Chk=conf-a.chk
# HF/6-31G(d) Opt Freq Units=Ang

Conformer A

0 1
C1  0.00   0.00   0.00
C2  0.00   0.00   1.52
H   1.02   0.00  -0.39
H  -0.51  -0.88  -0.39
H  -0.51   0.88  -0.39
H  -1.02   0.00   1.92
H   0.51  -0.88   1.92
H   0.51   0.88   1.92

```

Retain the blank lines separating route, title and molecule sections, including the blank line after the coordinates. `0 1` means neutral singlet. `Units=Ang` explicitly selects Angstroms. `Opt Freq` chains local geometry optimization and frequency analysis at the optimized structure.

Create `conf-b.gjf` from the second supplied geometry with its own title and `%Chk=conf-b.chk`; repeat for further starts. Keep each starting input. From the working directory run:

```sh
g16 < conf-a.gjf > conf-a.log
g16 < conf-b.gjf > conf-b.log
```

Use distinct input, log and checkpoint names for every start and revised calculation. Relative checkpoint paths resolve in this working directory. The log contains calculated results; the explicitly named checkpoint is retained for subsequent Gaussian use.

## Establish which results are minima

Read each log before taking energies:

1. Locate `Optimization completed.` and `Stationary point found.`. The `Optimized Parameters` table gives geometry parameters and their atom-number definitions; the electronic energy belongs to the final optimization step immediately preceding this table.
2. Confirm that the frequency calculation and its requested analysis completed. Frequency jobs also print a Berny initialization section; that alone does not mean another optimization occurred.
3. Inspect the projected vibrational `Frequencies --` entries, in cm^-1, and their normal-mode displacements. A minimum should have no imaginary vibrational modes. Gaussian prints imaginary frequencies as negative values. Do not classify a structure solely from the separate `Low frequencies ---` list, which includes near-zero translations and rotations.

For uncertain low modes, consult [Vibrational Analysis in Gaussian, "A note about low frequencies"](https://gaussian.com/vib/). Check possible translation/rotation contamination and whether optimization is sufficiently converged. A tighter rerun can use `Opt=Tight Freq`; with DFT use a consistent suitable integration grid, such as `Int=UltraFine`, in both stages. Examine the resulting displacements and convergence rather than deleting negative modes by a numerical cutoff.

An incomplete optimization, failed frequency analysis or unresolved imaginary vibrational mode leaves that start unresolved. Keep its diagnostic log and exclude it from the accepted-minimum ranking.

Compare optimized bond lengths, angles and torsions using the atom definitions in `Optimized Parameters`. Group starts that reach the same structure, allowing for molecular symmetry; they are repeated discoveries of one minimum. Different initial coordinates do not by themselves establish different conformers.

## Select the energy meaning and report

All three modes use the same accepted minima. Choose one energy column consistently:

| Requested comparison | Value to read from each log |
| --- | --- |
| Electronic energy | Electronic energy of the final optimization step |
| Zero-point corrected energy | `Sum of electronic and zero-point Energies` |
| Harmonic thermal free energy | `Sum of electronic and thermal Free Energies` |

The corrected totals already include their corrections: do not add the correction again. For each chosen quantity X, calculate `relative_X_i = X_i - min(X)` over the distinct accepted minima and report Hartree units. Keep electronic and corrected rankings separate if reporting several modes.

For thermal free energies, use identical temperature, pressure and frequency-scaling conventions. Gaussian defaults to 298.15 K, 1 atmosphere, unscaled frequencies and the most abundant isotopes. If other conditions are supplied, set `Temperature`, `Pressure` and, where appropriate, `Scale` consistently in each route; verify the reported conditions. These free energies use harmonic ideal-gas thermochemistry. Low-frequency internal rotations can materially affect entropy and free-energy rankings; report that limitation when it affects the comparison rather than inventing a correction.

Return a compact table with starting-file IDs, distinct-minimum groups, geometry differences, frequency assessment, selected absolute energy and relative energy. Include the method/basis, Gaussian revision and thermochemical conditions when relevant, and retain the input/log/checkpoint paths. One distinct minimum is a useful outcome; zero accepted minima means the calculations remain unresolved. The lowest energy found is relative to the supplied starts and chosen model, not proof of a global minimum.

## Solvent and spectral inspection

For solution-phase ranking, specify the selected SCRF model and solvent explicitly in every matching optimization/frequency job, or explicitly define a separate solvent-single-point combination. Do not mix gas and solution energies in one ranking. With general basis/ECP input, retain complete element assignments and the chosen 5D/6D convention; changing a diffuse basis changes the scientific model, not this workflow.

For harmonic IR inspection, read each accepted frequency and its corresponding intensity/displacement. A zero intensity does not remove a mode. Assigning an experimental band or generating a broadened spectrum needs the supplied scaling/broadening convention. Preserve the minimum grouping and selected energy definition when adding these observations.
