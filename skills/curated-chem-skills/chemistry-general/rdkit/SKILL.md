---
name: rdkit
description: "Analyze and transform molecular structures with RDKit. Use for SMILES/SDF validation, descriptors, fingerprint similarity, SMARTS filtering, scaffold clustering, reaction enumeration, 2D drawing, 3D conformers, and explicit structure standardization or stereochemistry checks."
license: See SOURCES.md for source licenses.
allowed-tools: Read Write Edit Bash
---

# RDKit cheminformatics

Requires Python with RDKit (`python -m pip install rdkit`). Bundled CLI examples use the 2026 RDKit API. Run paths relative to this package directory.

## Workflow

1. Retain source IDs and original structures. Parse and sanitize; report invalid/empty records.
2. Set the structure policy for salts, charges, tautomers and stereo. The bundled scripts calculate/search the supplied structures without implicit standardization.
3. Choose the calculation: a named descriptor schema, a configured fingerprint, a SMARTS query, a reaction template, or conformer settings.
4. Inspect failed rows, product sanitization and optimization status; preserve source IDs in exports.

## Ready-to-run scripts

Input is headerless `.smi`/`.smiles`/`.txt` (SMILES then optional name), `.sdf`, or `.mol`. SDF source IDs are record numbers; SMILES source IDs are physical line numbers. Invalid records are skipped with stderr messages. CXSMILES stereo groups are retained in SMILES output.

```bash
python scripts/molecular_properties.py --file molecules.sdf --output properties.csv
python scripts/similarity_search.py "CCO" molecules.smi --method morgan --radius 2 --bits 2048 --chirality --threshold 0.7 --output hits.csv
python scripts/substructure_filter.py molecules.sdf --pattern "[CX3](=O)[OX2H1]" --output acids.sdf --report matches.csv
```

- **Properties:** average MW, exact mass, formula, logP, TPSA, donor/acceptor and ring counts, QED and explicit screening rules. The CSV records the RDKit version.
- **Similarity:** Morgan, RDKit, MACCS, atom-pair or torsion fingerprints; Tanimoto, Dice or cosine. Use one valid query molecule. MACCS has 167 positions; the `--bits` setting applies to other methods. Chirality is supported for Morgan, atom-pair and torsion fingerprints.
- **Substructures:** include/exclude SMARTS with match-any or match-all inclusion. Read `--help` for named motif groups. The historical `pains` option contains five illustrative motifs; use RDKit `FilterCatalog` with its full PAINS catalog for catalog screening.

## Further workflows

| Need | Reference |
| --- | --- |
| Molecular I/O, sanitization, stereo, descriptors, reactions, drawing, hashes, pharmacophores | [Core capabilities](references/core_capabilities.md) |
| Scaffold clustering, reaction enumeration and converged conformer generation | [Workflow recipes](references/workflows_and_best_practices.md) |
| Descriptor definitions and individual function names | [Descriptor reference](references/descriptors_reference.md) |
| Functional-group SMARTS and match semantics | [SMARTS patterns](references/smarts_patterns.md) |
| Module/function lookup | [API reference](references/api_reference.md) |

For 3D structures, add hydrogens, embed with a fixed seed, inspect embedding failures and force-field convergence, then export the intended conformer. Reaction SMARTS produce graph transformations: sanitize products, deduplicate with the selected stereo policy, and retain reactant/product-group IDs. Report screening rules as structural filters and docking inputs as prepared coordinates.

[Sources and licenses](SOURCES.md). [Official RDKit guide](https://www.rdkit.org/docs/GettingStartedInPython.html).
