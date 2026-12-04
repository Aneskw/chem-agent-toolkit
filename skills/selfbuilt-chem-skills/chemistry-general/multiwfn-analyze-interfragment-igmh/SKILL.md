---
name: multiwfn-analyze-interfragment-igmh
description: Generate and inspect wavefunction-based IGMH interaction regions with Multiwfn, with explicit fragment
  selections, cube/VMD visualization and optional atomic-pair contribution analysis.
---

# Fragment-based IGMH interaction analysis

Use Multiwfn's wavefunction-based IGMH analysis to locate interaction regions between specified fragments. The recurring decision is the partition: atoms placed in the same fragment contribute to intrafragment features, while atoms placed in different fragments contribute to interfragment features. Results describe density features, not interaction energies or reaction causality.

## Environment and supplied inputs

Target **Multiwfn 2026.11.29**, with its matching manual. Obtain the full Windows 64-bit or Linux GUI binary package at the [official download page](http://sobereva.com/multiwfn/download.html). On Windows, extract the package and retain its runtime files. Linux requires the graphical libraries and stack configuration documented in [manual §2.1.2](http://sobereva.com/multiwfn/manual/), including Motif/libXm and OpenGL. The noGUI build cannot deliver the promised plots and native views. Read the supplied license and citation instructions; the manual's English support forum is http://sobereva.com/wfnbbs.

Required inputs:

- A compatible **whole-system wavefunction at the intended geometry**, such as `.fch`/`.fchk`, `.mwfn`, `.wfn`, `.wfx` or `.molden`, containing the Gaussian-type-function information needed to evaluate density derivatives. Wavefunction calculation and geometry preparation are external prerequisites. An XYZ, Gaussian coordinate/output listing, or density cube alone is insufficient for this route.
- Explicit fragment lists using the **1-based atom order in that wavefunction**, plus a statement of which contacts or regions are sought. Fragments must not overlap. Keep the original wavefunction intact when analyzing only selected atoms.
- A writable analysis directory and a GUI display. Reserve separate directories for different geometries or partitions because exports use fixed filenames.

Record the geometry identity, electronic-structure method/basis, charge/spin and wavefunction provenance. For comparing structures, use a consistent preparation and map chemically corresponding atoms to each file's own ordering. A transition-state geometry can be analyzed if supplied and appropriately characterized; this workflow does not validate that stationary point.

## Choose the fragments

Use main-menu `0` to inspect the loaded structure before entering the analysis. The structure viewer's `Select fragment` tool can return indices of a connected component, but inspect its geometry-based connectivity, especially for complexes and transition structures. Use the requested chemical partition rather than blindly adopting connected components. Return to the text menu afterward.

| Analysis need | Fragment definition | Meaning of δg_inter |
| --- | --- | --- |
| All contacts among molecules | One fragment per molecule | Aggregate contacts among all selected fragments |
| One pair in a larger assembly | Two fragments containing only the two partners | Their selected interfragment features; other atoms are omitted from the fragment lists |
| One partner versus a group | Partner A as fragment 1; combine B and C as fragment 2 | A–B and A–C features; B–C is intrafragment |
| Selected intramolecular contacts | Divide the relevant regions of one molecule into two or more disjoint fragments | Features across those chosen boundaries, including any covalent bonds cut by the partition |

Lists accept ranges and comma-separated entries, for example `1-11,23-33`. Their union need not cover the entire system. Omission selects the participating atoms; it does not turn the supplied wavefunction into an isolated-subsystem calculation. With more than two fragments, δg_inter is an aggregate, not an individually resolved pair analysis. Recalculate with a two-fragment selection when a particular pair is required. A single fragment cannot give interfragment contacts.

## Calculate the common grid

Run from the intended output directory. Resolve the executable to the extracted full package; `-set` selects the settings file explicitly. Example Windows PowerShell invocation, with replaceable paths:

```powershell
Set-Location 'D:\analysis\dimer-igmh'
& 'C:\Tools\Multiwfn\Multiwfn.exe' 'D:\inputs\dimer.wfn' -set 'C:\Tools\Multiwfn\settings.ini'
```

The output directory must already exist. On a configured Linux installation the equivalent entrypoint is `Multiwfn /absolute/path/dimer.wfn -set /absolute/path/settings.ini`, launched from the analysis directory. Exports go to the launch directory, not necessarily the wavefunction directory.

For a complete documented example, load `examples\2-pyridoxine_2-aminopyridine.wfn` from the extracted distribution instead of the illustrative input above. At the successive interactive prompts enter:

```text
20
11
2
1-12
13-25
2
```

These inputs select the weak-interaction menu, **IGMH**, two fragments, their atom lists, and a medium-quality grid. The lists are valid for that bundled 25-atom example only; replace both lists and the fragment count for the actual system. Use `20 > 11`, not `20 > 10`: the latter is promolecular IGM. IGMH always evaluates sign(λ₂)ρ from the actual density.
Before committing to the grid, ensure the box encloses the contact region without clipping it. The example's `2` is a starting choice, not an accuracy guarantee: medium quality uses roughly 512,000 points over the automatically chosen box, so spacing becomes coarser for larger systems. At the grid-selection prompt:

- Use `-10` to adjust the extension distance of the automatically enclosing box, then choose its grid mode.
- Use mode `4` to specify spacing or point counts over the automatic box; follow its prompts and units.
- For a local region, mode `7` accepts two atom indices, uses their midpoint as the box center, then requests point counts and extension distances along X/Y/Z. Mode `10` offers a GUI to set box center, lengths and spacing. Cover every intended contact, including space between fragments.

Record the actual origin, dimensions and spacing reported by Multiwfn, not just the quality label. Grid spacings and extension distances use Bohr; distinguish them from Å in geometry listings. Refine spacing or enlarge the box when surfaces have holes, jagged edges or boundary truncation; confirm that the features used in a comparison persist under that change.

Keep `IGMvdwscl=0` in the selected `settings.ini` for the normal full-grid path. A positive value activates a shortcut that evaluates only overlap regions of scaled atomic spheres; it can truncate δg_inter at too small a scale and does not support complete δg or δg_intra surfaces. Do not interpret omitted grid regions as calculated absence. See manual §4.20.11 if deliberately choosing that optimization.

After calculation, keep the same session and grid for the following postprocessing operations. Closing a graph returns to the analysis menu; `RETURN`, or right-click where no RETURN control is present, closes graphical windows.

## Inspect and export

| Postprocessing choice | Action and result |
| --- | --- |
| `-1` | Display scatter plot; suboption `2` selects δg_inter versus sign(λ₂)ρ. Suboption `4` compares δg_inter and δg_intra in distinct colors. |
| `1` | Save the scatter plot as a graphic in the current directory, selecting the desired field when prompted. Use `-2`/`-3` to change inappropriate axis ranges. Retain the filename reported on screen. |
| `2` | Export scatter data as plain text in the current directory. Record the printed column definitions rather than guessing the order. |
| `4` | Open native isosurface visualization. Select δg_inter by its field label and set a positive isovalue. Enter a precise value in the Isovalue box and press Enter. |
| `3` | Export cube grids to the current directory: `dg_inter.cub`, `sl2r.cub`, `dg.cub`, `dg_intra.cub`. |

For the example, first display and save the interfragment scatter plot, then inspect the δg_inter surface, and export the cubes before ending the session. An **illustrative** initial δg_inter isovalue is `0.01` a.u.; vary it against the scatter plot and the spatial features being sought rather than treating it as a universal cutoff. Preserve all settings used for any reported view.

Native Multiwfn surfaces show spatial extent but do **not** map sign(λ₂)ρ as surface colors. Use the scatter plot for density-character information alongside the native view. Native green/blue surface colors are not an attractive/repulsive color scale. Color-mapped external rendering is outside this package's verified interface.

Keep `dg_inter.cub` (surface field) and `sl2r.cub` (sign(λ₂)ρ mapping field) **from the same calculation** together for downstream visualization. Their geometry, origin, dimensions and grid vectors must correspond; do not pair exports from different partitions or runs. `dg.cub` is the total δg field and `dg_intra.cub` is the intrafragment field. Archive the saved scatter plot/data, original atom-index lists, settings file, grid details and chosen isovalues alongside the cubes. Before another calculation, move or rename this output set to avoid overwriting it.

## Interpret the result

The scatter plot's horizontal axis is sign(λ₂)ρ, in atomic units of density, where λ₂ is the second eigenvalue of the electron-density Hessian. Negative regions indicate attractive character; values close to zero can correspond to weak van der Waals regions; positive regions indicate steric/repulsive character. The vertical δg_inter axis measures the fragment-conditioned density-gradient feature in a.u. It is not an energy axis. Strong covalent features can appear when the fragment boundary cuts a bond; neither all negative points nor all visible surfaces should automatically be called weak hydrogen bonds.

An isosurface localizes points at the selected δg_inter value. Increasing that value can remove weaker features; lowering it can reveal additional regions. An absent surface at one threshold means only that no such surface was resolved for that partition, box, spacing and threshold. Check those controls before claiming absence of an interaction. Likewise, point counts and scatter prominence depend on the sampled volume and resolution.

For comparisons, hold the chemical partition, grid resolution, isovalue and scatter-axis ranges consistent and document any necessary box differences. Discuss density character and location together with the molecular geometry; a visually larger feature or more negative density coordinate is not a calibrated interaction energy. These maps alone cannot establish which interaction causes a reaction barrier or selectivity.

If loading fails or only coordinates were read, obtain a supported wavefunction before proceeding. If graphics are unavailable, resolve the full-GUI environment to complete the plots and views. Do not silently substitute coordinate-only IGM. Interface details and further examples are in the [matching manual](http://sobereva.com/multiwfn/misc/Multiwfn_manual_2026.11.29.pdf), §§3.23.5–3.23.6 and 4.20.10–4.20.11; grid controls are in §3.6.
## Atomic-pair contributions

When numerical pair contributions are requested, read [contribution analysis](references/contributions.md). Keep its fragment partition and quantity definitions with the reported numbers. IGMH, original promolecular IGM and NCI/RDG describe different fields; their menu routes, grids and numerical contributions are not interchangeable.

For numerical menu paths in a conditional reference, confirm its documented Multiwfn build or select the named analysis in the installed interface. A menu number alone is not a stable analysis identifier across development builds.
