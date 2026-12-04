---
name: gaussian-locate-and-validate-transition-paths
description: Locate and verify Gaussian transition structures from matched endpoints or a TS guess, then follow
  IRC paths and characterize the connected minima.
---

# Gaussian transition structures and reaction-path connectivity

Use Gaussian 16 Rev. C.02 to connect a candidate first-order saddle point to structures on either side. Choose the search from the available structures, verify its vibrational mode, and follow both IRC branches before assigning connectivity.

## Environment and prepared inputs

Use an independently licensed installation on a vendor-listed Linux x86_64 AVX2 host (for example, Red Hat Enterprise Linux 8.3). Obtain software and installation assistance through [Gaussian support](https://gaussian.com/techsupport/); follow the official [UNIX binary installation instructions](https://gaussian.com/g16/g16bin_install.pdf) and [platform matrix](https://gaussian.com/g16/g16_plat.pdf). Installation and license access are external prerequisites. These examples use a single host with CPU execution; GPUs and network parallelism are unnecessary.

In a Bourne-compatible Linux shell, initialize the installed environment as documented, replacing the paths:
```sh
export g16root=/opt
. "$g16root/g16/bsd/g16.profile"
export GAUSS_SCRDIR=/scratch/your-existing-writable-directory
```
Here the executable installation is /opt/g16. Use a persistent calculation directory as cwd for all commands below. Relative checkpoint paths resolve there. Select memory and shared processors to fit the allocation.

Prepare these inputs before starting:

| Input | Required meaning |
| --- | --- |
| Coordinates | Gaussian molecule specifications; examples use Cartesian coordinates in angstroms. Endpoint structures must contain the same atoms in the same order, including hydrogens and fragments. Establish atom correspondence before writing QST input. |
| Charge and multiplicity | One consistent electronic system for all structures and calculations. |
| Model chemistry | Supplied method, basis/ECP, solvent model, electronic state, isotope choices and numerical settings. Retain these through optimization, frequencies, IRC and endpoint characterization. |
| Starting information | Reactant/product pair, optional TS estimate, standalone TS estimate, or a verified TS checkpoint with its calculation provenance and frequency log. |

Model selection and preparation of chemically plausible structures are external scientific inputs. The workflow searches the supplied potential-energy surface; it does not establish global minima or exhaustive reaction-path coverage. For custom basis/ECP or solvent input sections, preserve the supplied definitions at every new job; consult [Gen](https://gaussian.com/gen/) and [SCRF](https://gaussian.com/scrf/) for keyword-dependent extra sections. Checkpoint geometry retrieval alone does not specify the model chemistry.

## Choose the search

| Available starting data | Route choice |
| --- | --- |
| Matched reactant and product | `Opt=QST2` |
| Matched endpoints plus TS estimate | `Opt=QST3` |
| Standalone TS estimate | `Opt=(TS,CalcFC)` |
| Verified TS checkpoint | Enter at IRC preparation only if the geometry, same-level frequency result, intended mode and model provenance are established. |

For QST2/QST3, read [endpoint search layouts](references/endpoint-searches.md). Each structure has its own title and charge/multiplicity section; the order is reactant, product, then TS estimate for QST3. Do not add `TS` to either QST route. All searches feed the common frequency and IRC steps below.

## Search and characterize the transition mode

The following is a complete illustrative standalone input, `ts.gjf`, for a planar ammonia inversion guess. Coordinates, HF/6-31G(d), resource limits and filenames are replaceable example values; this is an input example, not a calculated result. For another reaction replace the entire molecular block and use its supplied model chemistry.

```text
%Mem=4GB
%NProcShared=4
%Chk=ts.chk
#p HF/6-31G(d) Opt=(TS,CalcFC) Freq

Ammonia inversion TS guess

0 1
N   0.000000   0.000000   0.000000
H   1.000000   0.000000   0.000000
H  -0.500000   0.866025   0.000000
H  -0.500000  -0.866025   0.000000

```

Run on the prepared Linux host:
```sh
g16 < ts.gjf > ts.log
```
For QST searches use their input in place of this file. Including `Freq` requests frequency analysis after optimization at the same level and leaves its force constants in the named checkpoint. Check `Optimization completed`, convergence of the reported forces/displacements, and successful job termination. A truncated or error-terminated log is not a completed characterization.

Inspect the vibrational `Frequencies --` entries and atom-indexed displacement columns. Gaussian flags imaginary frequencies with negative values, in cm⁻¹. A first-order TS has one imaginary vibrational mode after translations and rotations are removed. Inspect its displacement pattern against the intended transformation: the inversion example should involve pyramidal inversion; a bond-changing reaction requires the corresponding atomic motion. A converged saddle with an unrelated mode is a different candidate.

Do not count the raw `Low frequencies ---` list as the vibrational mode list: it includes rotational/translational contributions. Unexpected near-zero or extra imaginary modes require checking stationary-point convergence, displacement character and numerical accuracy. Tighten the optimization and, for DFT, use an adequately accurate integration grid consistently in the optimization and frequency calculation before reclassifying a marginal result. There is no universal frequency-magnitude cutoff that proves a mode is numerical noise.

## Preserve the Hessian and follow the IRC

After the TS and intended mode pass inspection, preserve `ts.chk`. Copy it to a new working checkpoint so the IRC cannot overwrite the frequency artifact:
```sh
cp ts.chk irc.chk
```
Write `irc.gjf`:
```text
%Mem=4GB
%NProcShared=4
%Chk=irc.chk
#p HF/6-31G(d) Geom=AllCheck IRC=(RCFC,MaxPoints=30,StepSize=10,Report=Cartesians)

```
Use the same model as the verified TS. `Geom=AllCheck` reads geometry, title, charge and multiplicity from the checkpoint: omit those input sections. Keep the blank line ending the route. Include any additional sections that your other route keywords require.

`RCFC` reads Cartesian force constants from the preceding frequency calculation. An optimization-only checkpoint does not supply this frequency Hessian. If the verified TS geometry is available but usable force constants are absent, replace `RCFC` with `CalcFC` to compute the initial Hessian. This replacement does not replace frequency verification. If only coordinates are supplied, first run a same-level `Freq` job at that verified stationary geometry with a named checkpoint, then follow the normal handoff.

```sh
g16 < irc.gjf > irc.log
```

The default follows both directions in mass-weighted Cartesian coordinates, using the HPC integrator for most supported methods. The example requests up to 30 points **per direction**; the default is 10. `StepSize=10` means 0.10 Bohr; negative N specifies units of 0.01 amu½·Bohr instead. These are path-integration settings, not a guarantee of reaching minima. `Report=Cartesians` makes geometric reporting explicit; the ordinary default summary reports only energies and reaction coordinate.

For methods without analytic second derivatives, Gaussian requires explicit `GradientOnly` and normally uses EulerPC. Check [IRC method availability and options](https://gaussian.com/irc/) before using such a supplied model. Retain its required initial-Hessian treatment; do not silently change the electronic method to fit the example.

## Establish what the path connects

Read `Reaction path calculation complete` and `Summary of reaction path following` in `irc.log`, together with each branch's termination/convergence messages and path geometries. The summary energies are relative to the TS (in hartree); the TS row has zero relative energy and reaction coordinate. Forward and reverse are defined by the transition-vector phase, not by reactant/product names.

1. Match each branch's geometries to its path points. Compare atom-matched bonding and conformation along the path with the intended structures. Retain the final geometry reached on **each** branch; do not take a single final checkpoint geometry as both endpoints.
2. To create endpoint input, copy one complete Cartesian orientation table for the selected branch/point, using its printed units. For an angstrom orientation table, convert each row to `Element X Y Z` using the original atom correspondence; omit center-number/atomic-type columns and table headers. Do not concatenate coordinates from separate orientations or points.
3. Optimize each extracted geometry without a TS goal, then compute same-level frequencies. For each of `end-a.gjf` and `end-b.gjf`, use the following input layout, replacing the bracketed fields. This is a layout excerpt, not a ready-to-run molecule:
```text
%Chk=end-a.chk
#p HF/6-31G(d) Opt Freq

IRC branch A terminal structure

<charge> <multiplicity>
<Element X Y Z for every atom of branch A, in angstroms>

```
Use the actual TS model and resource settings; use `%Chk=end-b.chk` for branch B. Run each with `g16 < end-a.gjf > end-a.log` and `g16 < end-b.gjf > end-b.log`. Verify optimization convergence and no imaginary vibrational modes, resolving numerical ambiguities as above. Compare the resulting minima to the intended endpoints. Different geometries can have the same bonding, as in an inversion or conformational path.

A finite path ending at its point limit establishes only the segment traced. If it has not reached a useful basin, extend the path before claiming endpoint connectivity. Gaussian supports `IRC=Restart` to continue incomplete paths or add points; consult its [restart options](https://gaussian.com/irc/), preserve the original logs/checkpoint, and maintain the model and integration settings. A correction-step or SCF failure requires repair and continuation, not relabeling the last point as a minimum. Even with verified connected minima, one path establishes this local connection on the chosen surface, not a unique mechanism or exhaustive pathway search.

Deliver `.gjf` inputs, `.log` outputs, the preserved TS frequency `.chk`, the working IRC checkpoint, and terminal-minimum inputs/logs/checkpoints when obtained. Report the model/revision, TS imaginary frequency and mode character, branch coverage/termination, atom-matched endpoint identities and minimum-verification status. If only part of this succeeds, state the verified result and remaining gap. The summary is an electronic-energy path; it is not a free-energy profile or experimental kinetic evidence.

Use the complete supplied model chemistry in place of the illustrative HF model. QST2/QST3 endpoint preparation and direct TS guesses are alternative entry routes. Validating a TS does not by itself provide comparable free-energy barriers; those require explicit species references and thermochemistry.
