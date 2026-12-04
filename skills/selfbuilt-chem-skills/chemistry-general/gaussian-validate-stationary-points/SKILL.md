---
name: gaussian-validate-stationary-points
description: Optimize prepared molecules with Gaussian 16 and characterize local minima using harmonic frequencies,
  IR or Raman properties, and thermochemical corrections; also reanalyze saved force constants at changed thermochemical
  conditions.
---

# Molecular minima, vibrations and thermochemistry in Gaussian

Use a combined optimization and frequency calculation to connect a prepared molecular structure to its local minimum, harmonic modes and thermochemical results. A converged optimization alone does not establish that the structure is a minimum. Conformer generation and the choice of a scientifically appropriate electronic method, basis and solvent are external preparation; this workflow characterizes each supplied starting structure and does not find the global minimum.

## Environment and prepared inputs

Use **Gaussian 16 Rev. C.02**, with the Linux AVX2 binary on a compatible host. Obtain licensed access through [Gaussian](https://gaussian.com/gaussian16/) or an existing institutional installation. Follow the official [UNIX binary installation instructions](https://gaussian.com/g16/g16bin_install.pdf) and check the [platform requirements](https://gaussian.com/g16/g16_plat.pdf); the listed C.02 Linux platforms include openSUSE Leap 42.3/15.x, SLES 12 SP4/15 and RHEL 8.3. Installation requires the appropriate Gaussian group membership. For an already installed Bourne-shell environment, adapt these paths:

```sh
export g16root=/location
. "$g16root/g16/bsd/g16.profile"
export GAUSS_SCRDIR=/path/to/existing/writable/scratch
```

`g16root` is the directory **above** `g16`. Scratch needs sufficient free space. Use the allocated CPU and memory limits when setting `%NProcShared` and `%Mem`.

Prepare the molecular geometry, total charge and spin multiplicity, including hydrogens and intended isotopes. Supply the method, basis and gas/solution environment. Optimization and frequencies must use the **same** model chemistry, including basis, frozen-core treatment and solvent settings. A higher-level single-point calculation cannot replace the matching-level Hessian needed for meaningful frequencies.

| File | Role |
| --- | --- |
| `molecule.gjf` | Gaussian input, including route, molecular specification and any basis blocks |
| `molecule.log` | Text output: convergence, final geometry, modes and thermochemistry |
| `molecule.chk` | Named binary checkpoint retained for later calculations and force-constant reanalysis |

Run in a dedicated job directory. Relative checkpoint paths resolve there. Choose distinct basenames for different molecules or conformers.

## Complete optimization and frequency example

Save this as `molecule.gjf`, retaining the blank lines and a blank line after the last atom:

```text
%Chk=molecule.chk
%Mem=2GB
%NProcShared=2
# B3LYP/6-31G(d) Opt Freq

Water minimum and harmonic analysis

0 1
O  0.000000  0.000000  0.000000
H  0.758602  0.000000  0.504284
H -0.758602  0.000000  0.504284

```

The coordinates are Cartesian in angstroms. Water, the model chemistry and the resource values are replaceable examples. `0 1` denotes a neutral singlet and must match the supplied system. Gaussian first optimizes the geometry, then calculates frequencies there.

From the directory containing the input:

```sh
g16 < molecule.gjf > molecule.log
```

For **Raman activities**, replace `Freq` with `Freq=Raman` in this same input; retain `Opt`. IR intensities are still computed. Raman is the default for Hartree-Fock and can be requested for DFT and MP2; MP2 Raman uses numerical differentiation and has additional cost. For a **solution calculation**, add an explicit option such as `SCRF=(PCM,Solvent=Ethanol)` to the combined route. Omit SCRF for the gas-phase example. Plain SCRF defaults to IEFPCM with water, so specify the intended solvent rather than relying on that default. PCM and SMD are different model choices; preserve the supplied model throughout optimization and frequencies.

For supplied general/mixed basis blocks or for reusing force constants at changed temperature, pressure or isotope masses, read [conditional input and reanalysis instructions](references/variants.md).

## Read and assess the results

Check the end of `molecule.log` for completion and inspect the optimization's maximum/RMS force and displacement convergence. An error termination, exhausted optimization or missing frequency/thermochemistry section leaves the characterization incomplete. Take the final optimized coordinates from the log, preserving atom identities, and retain the checkpoint; do not report the starting geometry as the optimized result.

Examine the **regular vibrational modes** in `Frequencies --`, not just the separate `Low frequencies ---` diagnostic that includes translation and rotation. A minimum should have no imaginary vibrational modes; Gaussian reports imaginary frequencies as negative values. If a mode is negative or near zero, inspect its displacements and numerical convergence before classifying the structure. Do not discard a negative mode using an arbitrary numerical cutoff. A small IR intensity, including zero, does not mean the corresponding vibrational mode is absent.

The default full-matrix diagnostic should have near-zero external-motion modes (six for a nonlinear molecule). Significant values indicate numerical or geometry-convergence concerns and can undermine interpretation of low vibrational frequencies. The manual's low-frequency example improves after tighter optimization and a larger DFT grid. If needed, repeat the optimization and frequency calculation using `Opt=Tight` and an appropriate grid, for example `Int=UltraFine`; C.02 already uses UltraFine as its general DFT default. If the frequency step's exact Hessian reveals an unconverged geometry, the documented `Opt=CalcAll` route computes second derivatives during optimization and automatically performs the final frequency analysis. Keep the same model chemistry when repairing convergence.

| Output label | Meaning |
| --- | --- |
| `Frequencies --` | Harmonic wavenumbers, cm^-1; use the associated normal-mode displacements for assignments |
| `IR Inten --` | IR intensities, km/mol |
| `Raman Activ --` | Raman scattering activities, angstrom^4/amu; these are activities, not a broadened experimental spectrum |
| `Zero-point correction` | Zero-point vibrational correction, Hartree/particle |
| `Thermal correction to Energy/Enthalpy/Gibbs Free Energy` | Corrections to electronic energy; each already includes zero-point energy |
| `Sum of electronic and ...` | Electronic energy plus the named correction; do not add zero-point energy again |

Unspecified thermochemical settings are 298.15 K, 1 atmosphere, no frequency scaling and the most abundant isotopes. Record the actual temperature, pressure, isotope choices, any scale factor, model chemistry and solvent with the reported results. Report the matching corrected total for the desired quantity, and distinguish it from the raw correction. Preserve both the log and checkpoint when handing results onward.

Thermochemical output uses ideal-gas statistical mechanics and harmonic vibrations. Low-frequency internal rotations can significantly affect entropy and Gibbs energy; harmonic totals alone may be inadequate for flexible molecules. Adding SCRF changes the electronic solvent model but does not automatically turn the printed harmonic ideal-gas thermochemistry into a solution-standard-state free energy. Calculated frequencies and activities are predictions; comparing them with measurements requires an explicitly supplied scaling or spectral-treatment protocol.

Consult the official [Opt](https://gaussian.com/opt/), [Freq](https://gaussian.com/freq/) and [SCRF](https://gaussian.com/scrf/) references when adapting the calculation type or solvent model.

## Mixed models and populations

Use the Gen/GenECP and angular-function rules in [conditional inputs](references/variants.md) for prepared Pd, Rh or other mixed-basis structures; element identity does not imply a universal method. For population analysis requested at the accepted geometry, keep the declared density and atom mapping. Gaussian's built-in `Pop=NPA` and the separately licensed external NBO7 interface are distinct. A population table does not replace convergence or frequency validation.

When requesting populations during optimization, use the final natural-population table, preserving atom indices and density choice; initial and final tables can both appear. For downstream wavefunction analysis, convert the matching accepted checkpoint with `formchk molecule.chk molecule.fchk`; renaming a binary checkpoint does not format it.
