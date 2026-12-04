---
name: gaussian-compare-multispin-free-energies
description: Calculate comparable minimum and transition-state free energies across supplied spin states using Gaussian 16 TPSS calculations, SMD solvent single points, and standalone DFT-D4 corrections. Use when prepared geometries, charges, multiplicities, and reaction references are available.
---

# Multispin stationary-point free energies

Optimize each supplied state at TPSS-D3BJ/def2-SVP, characterize it by harmonic frequencies, then combine a TPSS/def2-TZVP SMD electronic energy with standalone D4 and the lower-level thermal Gibbs correction. The result is a set of approximate molecular free energies suitable for balanced reaction and spin-state comparisons.

Supply chemically prepared geometries, integer charges, spin multiplicities, intended minimum/TS identities, and reaction stoichiometry. Geometry generation, mechanism discovery and spin assignment are external preparation. Repeat the complete path for every supplied multiplicity; changing the multiplicity of a single-point calculation alone does not provide a separately optimized spin state. A TS calculation characterizes a supplied saddle-point guess; it does not calculate a spin-crossing rate.

## Environment and inputs

Use **Gaussian 16 Rev. C.02** on a platform in its [official platform list](https://gaussian.com/g16/g16_plat.pdf), and **DFT-D4 4.3.1**. Gaussian requires a licensed installation obtained through [Gaussian](https://gaussian.com/); follow [execution setup](https://gaussian.com/running/) to set `g16root`, source `g16/bsd/g16.profile` in a Bourne-compatible shell, and set `GAUSS_SCRDIR` to writable scratch storage. Select the binary matching the CPU/platform; GPU use requires the listed drivers. The commands below use Linux shell syntax and require `g16` and `dftd4` on PATH.

Obtain DFT-D4 from its [4.3.1 release](https://github.com/dftd4/dftd4/releases/tag/v4.3.1) and follow the [versioned installation instructions](https://github.com/dftd4/dftd4/blob/v4.3.1/README.md#installing). Only the standalone executable is required. Confirm its version with `dftd4 --version`.

Use a separate working directory for each structure/multiplicity, with these file roles:

| File | Role |
|---|---|
| `state-opt.gjf`, `state-opt.log`, `state-opt.chk` | Optimization/frequency input, readable results, and optimized-state checkpoint |
| `state-sp.gjf`, `state-sp.log`, `state-sp.chk` | Solvent single point on the accepted optimized geometry |
| `state-opt.xyz` | That same optimized geometry for D4, with coordinates in angstroms |
| `state-d4.json`, `state-d4.log` | Structured D4 energy and readable run information |

All compared states must use consistent methods, solvent, temperature, pressure and thermochemical convention. This path uses THF and 300.15 K (27 °C); replace them coherently when the requested scientific conditions differ. The example charge, multiplicity, water coordinates, memory and core count below are replaceable input/resource values.

## Optimize and characterize a minimum

Create `state-opt.gjf`; preserve its blank-line separators and the blank line after coordinates:

```text
%chk=state-opt.chk
%mem=4GB
%nprocshared=4
#p TPSSTPSS/Def2SVP EmpiricalDispersion=GD3BJ Opt Freq Temperature=300.15

Water minimum example

0 1
O  0.000000  0.000000  0.000000
H  0.000000  0.000000  0.960000
H  0.929422  0.000000 -0.240365

```

The first molecular line is charge and multiplicity (`2S+1`); the following Cartesian coordinates are in angstroms. Use the supplied electronic-state specification. For a transition-state guess, read [the TS route](references/transition-states.md) before running; it rejoins the same solvent/D4/energy-assembly steps.

```sh
g16 < state-opt.gjf > state-opt.log
```

Accept the geometry only after successful optimization and completion of the frequency calculation. Inspect the optimization convergence table and `Optimization completed` / `Stationary point found` messages. A minimum must have no imaginary vibrational frequencies; a TS must have exactly one with the intended reaction displacement. Investigate small negative modes rather than silently deleting them. An unconverged SCF, failed optimization or incomplete frequency calculation supplies no accepted free energy.

Record `Thermal correction to Gibbs Free Energy` from this frequency job as `g_corr` in hartree. It already includes zero-point energy. Do not use `Sum of electronic and thermal Free Energies` as the correction.
## Refine the electronic energy on the same geometry

Preserve the accepted optimization checkpoint by copying it before the single point:

```sh
cp state-opt.chk state-sp.chk
```

Create `state-sp.gjf` with a blank line after the route:

```text
%chk=state-sp.chk
%mem=4GB
%nprocshared=4
#p TPSSTPSS/Def2TZVP SCRF=(SMD,Solvent=TetraHydroFuran) Geom=AllCheck Guess=Read

```

`Geom=AllCheck` retrieves the geometry, title, charge and multiplicity from the copied checkpoint: do not append a title, charge/multiplicity or coordinates. `Guess=Read` reuses the electronic guess. This is a single point, with no optimization or frequency request and no D3BJ correction.

```sh
g16 < state-sp.gjf > state-sp.log
```

Read the converged `SCF Done` energy in atomic units from this job as `E_smd`. For this ordinary DFT/SMD route, Gaussian includes the SMD-CDS non-electrostatic term in the reported total energy. Do not add the separately printed `SMD-CDS` value again. See the [SCRF energy-output example](https://gaussian.com/scrf/) if identifying the relevant field.

## Add standalone D4 once

Create `state-opt.xyz` from the Cartesian geometry of the single point in `state-sp.log`. Because this job does not optimize, its geometry is the accepted checkpoint geometry. In its `Standard orientation` table, translate each Atomic Number to an element symbol and retain only the X, Y, Z coordinates in angstroms; omit center numbers and atomic-type columns. Use the actual atom count as the first XYZ line, a comment as the second, and `Element X Y Z` on each remaining line. Preserve all atoms, including hydrogens. Do not reuse the initial optimization guess or normal-mode displacement columns.

Run in this state's working directory, supplying the same integer molecular charge used by Gaussian:

```sh
dftd4 run state-opt.xyz --func tpss --charge 0 --json state-d4.json > state-d4.log
```

`0` is the neutral example, not a default charge policy. Explicit `--charge` overrides a `.CHRG` file beside the geometry. This route uses standard D4 with the documented default EEQ charge model and many-body scale `s9=1`; do not switch to D4S or EEQBC within a comparison. The charge equilibration is internal to D4: no Gaussian partial-charge file or multiplicity argument is supplied.

Read `energy` from `state-d4.json` as `E_d4`, in hartree; it is the dispersion correction, not the total molecular energy. For example, with Python 3 available:

```sh
python -c 'import json; print(json.load(open("state-d4.json"))["energy"])'
```

Check that the calculation completed successfully and produced the requested current JSON, rather than interpreting a missing file or a stale result from a prior run. The standalone command also writes `.EDISP` by default, another reason to keep states in separate directories. Retain the JSON version field and the readable log with the energy record. See the [4.3.1 CLI reference](https://github.com/dftd4/dftd4/blob/v4.3.1/man/dftd4.1.adoc) for these options.

## Assemble and compare

Record one row per accepted structure and multiplicity:

| Field | Source and meaning |
|---|---|
| `state`, charge, multiplicity, minimum/TS, imaginary-mode count | Supplied identity and frequency characterization |
| `E_smd` / Eh | Higher-basis Gaussian solvent single-point total |
| `E_d4` / Eh | DFT-D4 JSON `energy` |
| `g_corr` / Eh | Lower-basis frequency-job Gibbs correction |
| `G` / Eh | `E_smd + E_d4 + g_corr` |

The lower-basis D3BJ electronic energy is not another summand. Neither is the lower-basis `Sum of electronic and thermal Free Energies`. ZPE and SMD-CDS are already included in the respective terms above.

For reaction stoichiometric coefficients `nu_i` (products positive, reactants negative), calculate `Delta_G = sum(nu_i * G_i)`. Include free ligands and other separated species when needed to balance composition and charge. An activation free energy uses the specified TS and its balanced reactant reference. For alternative spin states of the same composition, subtract their assembled `G` values directly. Report units explicitly and use one common reference throughout a profile.

These are harmonic thermochemical estimates with a continuum-solvent electronic energy. Gaussian's frequency correction uses ideal-gas expressions, defaults to 1 atm, and includes no frequency scaling in this example. The combination does not automatically convert thermochemistry to a 1 M standard state. State the convention used, and do not introduce concentration corrections, low-frequency replacements or empirical scaling without a separately supported method.

Report the temperature, solvent, versions, charge/multiplicity, method/basis at each stage, and stationary-point classification alongside the energy table. Any lowest-energy statement is limited to the supplied states and conformers. Convergence and a frequency count do not by themselves establish electronic-state correctness, exhaustive conformer coverage, or a kinetic pathway between spin surfaces.