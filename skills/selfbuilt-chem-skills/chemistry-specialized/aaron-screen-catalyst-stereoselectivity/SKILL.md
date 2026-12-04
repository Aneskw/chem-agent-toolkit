---
name: aaron-screen-catalyst-stereoselectivity
description: Screen related catalysts with AARON when a suitable transition-state template library and Gaussian HPC environment are available; obtain optimized TS ensembles, thermochemistry, and predicted stereoselectivity.
---

# Catalyst screening with AARON

AARON constructs analogous catalyst structures from supplied TS templates, manages Gaussian optimization/frequency jobs, searches substituent conformations, and summarizes stereochemical ensembles. Select this workflow when the reaction pathway and outcome assignments are already defined. Missing reaction templates and additional mechanistic pathways require external scientific preparation.

## Environment and inputs

Use AARON commit `3d160de795f1704302c74667efc41920b4ec3f87` with **Perl** AaronTools commit `ed5024e1707ac85127388de4469092024571710a`. This driver requires Gaussian09 or Gaussian16, Perl with Math::Vector::Real and Math::MatrixReal, and PBS/Moab/Torque, Slurm, SGE, or LSF access. Run it on a login/submission node where the scheduler commands are available.

For acquisition and a first cluster configuration, read [cluster setup](references/cluster-setup.md). An existing installation must already have `QCHASM`, `PERL_LIB`, `QUEUE_TYPE`, a site-specific `template.job`, and `.aaronrc` configured. The executable is `$QCHASM/Aaron/bin/Aaron`, normally on PATH.

| Input | Required meaning |
|---|---|
| `reaction_type`, `template` | Select the reaction library and template directory, such as `$QCHASM/Aaron/TS_geoms/Allylation/NN-dioxide`. |
| TS library | Coordinate files and upstream metadata defining ligand, constraints, and stereochemical outcomes. Preserve their structures and metadata. |
| `&Ligands` block | Catalyst names and edits using **1-based ligand-only numbering**, not whole-complex numbering. |
| Calculation settings | Explicit molecular charge/multiplicity, method/basis, solvent, temperature, and site resource choices appropriate to the supplied chemistry. |

Check the template readme and its `Structures` inventory before choosing it. The bundled Allylation/NN-dioxide family assumes a **C2-symmetric ligand**. An asymmetric ligand or a different reaction may require additional supplied templates; changing a library keyword does not establish mechanistic coverage.

## Run a substituent screen

Use one driver per working directory, outside `$QCHASM` and personal library directories. Do not nest one AARON run beneath another. In a new working directory, save the following as `screen.in`:

```text
reaction_type=Allylation
template=NN-dioxide
charge=1
mult=1
low_method=PM6
method=b97d
denfit=true
basis=6-31G
solvent=gas
temperature=298
&Ligands
CatF: 18=F 21=F
CatPh: 18=Ph 21=Ph
&
```

This is an adaptable benzaldehyde allylation example: it replaces ligand hydrogens 18 and 21 with library fragments F or Ph. The full template includes five R and five S TS structures. The similarly named `NN-dioxide_example` contains only four structures and is intended for shortened demonstrations.

The charge belongs to this example system. Temperature is in K; methods, basis, gas-phase treatment, and fragment choices are illustrative, not general screening recommendations. Keep the two equivalent-site edits consistent with this template's symmetry assumption. Set processor counts and wall times in the input or configured defaults for the actual cluster.

From the directory containing `screen.in`, run:

```bash
Aaron screen.in
```

Keep the driver session alive, for example in an existing terminal multiplexer. AARON submits individual Gaussian jobs and polls them every 300 seconds by default. It creates catalyst directories mirroring the template's outcome/TS hierarchy. Gaussian `.com` and `.log` files live within those trees.

For Ph and other flexible library fragments, AARON generates conformer subdirectories and performs its hierarchical search automatically. Some conformers await other jobs; this is distinct from scheduler pending status. RMSD-detected duplicate conformers are reported as repeated and their redundant jobs may be stopped. Do not manually count repeated conformers as additional ensemble members.

## Read completion and results

The driver prints pending/running/completed states, attempts, and cycles. Attempts count restarts of a step; cycles indicate a return to an earlier step. Force/displacement convergence indicators describe individual optimizations, not completion of the entire ensemble. AARON attempts recovery from calculation errors and unwanted connectivity changes.

| Artifact | Use |
|---|---|
| `screen.log` | Driver record, parameters, and status history; appended on restart. |
| `screen_thermo.dat` | Current thermochemistry summary; rewritten at updates, including partial results while work continues. |
| `CatF/CatF_XYZ`, `CatPh/CatPh_XYZ` | Optimized coordinate exports for the corresponding catalyst. |
| Catalyst/outcome/TS trees | Individual Gaussian inputs/outputs, including conformer and step details. |
| `.status` | Driver restart state in the working directory. |

Before reporting final selectivity, account for the intended template/conformer inventory, inspect unresolved failures or skipped jobs, and confirm the expected optimizations finished. `No data yet...` means usable thermochemistry is not yet available, not zero selectivity. A summary produced during a run can omit unfinished structures.

Interpret each energy column separately:

- Relative energies are in kcal/mol; absolute values are in hartree.
- E is electronic energy; H is Gaussian's electronic-plus-thermal enthalpy at the frequency-calculation temperature; G(RRHO) and G(quasi-RRHO) use different vibrational treatments. The documented quasi-RRHO treatment uses a 100 cm^-1 crossover.
- TS rows with conformers contain effective ensemble quantities; Cf rows expose individual conformers. The ee row uses Boltzmann weighting over the available unique structures.
- For exactly two outcome groups, signed ee is positive for the first alphabetically sorted group. Thus R/S libraries use positive for R and negative for S. Check actual outcome labels before assigning a preferred product.

Report catalyst identity, temperature, selected energy/free-energy model, template coverage, completion limitations, and optimized-coordinate locations alongside ee. These are model-based selectivity predictions conditional on the supplied pathways and scientific settings; they do not measure catalytic activity.

## Optional higher-level single points

To refine electronic energies on the optimized structures, add these top-level lines before `&Ligands`:

```text
high_method=wb97xd
high_basis=def2tzvp
```

These are replaceable DFT example settings. This documented driver route uses Gaussian DFT single points. If requested from the start, the same driver manages them after the lower-level work. For an already completed run, use the restart procedure below so completed-state records do not suppress the added work.

Read primed E', H', and G' columns in the same `screen_thermo.dat` summary. E' uses the higher-level electronic energy; H' and G' add the lower-level thermochemical corrections to that energy. They are not higher-level frequency calculations.

## Resume or extend a run

For an ordinary interruption, stop only while the driver reports sleeping, then run `Aaron screen.in` again in the same directory with its files and `.status` intact. Avoid interrupting a state-file write.

Adding a new named catalyst to `&Ligands` can be followed by this ordinary restart; existing work is retained. If adding higher-level single points after completion, stop the driver, preserve the existing job files, and move `.status` aside before restarting:

```bash
mv .status .status.before-single-points
Aaron screen.in
```

Moving the state file aside implements the upstream reset procedure while preserving a backup. AARON rescans the existing calculation files and finds the new single-point work. Do not apply this reset routinely to an ordinary resume. A genuinely fresh calculation should use a separate working directory.
