---
name: sobmecp-search-spin-crossing-geometries
description: Locate a local minimum-energy crossing geometry between supplied different-spin DFT states using sobMECP
  and Gaussian 16, including input preparation, checkpoint initialization and convergence assessment.
---

# Search for a spin-state crossing with sobMECP

Use this workflow when an initial geometry and two defined electronic states of different multiplicity are available. It searches their electronic potential-energy surfaces without spin-orbit coupling. It returns a local crossing candidate under the chosen model; starting geometry can select a different crossing. It does not deliver crossing rates, spin-orbit couplings or MECP free energies. Same-spin crossings and mixed TDDFT/DFT searches need another validated workflow.

## Calculation environment

Use Linux with licensed **Gaussian 16 Rev. C.02**, on a platform supported by its [binary platform list](https://gaussian.com/g16/g16_plat.pdf), plus `gfortran`, `csh`, and standard shell tools (`awk`, `sed`, `grep`, `wc`, `cp`, `mv`). Gaussian acquisition and installation are external prerequisites: use the [official site](https://gaussian.com/) and its [installation/support entry](https://gaussian.com/techsupport/), then configure the environment following [Running Gaussian](https://gaussian.com/running/). Set `g16root`, source `$g16root/g16/bsd/g16.profile` in a Bourne shell, and set `GAUSS_SCRDIR` to a writable scratch directory. Both `g16 input-name` and redirected `g16 < input > log` must work, because upstream uses both.

Obtain the unversioned [sobMECP archive](http://sobereva.com/soft/sobMECP.zip) from the [author's guide](http://sobereva.com/286), updated 2025-10-05. This package targets the inspected distribution snapshot `37a432484d7fccc70e38e3f6665c33346bab72a069eda5cbcea1eeaf2ab961ba`; this is a snapshot identifier, **not an archive checksum**. Before using a fresh download, compare its core files with [the interface fingerprints](references/interface-fingerprints.txt). From the extracted sobMECP directory, run `sha256sum -c /path/to/this-skill/references/interface-fingerprints.txt` (replace the skill path). Compare before editing files or converting line endings. A changed download needs interface review before applying these instructions.

Extract the distribution, including `temp/`, into a **dedicated calculation directory**. Work in that directory throughout. Keep the pristine distribution separately; do not run from its example-results folders. Preparation compiles the Fortran optimizer and **deletes `JOBS/`, checkpoints, Gaussian inputs/logs, `ab_initio`, `ReportFile` and `traj.xyz` in the calculation directory**. Archive an existing calculation before preparing it again.

## Prepare the two surfaces

Required scientific inputs are the Cartesian starting structure in ångström, its atom order, charge, multiplicities, intended electronic states, and justified DFT functional/basis/ECP and any environment settings. State preparation and the choice of starting geometry are supplied scientific decisions. Keep the composition, atom order, charge and compatible model settings consistent between surfaces; use separate checkpoints. Multiplicity alone may not distinguish alternative SCF solutions.

| File in calculation cwd | Contract |
|---|---|
| `Input_Header_A`, `Input_Header_B` | Gaussian input before coordinates: Link 0 settings, `#n` route, blank line, title, blank line, charge/multiplicity. Include `%chk`, `force`, literal lowercase `guess(read)`. End the charge/multiplicity line with a newline but **no subsequent blank line**. |
| `geom` | One `atomic_number x y z` row per atom, then **one blank line**. No XYZ atom-count/comment lines, element symbols or internal blank lines. |
| `Input_Tail` | Empty for a built-in basis without extra input. For `Gen`/`GenECP`, supply the actual Gaussian basis/ECP sections; see [conditional basis input](references/basis-and-recovery.md). It is appended to both states. |
| `extract_energy` | Copy `temp/extract_energy_SCF` here for the DFT route. It reads `SCF Done:` energies. An old `extract_energy2` overrides state B extraction: remove it for this common DFT route. |

Use Linux line endings. The scripts concatenate header, geometry and tail verbatim, so the blank-line contracts matter. Do not add `Opt` or `Freq` to these force jobs: sobMECP performs the geometry updates.

### Complete example: CH2 singlet–triplet crossing

The following is the author's small-system input example, not a universal model choice or a promised numerical result. Replace the molecule, charge/multiplicities, theory and resources together when adapting it. In the calculation cwd, write `Input_Header_A`:

```text
%mem=6GB
%nproc=4
%chk=singlet.chk
#n B3LYP/6-311G** force guess(read)

First State

0 1
```

Write `Input_Header_B` with the same formatting and resources, but `%chk=triplet.chk`, title `Second State` and final line `0 3`. Preserve the newline after each header's final line without a blank line after it. Write `geom` with the following three rows **and a blank line after the third row**:

```text
6   0.00000000    0.00000000    0.13397933
1   0.00000000   -0.92611695   -0.40193800
1  -0.00000000    0.92611695   -0.40193800

```

Create an empty `Input_Tail`. From a Bourne shell in the calculation directory:

```bash
cp temp/extract_energy_SCF extract_energy
rm -f extract_energy2
chmod +x prepare.sh runfirst.sh sub_script temp/runMECP.sh
./prepare.sh
```

Check that compilation succeeded and produced `MECP.x`, `ProgFile` and executable `runMECP.sh` before continuing. Preparation does not reliably stop on every failed shell command.

```bash
./runfirst.sh
```

This creates `Job0_A.gjf/.log` and `Job0_B.gjf/.log` and initializes the two checkpoints, removing `guess(read)` only from these first generated inputs. Before starting optimization, inspect both logs for normal termination, the intended state, one usable SCF energy and a complete force block; verify both checkpoint files exist. Do not restore `guess(read)` in the first jobs or remove it from the headers. Then:

```bash
./runMECP.sh
```

The csh driver evaluates both states at each common geometry, passes their energies/forces to `MECP.x`, updates `geom` and generates the next Gaussian inputs. It moves completed inputs/logs into `JOBS/`. Its default limit is 100 iterations. Inspect the final report even when the shell command returns successfully.

## Assess and hand off the result

Success requires the final `ReportFile` block to contain **all five YES flags** and `The MECP Optimization has CONVERGED at that geometry`. A small energy gap alone is insufficient. Default thresholds in this snapshot are:

| Report quantity | Threshold (strictly less than) |
|---|---:|
| Maximum / RMS effective gradient | 0.0007 / 0.0005 Hartree/Å |
| Maximum / RMS proposed displacement | 0.004 / 0.0025 Å |
| Absolute state energy difference | 0.00005 Hartree |

These are optimizer tolerances, not estimates of electronic-structure accuracy. The gradients tested are the combined MECP effective gradient, not either individual surface's stationary-point gradient.

After convergence, `geom` is the crossing geometry in the original atom order and Å units. `ab_initio` contains state A and B electronic energies in Hartree and per-atom entries under “Gradient” labels. Those entries actually retain **Gaussian forces in Hartree/Bohr**; the Fortran code reverses their sign and converts units internally. Do not negate or rescale them before the optimizer reads them.

Use `ReportFile` for the energy pair, final gap, convergence quantities and geometry history; `JOBS/JobN_A.log` and `JOBS/JobN_B.log` establish the actual electronic solutions. Inspect state character and spin diagnostics as appropriate to the supplied states: checkpoint reuse follows an SCF solution and does not guarantee the globally lowest state of that multiplicity. `traj.xyz` records evaluated geometries, beginning with the starting geometry. During a failed or interrupted search, `geom` can already contain the next proposed geometry, while `ab_initio` still belongs to the last evaluated one. Do not pair them as a converged result.

Deliver the converged `geom`, state definitions and model settings, final energies and absolute gap, final convergence block, Gaussian revision and relevant logs/checkpoints. If the calculation ends without convergence, report an unconverged search and retain the last evaluated artifacts separately from the proposed geometry. Neither an iteration limit nor file existence establishes success.

For SCF failures, interruptions, oscillation or a changed iteration limit, follow [recovery and basis details](references/basis-and-recovery.md). Multiple nearby crossings and nearly parallel surfaces can prevent locating the desired crossing; try a scientifically justified alternative starting structure in a separate calculation. An ordinary frequency calculation on one surface does not validate MECP vibrational character or provide a generally valid crossing free energy.
