---
name: aarontools-build-structure-variants
description: Create related molecular starting geometries with AaronTools by replacing substituents or mapping library ligands onto an existing coordination complex.
---

# Build molecular structure variants

Use AaronTools 1.1 to retain a supplied molecular framework while changing an attached group or coordinated ligand. Choose substituent mode for a fragment joined through one attachment bond. Choose ligand mode for replacement at identified coordination sites; read [Ligand mapping](references/ligand-mapping.md) for that route. Both produce starting coordinates for subsequent inspection and calculation.

## Environment and inputs

Use the Python implementation from [AaronTools on PyPI](https://pypi.org/project/AaronTools/1.1/) and its [official installation guide](https://aarontools.readthedocs.io/en/latest/tutorials/install.html). External environment preparation is:

```text
python -m pip install AaronTools==1.1
```

Use that environment's installed `substitute.py` and `mapLigand.py` scripts. Ensure its scripts directory is on PATH. If direct script launching is unavailable, pass the installed script's absolute path to that environment's Python interpreter. Do not substitute the older Perl commands.

Prepare these inputs before transformation:

- A single molecular geometry in XYZ format: atom count, comment line (possibly empty), then element and Cartesian x/y/z coordinates in angstroms. Use one structure per file and retain its original atom order.
- A chemically identified replacement site: **1-based atom positions among coordinate records**, excluding the two XYZ header lines. For ligand mode also identify the coordination center and every donor site to be replaced.
- A replacement name returned by the installed library listing. Identifier-derived structures and custom library creation are outside this workflow.

Supply chemically sensible coordinates, including the hydrogens required for the intended structure. Connectivity is inferred from geometry; crowded, dissociated, or unusual coordination structures require particular care when identifying the retained framework and departing fragment.

Run from the directory containing the XYZ file, or supply explicit paths. Choose a distinct `.xyz` destination for every variant; these commands normally overwrite that destination. Without `-o`, coordinates go to stdout.

## Substituent replacement

List available fragments, then replace an explicitly identified site:

```text
substitute.py -ls
substitute.py parent.xyz -s 7=CN -m -o variant_CN.xyz
```

Here `parent.xyz`, `7`, `CN`, and the destination are replaceable example values. This example requires atom 7 to belong to the departing fragment, such as a terminal hydrogen, and CN to appear in the library listing.

The selected atom is the start of the **departing** substituent, not the retained atom to which the new group should attach. The CLI chooses the smallest eligible fragment containing that atom. A terminal hydrogen gives an unambiguous attachment; selecting an internal atom can remove more atoms than intended. Ring replacement and fragments with multiple attachment points do not fit this route.

`-m` rotates the new substituent to try to reduce Lennard-Jones energy. It is optional and defaults off; it does not perform a quantum chemical geometry optimization.

For several independent sites in one structure, comma-separated positions apply one fragment to each site, and repeated `-s` options select different fragments:

```text
substitute.py parent.xyz -s 7=Me -s 8,9,12=NO2 -m -o variant_multi.xyz
```

Use this only when those positions are independently removable groups in the supplied parent. All targets in one invocation are resolved against the original input before modification; avoid overlapping departing fragments. To make a series, rerun from the same parent with changed fragment names and distinct destinations. If instead modifying an earlier output, identify atom positions again in that output.

## Inspect and hand off

Open each written XYZ in a molecular viewer and verify the intended group changed, the retained framework and stereochemistry are appropriate, and connectivity and contacts are plausible. For ligand mode include the donor and center checks in the linked reference. Recount/reidentify atoms before using output indices in a later command: replacement can change atom count and order.

A successful write establishes a coordinate transformation, not an optimized structure, conformer ensemble, energy ranking, or validated catalytic model. Record the parent path, site selection, fragment name, and whether clash reduction was requested alongside the output paths. Downstream optimization and scientific validation are separate work.

A lookup exception indicates an invalid atom or fragment selection. A “could not determine a suitable group” or “one point of attachment” error requires revisiting the departing fragment and inferred connectivity; changing the index blindly can replace the wrong framework.
