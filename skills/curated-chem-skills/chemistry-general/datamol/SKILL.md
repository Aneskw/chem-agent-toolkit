---
name: datamol
description: "Process molecular datasets with Datamol: validate and standardize structures, calculate descriptors and fingerprints, cluster or select diverse compounds, group scaffolds, enumerate fragments/reactions, generate conformers, and export molecular tables and images. Use for batch cheminformatics and property-model data preparation."
license: See SOURCES.md for source licenses.
allowed-tools: Read Write Edit Bash
---

# Datamol molecular datasets

Requires Python 3.11+, Datamol 0.13.0, and RDKit. Install in the task environment:

```bash
python -m pip install "datamol==0.13.0"
```

Work from this package directory or resolve the paths below against it. Each reference supplies the imports and setup for its examples.

## Workflow

1. Keep the source ID and original structure. Parse each row, record rejected rows, and keep the ID mapping through filtering and parallel computation.
2. Choose the chemical entity to analyze: full salt, parent fragment, charge, tautomer and stereochemistry. Apply only the transformations needed for the task; keep transformed and original structures separately.
3. Define the feature schema and fingerprint configuration before computing a batch. Preserve feature names and order for model inputs.
4. Select, cluster or split with source indices attached. Scaffold groups can have very different sizes; inspect split balance and chemical leakage.
5. Export SMILES plus scalar columns for portable tables; use SDF for molecules with coordinates/properties. Check row counts and structures after reading the export.

## Descriptor example

```python
import datamol as dm

records = [("a", "CCO"), ("b", "CC(=O)O"), ("c", "invalid")]
valid, rejected = [], []
for source_id, smiles in records:
    with dm.without_rdkit_log():
        mol = dm.to_mol(smiles)
    if mol is None or mol.GetNumAtoms() == 0:
        rejected.append((source_id, smiles))
    else:
        valid.append((source_id, smiles, mol))
if not valid:
    raise ValueError("No valid molecules")

# Explicit average molecular weight and RDKit H-bond counts.
properties = {"mw": "MolWt", "logp": "MolLogP", "hbd": "NumHDonors",
              "hba": "NumHAcceptors", "tpsa": "TPSA"}
table = dm.descriptors.batch_compute_many_descriptors(
    [r[2] for r in valid], properties_fn=properties, add_properties=False,
    n_jobs=1, batch_size=32,
)
table.insert(0, "source_id", [r[0] for r in valid])
table.insert(1, "input_smiles", [r[1] for r in valid])
table["smiles"] = [dm.to_smiles(r[2]) for r in valid]
table.to_csv("properties.csv", index=False)
```

Datamol's default descriptors instead use `mw` for **exact mass**, `clogp`, `n_lipinski_hbd` and `n_lipinski_hba`. Supply a positive `batch_size` when using parallel descriptor jobs. Fingerprint size is `fpSize=2048`, with radius 2 for ECFP4. `pick_diverse` returns `(indices, molecules)`; `pdist` returns a square distance matrix by default.

## Choose a reference

| Task | Reference |
| --- | --- |
| End-to-end dataset preparation, clustering, scaffold grouping, visualization | [Core workflows](references/core_workflows.md) |
| Input rejection logs, parallel work and ID-preserving selection | [Pipeline patterns](references/workflow_patterns.md) |
| Parsing, standardization, identifiers and Mol interchange | [Core API](references/core_api.md) |
| SDF/SMILES, tables, Excel/Parquet and remote I/O | [I/O contracts](references/io_module.md) |
| Descriptor meanings, screening cutoffs and image grids | [Descriptors and visualization](references/descriptors_viz.md) |
| Murcko scaffolds, BRICS/RECAP and fragment counting | [Fragments and scaffolds](references/fragments_scaffolds.md) |
| 3D generation, minimization, RMS pruning and conformer output | [Conformers](references/conformers_module.md) |
| Reaction product groups and bundled dataset/model examples | [Reactions and data](references/reactions_data.md) |

Conformer generation uses explicit seeds and force-field settings. Inspect minimization status and finite energies before using coordinates. SASA is disabled by Datamol on Windows; notebook 3D views require a widget frontend. Large all-pairs distance matrices need quadratic memory.

Return the requested dataset or structures together with the structure policy, feature/fingerprint settings, software versions and rejected source IDs. [Sources and licenses](SOURCES.md). [Official documentation](https://docs.datamol.io/stable/).
