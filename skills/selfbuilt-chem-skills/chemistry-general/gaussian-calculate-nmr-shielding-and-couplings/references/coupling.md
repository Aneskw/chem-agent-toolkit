# Nuclear spin-spin coupling modes

Read this when couplings are requested. Keep the environment, optimized-geometry preparation, atom mapping, solvent choice and run command from SKILL.md. Coupling is available only for HF or DFT; do not append SpinSpin to an MP2 shielding job.

## Select a route

| Need | NMR options |
| --- | --- |
| Shielding plus ordinary couplings | `NMR=(GIAO,SpinSpin)` |
| Two-step coupling treatment with an improved Fermi-contact basis | `NMR=(GIAO,SpinSpin,Mixed)` |
| Couplings restricted to a selected atom set | Add `ReadAtoms` to either option list and supply its separate input section |

Mixed automatically uncontracts and augments the user basis with tight core polarization functions for the Fermi-contact contribution in step one. Step two computes the other three coupling contributions with the unmodified route basis, and its final reported coupling totals incorporate the first step's Fermi-contact term. Let Gaussian perform both steps; do not manually add the first-step contribution to those totals. This treatment is especially relevant to typical valence-oriented basis sets. It does not establish general agreement with experiment or eliminate basis sensitivity.

For all-atom Mixed coupling from a supplied optimized checkpoint, copy `optimized.chk` to `coupling.chk` in the job directory and write `coupling.gjf`:

```text
%chk=coupling.chk
%mem=4GB
%nprocshared=4
#p B3LYP/6-31G(d) NMR=(GIAO,SpinSpin,Mixed) Geom=AllCheck

```

Use the supplied HF/DFT method/basis in place of this illustrative choice and add the supplied SCRF options when needed. For ordinary coupling, remove only `Mixed`. Run:

```bash
g16 < coupling.gjf > coupling.log
```

Mixed produces two job steps. Require completion of the second step and its final total coupling tables, rather than accepting a completed first step as a finished result.

## Select atoms

`ReadAtoms` restricts the coupling calculation to a set of atoms; it does not delete atoms from the molecular electronic structure. The set starts empty. Supply a nonempty list in a separate blank-line-terminated section. Atom numbers refer to the complete molecule, not positions within this selection.

For example, with an optimized checkpoint having at least three atoms, the following complete input selects atoms 1–3:

```text
%chk=coupling.chk
%mem=4GB
%nprocshared=4
#p B3LYP/6-31G(d) NMR=(GIAO,SpinSpin,Mixed,ReadAtoms) Geom=AllCheck

atoms=1-3

```

Create `coupling.chk` by copying the supplied checkpoint before this job too. Replace the atom list for the desired pairs. With explicit coordinates, place the same section **after** the blank line ending the molecule specification.

Lists allow comma/space-separated numbers, ranges and element types. Operations apply in sequence: `atoms=3-6,17 notatoms=5` selects 3, 4, 6 and 17; `atoms=C N notatoms=5` selects carbon and nitrogen atoms except atom 5. Use the source atom map to choose the list. A pair outside the selected set is uncomputed; do not report it as zero.

## Preserve isotope identity

J depends on the job's isotopes, including defaults when no isotopes are supplied. Record whether isotopes were explicitly set or inherited/defaulted. Do not describe J as isotope independent.

For explicit isotope control, use the coordinate-input path in SKILL.md and annotate the relevant atom labels with `Iso=n`. For instance, replace a carbon label by `C(Iso=13)`, retaining that atom's optimized coordinates and its position in the input. Integer n identifies the isotope mass number; Gaussian uses the corresponding exact isotopic mass. The syntax below is an **atom-line excerpt**, not a complete input:

```text
C(Iso=13) 0.0 0.0 0.0
```

The coordinates here only illustrate the syntax. Apply the annotation to the actual supplied optimized structure. Do not add a new coordinate section to a `Geom=AllCheck` job to override isotopes: use explicit geometry when changing them. See [Molecule Specifications, Nuclei Properties](https://gaussian.com/molspec/) for the official nuclear parameter interface.

## Read coupling results

Find the final `Total nuclear spin-spin coupling K (Hz):` and `Total nuclear spin-spin coupling J (Hz):` tables. The official NMR reference distinguishes:

- **K:** isotope-independent coupling values, using the output's printed label/units.
- **J:** coupling values for the job's specific isotopes, in Hz.

Both are lower-triangular isotropic pair matrices. Read atom numbers from the column headers and row labels, including new column blocks in larger outputs. Preserve the sign. Gaussian's `D` exponent notation is equivalent to `E` notation when converting text to numeric values. If creating a full symmetric matrix, mirror only computed off-diagonal entries; retain uncomputed pairs as missing. The printed diagonal zeros are not self-coupling measurements.

Return `coupling.log` and a pair-indexed table such as `couplings.csv`:

`atom_i, atom_j, structure_id_i, structure_id_j, isotope_i, isotope_j, K_printed_Hz, J_Hz`.

Keep explicit/default isotope provenance in the report if exact defaults were not resolved from the job records. Preserve original atom indices after a ReadAtoms selection. Report the selected atom set and whether Mixed was used; component tables preceding the totals are not additional total couplings. If shielding is also requested, extract it with the labels and geometry-frame handling in SKILL.md, retaining the job-step identity when multiple shielding blocks occur.

Missing final tables after an error or an unfinished Mixed job mean no completed coupling result. A restricted calculation provides no coverage for excluded pairs. Couplings do not by themselves assign experimental peaks.

Source lookup: [Gaussian NMR options and output examples](https://gaussian.com/nmr/).