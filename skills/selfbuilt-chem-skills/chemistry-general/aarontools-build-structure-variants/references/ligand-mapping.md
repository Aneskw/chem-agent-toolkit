# Map a library ligand onto a coordination environment

Read this only for ligand replacement. Use the environment and XYZ preparation in SKILL.md.

## Select the center, donors, and replacement

Identify the center's 1-based coordinate position and the donor atoms of the old ligand(s) to remove. Donor indices belong to the input complex, not the replacement library file. Use `-c` explicitly for multiple metals, nonstandard centers, or uncertain automatic detection; by default AaronTools detects transition metals.

Discover exact replacement names and their denticity:

```text
mapLigand.py -ls
mapLigand.py -ls denticity:1
mapLigand.py -ls denticity:2
mapLigand.py -ls denticity:3
```

The selected donor count should equal the replacement's library denticity for one mapped ligand. Select all donor atoms of the departing ligand: mapping removes its entire connected component, not just the donor records. A new chelate can also span sites occupied by separate old ligands when all departing donors/components are intentionally selected. Check that the geometry infers those components correctly.

The 1.1 CLI may repeat a replacement ligand when too many donor sites are supplied, or try to add automatically detected donors when too few are supplied. Avoid accidental expansion by supplying the exact intended count. A denticity mismatch is a selection problem; do not rely on automatic completion.

## Map and write

For a monodentate replacement, with center 1 and departing donor 2:

```text
mapLigand.py complex.xyz -c 1 -l 2=PPh3 -o complex_PPh3.xyz
```

PPh3 in the 1.1 library has one P donor. This example requires donor 2 to identify the entire ligand intended for removal.

For a bidentate replacement, with center 1 and departing donors 2 and 15:

```text
mapLigand.py complex.xyz -c 1 -l 2,15=BPY -o complex_BPY.xyz
```

BPY has two N donor keys in the library. Both old sites must be appropriate for the intended chelating arrangement. This can replace one bidentate ligand or two deliberately selected monodentate ligands.

For higher denticity, select a name from the corresponding listing and supply the full donor list. For example, the following is a **command template**, requiring replacement of CHOSEN_NAME and all example indices:

```text
mapLigand.py complex.xyz -c 1 -l 2,15,28=CHOSEN_NAME -o complex_tridentate.xyz
```

Use this template only with a library ligand listed under `denticity:3`; extend the donor list and use the corresponding listing for a different denticity. These examples illustrate interface selection, not chemically interchangeable sites. Inspect donor correspondence and resulting orientation, especially for asymmetric or higher-denticity ligands.

AaronTools uses distinct alignment routines for one, two, and more donor keys. The CLI calls library mapping with its default internal clash reduction: monodentate rotation, clash handling, and substituent torsion adjustments. There is no `-m` flag on this CLI. Internal adjustments do not certify an optimized coordination structure.

## Output handling and failures

Keep the explicit `.xyz` destination distinct from the parent. Inspect coordination number, center identity, departing components, replacement donor contacts, stereochemistry, and residual clashes before downstream work. Higher denticity uses a geometric fit; writing a file alone does not establish a chemically suitable fit.

An unmatched ligand name/filter can produce no output without an error. Confirm the name with `-ls` and check that the expected destination was newly produced. “Differing number of key atoms,” “higher denticity,” or a traceback during automatic donor completion requires correcting donor selection and connectivity rather than accepting a partial result.

For multiple inputs or intentionally selected ligand-name filters, prevent overwrites with a unique destination per input and ligand. AaronTools supports literal `$INFILE` and `$LIGAND` substitutions:

```text
mapLigand.py complexA.xyz complexB.xyz -c 1 -l 2=PPh3 -o '$INFILE-$LIGAND.xyz'
```

Single quotes preserve these placeholders in PowerShell and Bash. This batch example is appropriate only when center 1 and donor 2 mean the intended sites in **both** inputs. Plain fixed destinations would be overwritten by later variants. Name/element filters define only a library selection, not a complete scientific ligand-screening population.
