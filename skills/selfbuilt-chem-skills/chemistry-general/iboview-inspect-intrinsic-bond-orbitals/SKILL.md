---
name: iboview-inspect-intrinsic-bond-orbitals
description: Generate and inspect intrinsic bond orbitals from an ORCA wavefunction in IboView, including orbital localization and atomic electron contributions. Use when an existing wavefunction should be analyzed without recomputing it.
---

# Inspect intrinsic bond orbitals from an ORCA wavefunction

Convert a saved ORCA wavefunction to Molden, localize it through IboView's chemical-analysis-only operation, then inspect orbital shapes together with their contributions on selected atoms. Use the same path for a two-center sigma bond or a multicenter pi orbital; change the selected atoms and inspect the relevant orbital shapes. Geometry optimization and generation of the electronic state are external preparation. This workflow analyzes that supplied state; it does not run IboView's embedded Kohn-Sham calculation.

## Prepare the tools and input

Use ORCA **6.1.1** for conversion and IboView **20150427** for the Windows GUI. Obtain ORCA through the [official ORCA forum](https://orcaforum.kofo.mpg.de/) (registration and appropriate license required); see the [ORCA 6.1 manual, section 1.2](https://www.faccts.de/docs/orca/6.1/manual/_static/pdf/orca.pdf). Resolve `orca_2mkl.exe` from that installation, either by full path or PATH.

Obtain the Windows x64/SSE2 archive [ibo-view.20150427.zip](https://www.iboview.org/bin/ibo-view.20150427.zip) from the [author download page](https://www.iboview.org/_bgBqyRo.html). Extract the archive with its directory structure intact; the executable is `bin/iboview.exe`. This package uses the Windows 8+ 64-bit binary route. Have working **OpenGL 4.0** graphics drivers, as requested by the release README. IboView 20150427 uses **IBO exponent 2** by default; retain and record that setting for this path. A deliberately different exponent changes the localization prescription and must be identified when comparing results.

Required inputs:

- `sample.gbw`: a completed ORCA wavefunction readable by the selected converter, containing the geometry, basis and orbitals of interest. Keep its ORCA input/output to identify the method, basis, charge, multiplicity and convergence. Do not assume arbitrary older GBW files are compatible.
- The atoms or chemical region to inspect, mapped to the imported structure. Example names such as `sample` and atom labels in a report are replaceable; the electronic state and atom mapping are scientific inputs.

The main results are IBO datasets and partial charges inside IboView, rendered orbital surfaces, and a record of selected atoms, orbital designations and individual contributions. The converted `sample.molden.input` is the portable wavefunction handoff; a cube file or an XYZ geometry alone does not provide this handoff. Molden import in this release holds one geometry per file.

## Convert, import and localize

1. Work in the directory containing `sample.gbw`. In PowerShell, with the ORCA installation on PATH:

   ```powershell
   Set-Location 'D:\analysis\sample'
   orca_2mkl sample -molden
   ```

   Replace the directory and basename. Pass `sample`, without `.gbw`. The expected output in this directory is `sample.molden.input`. If the converter is outside PATH, use PowerShell's call operator with its full executable path, for example `& 'C:\ORCA_6.1.1\orca_2mkl.exe' sample -molden`. Resolve that illustrative installation path to the actual installation.

2. Launch `bin/iboview.exe` from the extracted archive. Drag `sample.molden.input` into its window. Confirm that the imported geometry and orbital datasets correspond to the intended molecule and state. Preserve `sample.gbw` and `sample.molden.input` together.

3. Press **Ctrl+Enter** to open the computation dialog. Select **chemical analysis only**, with **no Kohn-Sham calculation**, then confirm. This computes partial charges and IBOs from the imported wavefunction. Do not accept the geometry-only tutorial's default Kohn-Sham computation: it would analyze a newly computed state. Inspect the calculation log using the **...** button and resolve any import/analysis error before interpreting the datasets.

4. In **Data Sets**, double-click a resulting IBO dataset to toggle its rendering. Distinguish the newly localized IBOs from the originally imported orbitals; rendering the imported canonical orbitals alone is not an IBO analysis.

## Find and interpret contributions

Left-click an atom, then hold **Shift** while clicking further atoms to select a group. Right-click one of the selected atoms and choose **Find Orbitals...**. The dialog lists orbitals with significant contributions on that selection:

| Column | Meaning |
| --- | --- |
| First | Accumulated charge of that orbital on the selected centers |
| Second | Orbital designation; record it exactly as displayed |
| Third | Individual atomic partial charges for that orbital; inspect this column as well as the accumulated value |

For example, to inspect a proposed C-B sigma bond, select the mapped C and B atoms, find contributing IBOs and double-click candidate rows to render them. For a proposed four-center pi orbital, select all four mapped centers and repeat. Assess its spatial orientation and the individual contributions across those centers. A high accumulated contribution on a group alone does not show how evenly it is shared. Read these values as electron contributions assigned to atoms **for that orbital**, in electron units (e), rather than as each atom's net molecular charge. Keep the imported occupation/spin information when interpreting electron counts; do not assume every orbital represents a two-electron bond.

Record the wavefunction filenames, method/basis/state, IBO exponent, selected atom mapping, orbital designations, individual contributions, accumulated values and shape assignments in the analysis handoff. Preserve representative views with the rendering settings used. Claim sigma, pi or multicenter character only for the orbitals and centers examined; this inspection does not independently determine a unique bond order or an interaction energy.

For faster exploration, set **Render: Orbitals/Surfaces / Resolution** to about **10 points/angstrom**. The release recommends **20 points/angstrom** for publication graphics. Resolution controls surface construction, not the charge decomposition. If overlapping transparent surfaces show artifacts, increase **Depth Layers**. Keep the same surface settings when visually comparing orbitals. See the [author Picture Guide, sections 3-4](https://www.iboview.org/_bldUPAt.html) for the dialogs and column layout.

## Resolve incomplete results

- **No converted file:** inspect converter diagnostics and confirm the cwd, basename and readable GBW. An XYZ file cannot substitute for the missing basis/orbital data.
- **Import or analysis failure:** the release includes a sanity check for nonorthogonal occupied orbitals to detect broken imports. Investigate the conversion and basis/orbital representation if this fails; a rendered geometry alone does not validate the wavefunction import. Do not resolve it by recomputing a different wavefunction inside IboView.
- **No matching rows:** Find Orbitals shows significant contributions on the current selection. Recheck selected atoms, successful IBO analysis and the available datasets before reporting an empty result. An empty filtered list is not proof of absent bonding. Record any contribution or printing threshold used; a printing cutoff is not a universal criterion for absent bonding.
- **Window fails to start or render:** check the graphics driver/OpenGL requirement and that the extracted binary distribution remains intact before attempting the chemical analysis.
