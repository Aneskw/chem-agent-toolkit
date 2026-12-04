---
name: autodock-vina
description: "Prepare and run protein-ligand docking with AutoDock Vina or Vinardo, using Meeko for PDBQT preparation. Use to define a search box, dock individual ligands or a library, use the Vina Python API, extract pose scores, check box boundaries, and plan redocking or screening validation."
license: See SOURCES.md for source licenses.
allowed-tools: Read Write Edit Bash
---

# AutoDock Vina docking

The box, batch and score-parsing helpers require Python 3.10+. Actual docking needs the `vina` executable; ligand/receptor preparation uses Meeko. SMILES input additionally uses Molscrub's `scrub.py`. Meeko installations expose commands with or without a `.py` suffix; the batch helper recognizes both. Use the name installed in the environment for direct preparation commands. The alternative Python runner requires `vina` Python bindings and NumPy. Install software in the task environment and run paths relative to this package directory.

## Prepare and dock

1. Choose a receptor structure, resolved site and reference ligand or pocket residues. Inspect alternate locations, missing residues, cofactors, waters and protonation states.
2. Keep ligand bond orders, stereo and identity. Choose charge/tautomer states and prepare explicit-H 3D SDF, then Meeko PDBQT. See [ligand preparation](references/ligand-preparation.md) and [receptor preparation](references/receptor-preparation.md).
3. Define the box in the receptor coordinate frame. Record center, dimensions and selection; inspect the box with the receptor.
4. Dock with a fixed seed and an explicit CPU/search budget. Check the run manifest and pose files before ranking.

```bash
python scripts/dock_batch.py check
python scripts/make_box.py complex.cif --list-ligands
python scripts/make_box.py complex.cif --reference-ligand LIG --out box.txt --box-pdb box.pdb

# receptor_H.pdb is the selected/prepared receptor, with hydrogens.
mk_prepare_receptor.py -i receptor_H.pdb -o receptor -p

# From prepared SDF; a multi-molecule SDF is split into numbered records.
python scripts/dock_batch.py run --receptor receptor.pdbqt --config box.txt --ligands ligands.sdf --exhaustiveness 32 --seed 42 --workers 4 --cpu-per-job 1 --out-dir docking
python scripts/parse_vina_output.py docking/*_out.pdbqt --config box.txt --summary --out scores.tsv
```

`--dry-run` prints the batch commands. `--smiles library.smi --ph 7.4` runs Molscrub before splitting/preparing its SDF output. Keep each enumerated state linked to its parent compound. Supply prepared `.pdbqt` files to skip ligand preparation. Batch failures produce nonzero exit status and a per-ligand status record; existing result files are protected from accidental reuse.

For a standalone ligand file, use `make_box.py ligand.pdbqt --all-atoms`. Add `--min-edge 20` for a minimum edge and `--json-out box.json` for JSON box coordinates. The box helper also accepts `--residues A:100,A:101`, explicit `--center X Y Z --size SX SY SZ`, or `--chain A` for a whole-chain box. Check residue numbering and missing residues before using a pocket selection.

## Python bindings and specialized settings

```bash
python scripts/run_docking.py --receptor receptor.pdbqt --ligand ligand.pdbqt --center_x 10 --center_y 20 --center_z 30 --size_x 20 --size_y 20 --size_z 20 --scoring vina --exhaustiveness 32 --seed 42 --cpu 1 --output_dir python-docking
```

The Python runner supports a single PDBQT or `--ligand_dir`, optional `--flex_receptor`, Vina/Vinardo scoring, JSON energy breakdowns and pose export. Batch maps are computed before loading ligands to cover all atom types. AutoDock4 scoring requires separate precomputed AutoGrid maps; use the [official map workflow](https://autodock-vina.readthedocs.io/en/latest/docking_basic.html) for that route.

For Python-runner JSON output, `scripts/collect_results.py --results python-docking/docking_results.json --library_csv library.csv --output_dir ranked` joins by `compound_id` and preserves SMILES, parent/state IDs and labels in a ranked CSV. It also accepts a directory of per-ligand `*_result.json` files.

For scoring only, the official CLI accepts `--score_only` with receptor, prepared ligand and config; `--local_only` performs local optimization. Keep these results separate from a full docking search.

## Inspect and report

The parser reports affinity in kcal/mol, RMSD bounds relative to the best pose, heavy-atom count, affinity/heavy-atom and proximity to box walls. Boundary flags prompt inspection and, if needed, a larger-box rerun. Small score gaps or a narrow pose spread alone do not establish convergence; compare independent seeds and inspect poses.

Calibrate the setup with symmetry-aware redocking RMSD to an aligned crystal ligand; around 2 Angstrom is a common pose-recovery threshold. For screening, add known actives/decoys or cross-docking where available. Retain receptor preparation, ligand state, box, scoring function, seed, search settings and software versions with every result. See [scoring and validation](references/scoring-and-interpretation.md) and [troubleshooting](references/troubleshooting.md).

Return pose files and score/status tables. Interpret Vina values as empirical docking scores; compare within a consistent receptor/preparation/scoring setup. [Sources and licenses](SOURCES.md). [Official docking tutorial](https://autodock-vina.readthedocs.io/en/latest/docking_basic.html).
