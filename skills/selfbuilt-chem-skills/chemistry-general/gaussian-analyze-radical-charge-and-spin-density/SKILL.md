---
name: gaussian-analyze-radical-charge-and-spin-density
description: Use Gaussian 16 to obtain atom-mapped Mulliken charges and/or a spatial spin-density cube for a supplied radical geometry or compatible unrestricted-state checkpoint.
---

# Radical charges and spatial spin density with Gaussian

Use one electronic state for both descriptors. Select **charges** for an atom-indexed population table, **spin field** for a signed alpha-minus-beta density cube, or **both**. This workflow characterizes a prepared state; geometry preparation, model selection and choosing among electronic states are external scientific inputs. It does not establish reaction barriers or a universal ordering of reactive sites.

## Environment and inputs

Target **Gaussian 16 Rev. C.02**, using its bundled `g16`, `formchk` and `cubegen` on Linux x86_64 AVX2. Obtain licensed software through [Gaussian](https://gaussian.com/orders/); follow the [UNIX binary installation instructions](https://gaussian.com/g16/g16bin_install.pdf) and [technical support resources](https://gaussian.com/techsupport/). Use a platform listed for this binary in the [official platform table](https://gaussian.com/g16/g16_plat.pdf), such as SUSE Linux Enterprise Server 15; meet the listed library requirements. GPU use has additional driver requirements and is not configured here.

Supply either:

- A radical geometry as ordered Cartesian element/x/y/z records in Angstroms, integer charge, multiplicity, a mapping from Gaussian atom numbers to chemical site labels, and a selected unrestricted DFT method/basis. Supply any required solvent, dispersion, custom basis/ECP and state-preparation settings as part of that model.
- A compatible converged unrestricted SCF/DFT checkpoint containing the intended geometry, basis, orbitals and SCF density, plus its model/state provenance and atom mapping. A binary checkpoint must be readable on this installation. For transfer between computer types, create a version-3 formatted checkpoint with `formchk -3` on the originating machine; do not assume binary portability. A supplied compatible `.fchk` can go directly to cube export.

The model and geometry must represent the requested radical. A charge/multiplicity pair alone does not select every possible electronic solution. Keep the input atom order and a mapping such as `1 -> radical carbon, 2 -> H_a, ...`; use Gaussian's atom numbers when reporting results.

In Bash, initialize the installed software and work in a dedicated calculation directory. Replace these paths with existing site paths; scratch must be writable and have sufficient space:

```bash
export g16root=/opt/gaussian
export GAUSS_SCRDIR=/scratch/user/radical
. "$g16root/g16/bsd/g16.profile"
cd /work/user/radical-analysis
```

`g16root` is the parent of `g16`. All filenames below are relative to this working directory. Preserve the supplied checkpoint under a separate original name before doing further Gaussian jobs.

## Calculate the common electronic state

Write `radical.gjf`. This complete input illustrates a neutral methyl doublet with an illustrative UB3LYP/6-31G(d) single point; replace its molecule, charge/multiplicity and model together with the supplied scientific choices. The coordinates, memory and processor count are example values. The `U` prefix explicitly selects an unrestricted calculation. Keep blank lines between the route, title and molecule, and after the coordinates.

```text
%Mem=2GB
%NProcShared=4
%Chk=radical.chk
#p UB3LYP/6-31G(d) Pop=Minimal

Prepared methyl radical single point

0 2
C    0.000000    0.000000    0.000000
H    1.080000    0.000000    0.000000
H   -0.540000    0.935307    0.000000
H   -0.540000   -0.935307    0.000000

```

```bash
g16 < radical.gjf > radical.log
```

`%Chk` explicitly retains `radical.chk`. Inspect `radical.log` for the requested model, charge, multiplicity, converged SCF result (`SCF Done`) and normal termination. Error termination or failed SCF convergence leaves no accepted descriptor result. Confirm that the computed solution matches the intended state before interpreting either output. If starting from a supplied checkpoint with established convergence/state provenance, skip this calculation.

## Charges mode

Read the final **Mulliken charges** table in `radical.log`, including its atom numbers and elements. Use the all-atom table, not the separate table headed **with hydrogens summed into heavy atoms**. Report each requested site's mapped label, atom number, element and signed charge in units of elementary charge. Retain the full table and reported charge sum so that site selections remain auditable. A mismatch between the sum and the molecular charge beyond printed rounding calls for checking table selection and job identity.

`Pop=Minimal` prints total atomic charges and orbital energies; `Pop=Regular` adds a full orbital-by-orbital Mulliken analysis and much larger output, which is unnecessary for this task. Populations are evaluated once for single points and at the first and last points of optimizations. If given an optimization log, select the final state's table. Population results use standard orientation; reconcile atom numbers and elements with the supplied mapping rather than identifying sites from displayed coordinates alone.

If the original log is absent, recover populations from the checkpoint without rerunning the SCF. Work on a copy:

```bash
cp radical.chk radical-pop.chk
```

Write `radical-pop.gjf` as follows, replacing `UB3LYP` by the checkpoint's original unrestricted DFT method. `ChkBasis` retrieves its basis; `Geom=AllCheck` retrieves title, charge, multiplicity and geometry, so no title or molecule block follows the route. End the file with a blank line.

```text
%Chk=radical-pop.chk
#p UB3LYP/ChkBasis Geom=AllCheck Guess=(Read,Only) Density=Check Pop=Minimal

```

```bash
g16 < radical-pop.gjf > radical-pop.log
```

Read the same all-atom Mulliken table from `radical-pop.log` and require normal termination. This is post-calculation analysis of the saved state; it does not establish that an undocumented checkpoint came from a converged or appropriate electronic solution. Keep `radical.chk` as the common source for the cube.

## Spin-field mode

From the common checkpoint, run:

```bash
formchk -3 radical.chk radical.fchk
cubegen 0 Spin=SCF radical.fchk radical-spin.cube -3 h
```

If a compatible `radical.fchk` is supplied, omit `formchk`. The first command produces a version-3 formatted checkpoint containing Gaussian 16 features. In `cubegen`, the leading `0` is the processor argument, `Spin=SCF` selects the SCF alpha-minus-beta density, `-3` selects the medium grid (six points/Bohr), and `h` keeps the header. A molecular-orbital cube (`MO=...`) is a different quantity.

The header-bearing `radical-spin.cube` contains the grid origin, three voxel vectors/counts, atomic coordinates and one signed density value per grid point. Coordinates and grid vectors are in Bohr; density is in electrons/Bohr cubed. Preserve the header when handing the file to a cube reader. Confirm that both utilities complete and that the resulting field describes the expected atoms/state. Utility errors or a missing SCF density require repairing the checkpoint handoff before interpretation.

The medium grid is a documented sampling choice, not a convergence guarantee. For a grid-sensitive use, compare with `-4` (fine, twelve points/Bohr). For voxelwise arithmetic, grids must match: generate another field on an existing header-bearing cube's grid with `npts=-1` and that cube as the final argument, for example:

```bash
cubegen 0 Spin=SCF other.fchk other-spin.cube -1 h radical-spin.cube
```

This aligns sampling only. Molecular geometry/orientation and state correspondence must also be established before a pointwise comparison. Details of grid selection and units are in the [cubegen reference](https://gaussian.com/cubegen/).

## Interpret and deliver

Positive spin density means alpha excess and negative spin density means beta excess. Preserve both signs. A nearly zero field calls for checking the unrestricted solution, multiplicity, checkpoint and selected density before concluding that spin is absent or delocalized. The cube is a spatial field, not an atomic spin population or an orbital amplitude.

Compare Mulliken charges only with consistent population definitions, method/basis, geometry/state conventions and relevant solvent settings. Use the spin field to describe spatial localization within that calculated state. Neither descriptor alone supplies a calibrated rate, barrier or universal reactivity threshold.

Deliver the requested charge table and/or cube, together with the atom mapping and model/state record. Retain `radical.log` (or `radical-pop.log`) as the population record, `radical.chk` as the state record, and `radical.fchk` as the portable utility input when produced. State unresolved convergence, state-identity or mapping problems explicitly and withhold conclusions affected by them.