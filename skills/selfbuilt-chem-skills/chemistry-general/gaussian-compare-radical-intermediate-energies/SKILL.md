---
name: gaussian-compare-radical-intermediate-energies
description: Rank supplied organic radical intermediates or conformers with Gaussian unrestricted DFT, including
  optimized geometries, vibrational checks, and consistently referenced electronic or harmonic Gibbs energies.
---

# Compare radical structures with Gaussian

Use this workflow for a supplied set of radical structures with the same composition, charge and spin multiplicity. It ranks the structures actually calculated; candidate generation and conformer enumeration are supplied preparation. Intermediate stability alone does not establish activation barriers, product ratios or a reaction mechanism.

## Environment and supplied inputs

Use **Gaussian 16 Rev. C.02**, licensed and installed on a supported AVX2 Linux system. Obtain Gaussian through its [official distribution](https://gaussian.com/orders/). Follow the [UNIX binary installation instructions](https://gaussian.com/g16/g16bin_install.pdf) and match the OS/libraries in the [platform matrix](https://gaussian.com/g16/g16_plat.pdf). A CPU calculation suffices; this workflow does not require GPU or network parallel execution.

For an existing installation, initialize a Bash session as below. Replace the two paths with the installation parent and an existing writable scratch directory with sufficient space:

```bash
export g16root=/opt/gaussian
export GAUSS_SCRDIR=/scratch/your-user
. "$g16root/g16/bsd/g16.profile"
```

Here `/opt/gaussian/g16` would contain Gaussian. Run jobs from a writable working directory; relative input, log and checkpoint paths below refer to it.

Supply Cartesian geometries in angstroms and assign each structure's charge and multiplicity chemically. From an XYZ file, transfer only `element x y z` records, removing the atom-count and comment lines. Keep original input geometries separately from optimized results.

Choose one supported model chemistry for the whole comparison. The example uses **UB3LYP/6-31G(d)** for an unrestricted radical calculation. Its suitability and basis coverage must match the supplied molecules; changing the system does not establish that this model remains adequate. This normal path is gas phase. Solvent corrections, custom basis sets and transition-state searches require a separately established method.

## Optimize and calculate frequencies

Write one input per supplied candidate. This complete `a.gjf` illustrates the format with a methyl radical; replace its geometry, title and charge/multiplicity for actual candidates. Example coordinates and resource values are illustrative, not optimized results or required scientific settings.

```text
%Chk=a.chk
%Mem=2GB
#p UB3LYP/6-31G(d) Opt Freq Integral=UltraFine Temperature=298.15 Pressure=1.0

Candidate a: illustrative neutral methyl radical

0 2
C   0.000000   0.000000   0.000000
H   1.080000   0.000000   0.000000
H  -0.540000   0.935307   0.000000
H  -0.540000  -0.935307   0.000000

```

Preserve the blank line after the route, after the title and after the atom records. `0 2` means neutral doublet; it is not a universal radical assignment. Give every candidate its own input, log and `%Chk` name, such as `b.gjf`, `b.log`, `b.chk`.

```bash
g16 < a.gjf > a.log
```

Repeat for every supplied candidate. `Opt Freq` optimizes first and then computes frequencies at the optimized geometry with the same method and basis. Keep the grid and other numerical settings identical across the comparison. Temperature is in kelvin and pressure in atmospheres; the explicit values above equal Gaussian's thermochemistry defaults. Change them consistently when the requested Gibbs comparison requires different conditions.

Check `Optimization completed` / `Stationary point found`, the final geometry, and completion of the frequency calculation. A converged SCF calculation alone does not establish a completed optimization. Read the final Cartesian orientation belonging to that optimization, not the initial coordinates; retain the optimized geometry in the named checkpoint as well. Check that structures retain their intended identity, and flag candidates that converge to the same structure.

## Validate the state being compared

Inspect the regular `Frequencies --` rows in cm⁻¹, after rotations and translations have been projected out. Negative printed values represent imaginary frequencies. A minimum should have no genuine imaginary vibrational mode. Investigate small negative modes rather than discarding them using an arbitrary cutoff: inspect their displacements and the low-frequency diagnostic, and check geometry convergence and integration accuracy. If necessary, rerun using `Opt=Tight` with `Integral=UltraFine`; recompute frequencies at the resulting geometry. Maintain comparable settings across candidates. Do not treat near-zero rotational/translational diagnostic values as automatically being imaginary molecular vibrations. See Gaussian's [vibrational analysis note](https://gaussian.com/vib/) for these distinctions.

Check the unrestricted wavefunction using the completed job's checkpoint. Save this as `a-stable.gjf`, with a blank line following the route:

```text
%Chk=a.chk
%Mem=2GB
#p UB3LYP/6-31G(d) Geom=AllCheck Guess=Read Stable Integral=UltraFine

```

```bash
g16 < a-stable.gjf > a-stable.log
```

`Geom=AllCheck` reads the geometry, title, charge and multiplicity from `a.chk`; do not append another molecule section. `Guess=Read` starts from its saved orbitals. Use the same method, basis and grid as the optimization. Preserve the original optimization/frequency log; the stability job uses the same checkpoint and can update it.

Inspect the reported stability result: default `Stable` tests the determinant without reoptimizing it. For an unrestricted wavefunction, reported instabilities require investigation before accepting the frequency results. If this check converges to a different electronic solution, the earlier optimization/frequencies have not validated that new solution either. Keep such a candidate unresolved until geometry optimization and frequency analysis have been repeated on the resolved state. [Stable](https://gaussian.com/stable/) and [Guess](https://gaussian.com/guess/) document the test and checkpoint handoff. Stability testing does not prove that the chosen single-determinant method describes the molecule adequately.

## Select the energy and report the ranking

Both reporting modes use the validated structures above. Select the mode requested by the scientific question; if reporting both, keep separate columns and relative-energy references.

| Mode | Value to collect from each optimization/frequency log | Meaning |
|---|---|---|
| Electronic | `SCF Done: E(UB3LYP) = ... A.U.` at the **final optimized geometry** | Electronic energy, in hartree; excludes zero-point and thermal corrections. Do not take an earlier optimization iteration or an energy from an unrelated later job. |
| Harmonic Gibbs | `Sum of electronic and thermal Free Energies= ...` | Total electronic plus harmonic thermochemical Gibbs energy, in hartree, at the recorded temperature and pressure. |

For Gibbs mode, do **not** use `Thermal correction to Gibbs Free Energy` alone: that is only the correction, not the total. The [Freq documentation](https://gaussian.com/freq/) explains these output fields. Gaussian's thermochemistry uses ideal-gas expressions and harmonic vibrations. Low-frequency internal rotations can strongly affect entropy; do not present this output as a hindered-rotor-corrected or solution-standard-state free energy.

For one declared reference structure `r`, compute `delta_E(i) = E(i) - E(r)` or `delta_G(i) = G(i) - G(r)`, retaining hartree as the comparison unit. Lower values mean greater calculated stability within that model and supplied candidate set. If using the lowest accepted value as the reference, state that explicitly. Never subtract an electronic value from a Gibbs value or combine different temperatures, pressures, model chemistries or environments in one ranking.

Return the optimized geometries/checkpoints, original logs and a table with these fields:

- Candidate ID and input, log and checkpoint paths.
- Charge/multiplicity, model chemistry/grid and geometry/wavefunction validation status.
- Energy definition, absolute value and unit; temperature/pressure for Gibbs mode.
- Reference ID and relative value in the same unit.
- Any duplicate final structures or unresolved calculations.

Exclude failed, unconverged or unresolved states from the accepted ranking and identify the missing result. If none qualify, return an empty accepted ranking with their statuses. Agreement among the supplied candidates does not establish that all relevant structures were considered.

## Alternate supplied bases

An explicitly selected 6-31G(d,p), diffuse or other basis uses the same optimization, matching frequencies, stability check and ranking steps. Replace it consistently across every candidate and stage. Preserve basis/ECP assignments, grid, solvent and density/state treatment, and compare the same energy definition. A changed model is not evidence that an earlier validated geometry remains a stationary point on the new surface.
