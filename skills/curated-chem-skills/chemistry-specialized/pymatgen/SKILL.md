---
name: pymatgen
description: "Validate, convert and analyze materials structures and computed data with pymatgen. Use for compositions, crystal symmetry, supercells, substitutions, slabs, XRD, phase diagrams, VASP/Q-Chem I/O, ASE interchange, and Materials Project queries."
license: See SOURCES.md for source licenses.
allowed-tools: Read Write Bash Glob Python
---

# Pymatgen materials analysis

Requires Python 3.11+. Install `pymatgen`; Materials Project queries also need `mp-api` and the `MP_API_KEY` environment variable. The CLI suite uses lazy scientific imports; `--help` and query/conversion plans work with the standard library. Run scripts relative to this package directory.

## Structure analysis

1. Identify a periodic `Structure` or nonperiodic `Molecule`. State units, coordinate mode, lattice, occupancies and oxidation-state handling. Structure coordinates default to fractional; molecule coordinates are Cartesian.
2. Validate composition/sites and inspect CIF parser warnings before converting or analyzing.
3. Report symmetry tolerances and compare a small tolerance grid when the assignment matters.
4. Transform a copy. Save parent structure and transformation parameters; check stoichiometry, volume, ordering and site properties after conversion.

```bash
python scripts/composition_structure_validator.py composition "LiFePO4"
python scripts/composition_structure_validator.py structure input.cif
python scripts/structure_analyzer.py input.cif --symmetry
python scripts/symmetry_sensitivity_report.py input.cif --symprec 0.001,0.01,0.1 --angle-tolerance 1,5
python scripts/io_conversion_plan.py --input input.cif --input-format cif --output POSCAR.new --output-format poscar --periodic --coordinate-mode direct
python scripts/structure_converter.py input.cif POSCAR.new --output-format poscar --coordinate-mode direct --allow-lossy --acknowledge-parser-warnings
```

These CLIs expose site/input limits and preserve warnings in JSON. Conversion writes a new path. Read the plan to see which properties the selected format loses. Plain Structure JSON is accepted; dynamic MSON object graphs/YAML are outside the bundled reader's formats. The minimum-distance report compares distinct sites and excludes self-images; check short lattice vectors separately.

## Thermodynamics and computed outputs

For a local phase diagram, supply total energies in eV per entry, elemental endpoints, competing phases, and a consistent energy/correction scheme. Use [the entry schema and example](references/materials_workflows.md#local-phase-diagram).

```bash
python scripts/phase_diagram_generator.py entries.json --analyze Li2O
```

For VASP outputs, check electronic/ionic convergence and retain functional, pseudopotential, spin and correction metadata before comparing energies or band gaps. Parse projected quantities only when needed. Input-generation recipes require the calculation software and its normal setup separately.

## Materials Project

```bash
# Prints a query plan; add --execute and --output for a live request.
python scripts/mp_query.py --material-id mp-149 --fields formula_pretty,structure,origins,last_updated --limit 1
python scripts/mp_query.py --material-id mp-149 --fields formula_pretty,structure,origins,last_updated --limit 1 --output mp-149.json --execute
```

Keep query fields/filters, material IDs, retrieval time, database/client versions and task origins with downloaded computed data. The CLI reads only `MP_API_KEY`, caps results, and writes a new output. See [MP API](references/materials_project_api.md) for entry corrections and mixed-functional hulls.

## Reference map

| Task | Reference |
| --- | --- |
| Correct Si primitive cell, XRD, local hull, slabs, supercells and ASE interchange | [Materials workflows](references/materials_workflows.md) |
| Compositions, lattice, structures and molecules | [Core classes](references/core_classes.md) |
| CIF/POSCAR round trips, VASP and Q-Chem parsers/writers | [I/O formats](references/io_formats.md) |
| Symmetry, neighbors, phase diagrams, band structures and DOS | [Analysis modules](references/analysis_modules.md) |
| Transformations, surfaces, defects and tracked workflows | [Transformations](references/transformations_workflows.md) |

`scripts/artifact_manifest.py` can record checksums, versions and sources for analysis files. Return the requested structures/results with units, parameters, parser warnings and calculation provenance. [Sources and licenses](SOURCES.md). [Official documentation](https://pymatgen.org/).
