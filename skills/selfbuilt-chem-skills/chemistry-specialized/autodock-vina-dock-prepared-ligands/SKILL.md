---
name: autodock-vina-dock-prepared-ligands
description: Prepare a curated receptor and explicit-hydrogen 3D ligand SDFs, dock into a supplied protein binding
  box with AutoDock Vina, and export ranked poses with Meeko for structural inspection.
---

# Prepare, dock and export ligand poses

Use AutoDock Vina 1.2.7 with Meeko 0.8.0 for rigid-receptor, noncovalent docking with Vina scoring. The result is a ranked set of predicted ligand poses and scores, with SDF structures that retain the ligand's bond orders.

## Environment and starting inputs

Obtain the platform-specific **Vina executable** from the [v1.2.7 release](https://github.com/forlilab/AutoDock-Vina/releases/tag/v1.2.7). Put it on PATH as `vina` or substitute its full executable path in the commands. Installing the Python `vina` package alone does not install this CLI.

Use Meeko **0.8.0** in a Python **3.10 or later** environment; Python 3.11 or 3.12 is suitable for its ProDy reader. Follow the official [Meeko setup instructions](https://github.com/forlilab/Meeko/blob/v0.8.0/docs/source/installation.rst) and [release page](https://github.com/forlilab/Meeko/releases/tag/v0.8.0). Required dependencies include NumPy, SciPy, RDKit, Gemmi and tqdm; **ProDy is also needed for the `-i` receptor command below**. Meeko's pip package does not resolve these dependencies automatically. After preparing those dependencies, install the pinned package with `python -m pip install meeko==0.8.0`. Its installed console commands are `mk_prepare_receptor.py`, `mk_prepare_ligand.py` and `mk_export.py`; use the active environment's executables.

| Supplied input | Contract |
|---|---|
| `receptorH.pdb` | Curated protein coordinates, with intended hydrogens/protonation, residue identities, alternate locations and retained components already decided. |
| `ligand.sdf` | One ligand with correct bonds, stereochemistry, chosen protonation/tautomer state, **all hydrogens present as atoms**, and 3D coordinates. |
| Binding box | Center `(CX, CY, CZ)` in the receptor coordinate frame and full dimensions `(X, Y, Z)`, all in **angstroms**, not grid-point counts. |

Receptor repair, ligand state selection and generating missing ligand 3D coordinates are external preparation. This workflow performs PDB/SDF-to-PDBQT preparation itself. Flexible or covalent docking, simultaneous ligand docking, specialized metal parameterization and crystal-reference RMSD validation need other protocols.

## Prepare one receptor and one ligand

Work in a calculation directory containing the supplied files; all relative paths below resolve there. Use distinct directories or basenames for separate calculations. The following box values illustrate the upstream 1IEP example: replace them with the supplied site's dimensions and center. `32` is an adaptable search-effort example, not a universal convergence criterion.

```sh
mk_prepare_receptor.py -i receptorH.pdb -o receptor -p -v --box_size 20 20 20 --box_center 15.190 53.903 16.917
mk_prepare_ligand.py -i ligand.sdf -o ligand.pdbqt
```

The first command writes `receptor.pdbqt`, `receptor.box.txt` (Vina configuration) and `receptor.box.pdb` (box visualization). Check that the box covers the intended binding site in the receptor frame. For a PDB input without ProDy, replace `-i receptorH.pdb` with `--read_pdb receptorH.pdb`.

Keep biologically required waters, cofactors and ions according to the supplied receptor model. If curated residue exclusions still need applying during preparation, use the [residue-selection reference](references/residue-selection.md); do not discard unrecognized residues merely to make preparation succeed. Resolve residue-template or missing-atom errors against the curated model before docking.

The second command writes `ligand.pdbqt`. Preserve its `REMARK SMILES` and associated index-mapping remarks through docking: Meeko uses them later to recover chemistry. Small-molecule PDB input and generic PDBQT-to-SDF conversion cannot reliably supply that bond-order information.

## Dock, export and inspect

```sh
vina --receptor receptor.pdbqt --ligand ligand.pdbqt --config receptor.box.txt --scoring vina --exhaustiveness 32 --out poses.pdbqt
mk_export.py poses.pdbqt -s poses.sdf
```

Vina computes its grids internally for this scoring function; AutoGrid/AD4 map generation is unnecessary. Save the terminal output, including the actual random seed and score table, alongside the commands, tool versions, inputs and box. For a planned repeated run, `--seed INTEGER` sets an explicit seed; record the chosen integer and search settings.

`poses.pdbqt` contains ranked docking models. Meeko writes one SDF record per exported Vina pose, in pose order, and stores available score data under the SDF `meeko` property as JSON (`free_energy` is the docking score). Retain the original PDBQT and terminal table as the rank/score record. Open `poses.sdf` with the original curated receptor in a molecular viewer, preserving the coordinate frame, to inspect placement and chemical contacts. Export restores bond orders but calculates omitted carbon-bound hydrogen positions with RDKit; those positions are not all optimized docking coordinates.
## Several independent ligands

Reuse the same receptor and box. For separate one-ligand SDFs, repeat the ligand preparation, docking and export commands with unique ligand/output names. For a multi-record SDF, prepare individual PDBQTs first:

```sh
mk_prepare_ligand.py -i library.sdf --multimol_outdir ligands
```

Inspect preparation messages and map the generated filenames back to the input records; failed preparations must remain recorded as failures. Create an output directory `poses` before docking. Use actual generated names in place of `ligA` and `ligB` in this two-ligand example; explicit filenames avoid shell-dependent wildcard expansion:

```sh
vina --receptor receptor.pdbqt --batch ligands/ligA.pdbqt --batch ligands/ligB.pdbqt --config receptor.box.txt --scoring vina --exhaustiveness 32 --dir poses
mk_export.py poses/ligA_out.pdbqt -s poses/ligA_out.sdf
mk_export.py poses/ligB_out.pdbqt -s poses/ligB_out.sdf
```

`--batch` docks ligands sequentially, independently. Passing several files to `--ligand` instead requests simultaneous docking and changes the scientific problem. Batch output is `<ligand_basename>_out.pdbqt`; duplicate names receive an index. Export each actual output filename and keep its ligand identity attached to scores and poses.

## Read the results and handle failures

- The terminal `affinity` is a scoring-function prediction in kcal/mol. More negative scores rank better under the same scoring setup; they do not measure experimental affinity, inhibition or selectivity. Do not compare Vina and AD4 scores as one scale.
- `rmsd l.b.` and `rmsd u.b.` are distances from the best predicted mode for this invocation. They are not RMSDs against a crystal reference and do not validate accuracy.
- The default maximum is nine output modes (`--num_modes 9`), with a default score window of 3 kcal/mol (`--energy_range 3`). Filtering and pose diversity can yield fewer modes. The returned set is not an exhaustive inventory of binding configurations. Increased exhaustiveness improves search effort without certifying the answer.
- Treat preparation errors, a missing/no-pose docking output or an empty SDF as an incomplete calculation, not evidence of nonbinding. Check command status and messages before using each downstream file; prevent an older output from being mistaken for a new result.
- Meeko export warnings such as `molecule ... not converted to RDKit/SD File` indicate missing structures even if some records were written. Missing SMILES/mapping remarks require re-preparation and re-docking from the original ligand; guessing bonds cannot repair a chemically faithful export.

Deliver the prepared receptor and box, each ligand PDBQT, raw docking PDBQT, exported SDF, terminal output and a compact ligand/pose/score inventory. Report failed ligands separately so a partial batch is not presented as complete coverage. Review poses in their receptor context; scoring and finite stochastic search remain approximate.
## Already prepared PDBQT inputs

When chemically checked receptor/ligand PDBQT files are already supplied, skip SDF/Meeko preparation and use [direct docking](references/prepared-pdbqt.md). Keep the same pocket, receptor-state and scoring assumptions. Preparation performed twice is not an improvement, and a docking score is not a measured affinity.
