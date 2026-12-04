# Select interaction regions

Read this for XYZ intermolecular filtering or spatial restriction in either density mode. Keep the common calculation, output handling and visualization from [the 4.2 route](../nciplot-4-2.md). At the pinned commit, automatic interaction filtering is supported here only for XYZ. The WFN/WFX filtering branch skips classification of retained grid points; do not use its INTERMOLECULAR, FRAGMENT or LIGAND options to claim intramolecular regions have been removed.

## Between separately supplied molecules

For two prepared XYZ files in their common complex coordinate frame, use:

```text
2
partnerA.xyz
partnerB.xyz
ONAME pair
OUTPUT 3
FINE
INTERMOLECULAR
```

Invoke `nciplot pair.nci > pair.out 2> pair.err` from the directory containing these files. Outputs have prefix `pair`, preserving the `ONAME` case. Each file is a fragment by default; NCIPLOT discards points dominated by a single fragment. `INTERCUT` defaults to `0.95 0.75` and controls the intermolecularity thresholds. Retain these defaults unless the analysis supplies a reason to change them; report any change.

Supply the XYZ partners in their intended relative positions; do not independently center or rotate them. For electronic-density inspection of those contacts, use the main single full-complex WFN/WFX route without interaction filtering, optionally with the spatial box below. Do not substitute XYZ filtering for a requested filtered electronic-density result: the promolecular approximation changes the result meaning.

`INTERMOLECULAR` with only one default fragment fails with `not enough fragments for intermolecular`. It is inappropriate for an intramolecular agostic contact.

## Explicit fragments within XYZ

For a single XYZ containing multiple partners, define the scientifically intended groups with one block per fragment. The following is a complete input template for an already prepared six-atom geometry whose partners occupy rows 1–3 and 4–6:

```text
1
pair.xyz
ONAME pair
OUTPUT 3
FINE
FRAGMENT
1 1 2 3
END
FRAGMENT
1 4 5 6
END
```

The first integer on a fragment row is the 1-based file number; subsequent integers are 1-based atom indices in that file, excluding its atom-count and comment lines. Replace the groups with the actual partner atoms, assigning the intended partners completely without overlap. A block can contain additional rows (each starting with a file number) before `END`. In this version, `FRAGMENT` itself enables intermolecular filtering and replaces the automatic per-file grouping. This is an XYZ selection route, not a way to partition a full-complex wavefunction into fragment wavefunctions.

## A spatial subset without changing the density model

For a region centered at x/y/z, add `RADIUS x y z r`, all in angstroms. The pinned implementation constructs a box from center minus r to center plus r along each axis; it is not a spherical mask. Use coordinates from the same frame as the input. It can focus on an intramolecular contact while retaining intramolecular interactions. For a selected molecule among multiple XYZ input files, `LIGAND n r` selects input file number n with margin r (angstroms) and automatically enables intermolecular filtering. It requires multiple fragments and is unsuitable for retaining intramolecular contacts. These restrictions can hide other contacts; include the selection in the result description.

After selecting a region, verify its coverage and the applicable density/cutoff settings before interpreting an empty display. Changing a filter changes the set of reported regions, not the underlying supplied molecular geometry.