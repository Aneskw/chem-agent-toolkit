---
name: aarontools-measure-steric-descriptors
description: Calculate substituent Sterimol dimensions or percent buried volume with AaronTools from prepared 3D coordinates and explicit atom selections, preserving conventions for comparisons.
---

# Measure molecular steric geometry

Use **Sterimol** for the dimensions of a substituent along its attachment bond. Use **percent buried volume (%Vbur)** for the fraction of a sphere around a defined center occupied by selected atoms. These descriptors answer different geometric questions; keep their results separate.

## Environment and shared preparation

Use **AaronTools 1.1 (Python)** from [PyPI](https://pypi.org/project/AaronTools/1.1/) with the [official setup guide](https://aarontools.readthedocs.io/en/latest/tutorials/install.html). Its declared Python requirement is >=3.5,<4; numerical dependencies are NumPy and SciPy. The published setup command can be pinned as `python -m pip install AaronTools==1.1` when preparing the execution environment.

Examples use the installed `substituentSterimol.py` and `percentVolumeBuried.py` scripts on PATH. If the shell cannot resolve them, invoke `python` with the full path to the script in that environment's Scripts/bin directory. Work in a directory containing the inputs; relative output paths resolve there. These calculations read coordinates and write descriptor tables, without optimizing or rewriting structures.

Supply prepared, chemically appropriate 3D coordinates, including the intended hydrogens, protonation state and conformer. Geometry generation/optimization is external preparation. Use a **single-frame XYZ**: atom count, comment line, then `element x y z` records in angstroms. Atom indices start at **1 for the first atom record**, excluding the two header lines. Keep an index-to-atom map. Split trajectories first: the 1.1 XYZ reader retains the last frame for these calls.

Choose the atoms and radii convention for the comparison. Hydrogens in a selected fragment/environment participate unless explicitly excluded in buried-volume mode. Conformation, solvent/counterion inclusion, radii, and center/axis definition change the descriptor. Apply the same policy across compared structures; remap indices when atom order changes.

## Sterimol: attachment-axis dimensions

For `molecule.xyz`, replace the example indices with two bonded atoms:

- `-s 7`: the first atom on the substituent side.
- `-a 1`: its directly attached parent atom, outside the substituent.

AaronTools extracts the connected fragment starting at `-s` while stopping at `-a`. It infers connectivity from geometry. Confirm that this selects the intended substituent: a ring or another connection back into the parent can make this fragment unsuitable. The axis points from the parent toward the substituent root; the parent is excluded from the measured fragment.

```sh
substituentSterimol.py molecule.xyz -s 7 -a 1 -r bondi -o sterimol.tsv
```

Read `sterimol.tsv` as a tab-separated table with columns `B1 B2 B3 B4 B5 L file`. All six dimensions are in angstroms, printed to two decimals. `-o` **overwrites** an existing file; omitting it prints to stdout.

B1 describes the minimum transverse extent from the attachment axis to the projected envelope, and B5 the maximum radial extent. B2-B4 are the sorted remaining extents opposite/perpendicular to B1. They are axis-to-envelope distances, not full diameters. L is the longitudinal extent. By default, AaronTools measures L from the root atom's rear van der Waals surface to the furthest forward projected surface; it is not simply the parent-root bond length. Retain this L convention in comparisons.

For alternate L definitions, widths at chosen L positions, or visualization vectors, read [descriptor options](references/descriptor-options.md#sterimol-options).

## Buried volume: sphere occupation

For `complex.xyz`, replace `-c 1` with the intended center atom. With this explicit single center and no target/exclusion options, all atoms except that center contribute.

```sh
percentVolumeBuried.py complex.xyz -c 1 -r 3.5 -v bondi -s 1.17 -m Lebedev -rp 20 -ap 1454 -o buried-volume.txt
```

Here `-r` is the sphere radius in angstroms, `-v` selects van der Waals radii, and `-s` scales those atomic radii. The sphere itself is not scaled. The example settings are configurable CLI defaults, not universal scientific requirements. Lebedev angular quadrature and Gauss-Legendre radial integration estimate the volume occupied by the union of the selected atomic spheres inside the central sphere. Keep `-m Lebedev` for this workflow; the 1.1 Monte Carlo implementation can bias results when selected atomic spheres leave an empty region around the center.

If other ligands, substrate, solvent or counterions must be omitted, select the intended atoms explicitly. For example, **only if the desired ligand comprises atoms 2-25**:

```sh
percentVolumeBuried.py complex.xyz -c 1 -t "2-25" -r 3.5 -v bondi -s 1.17 -m Lebedev -rp 20 -ap 1454 -o ligand-buried-volume.txt
```

`-t` includes only those atoms; `-e "1,26-30"` instead excludes selected indices, and `-e "1,H"` excludes center 1 together with all hydrogens. When supplying targets or exclusions, explicitly ensure the center is excluded: those branches do not automatically subtract it. See [descriptor options](references/descriptor-options.md#buried-volume-controls) for scans and numerical controls.

The output contains `radius\t%Vbur`: radius to two decimals and percentage to one decimal. It is already a **percentage**, not a fraction or an absolute volume. `-o` **appends**, without a reliable separator between repeated invocations: use a fresh output path per run. Omitting `-o` prints to stdout.

## Report and interpret

Deliver the table together with the input/conformer identity, atom selections, hydrogen policy, radii set, L convention or sphere radius/scale, AaronTools version, and integration settings. The table alone does not preserve all these choices. For small %Vbur differences, assess resolution sensitivity using the linked controls before claiming an ordering. Printed decimals do not establish numerical uncertainty.

A larger B5 describes greater maximum transverse reach; a larger %Vbur describes greater occupation of the chosen sphere by the chosen atoms. Neither directly predicts activity or selectivity, nor represents a conformational ensemble.

Treat exceptions, nonfinite values or an unexpected missing row as calculation failures. Resolve atom indices/connectivity and radius coverage for the selected elements before interpreting results. In cross-section mode, zero widths can signify an empty or tangent slice rather than a failed calculation; check the returned L and warnings as described in the reference.
