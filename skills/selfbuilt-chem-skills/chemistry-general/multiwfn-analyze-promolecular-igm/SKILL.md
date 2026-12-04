---
name: multiwfn-analyze-promolecular-igm
description: Generate original promolecular IGM fields, scatter plots, isosurfaces and optional atom-pair contribution indices in Multiwfn for explicitly defined molecular fragments.
---

# Original IGM interaction analysis with Multiwfn

Use Multiwfn **2026.11.29**, main function **20**, subfunction **10**, for original promolecular IGM. The shared calculation produces total δg, interfragment δg_inter and intrafragment δg_intra. These describe interaction signatures; they are not interaction energies. The current manual recommends IGMH, or mIGM when IGMH is impractical, for improved results. Those are different methods: retain function 20/10 when original IGM is requested.

## Prepare the calculation

Obtain the Windows 64-bit binary archive and [matching manual](http://sobereva.com/multiwfn/misc/Multiwfn_manual_2026.11.29.pdf) from the [official download page](http://sobereva.com/multiwfn/download.html). Extract the archive, retaining its runtime DLLs, settings.ini and examples directory. Windows needs no further installation for this workflow. A graphical desktop is needed for direct plots. Linux users should follow manual §2.1.2 for the full binary's Motif/OpenGL and stack configuration; the noGUI binary supports field export but lacks graphical functions.

Prepare externally an optimized geometry obtained at a scientifically appropriate theoretical level. This skill does not optimize geometries or assign electronic states. Supply:

- A structure file such as `.xyz`, `.pdb` or `.mol`; use element symbols in standard XYZ files. Multiwfn loads only the first frame of a multi-frame XYZ.
- Explicit atom lists for the fragments, using the atom numbering of the loaded structure. Atoms cannot belong to more than one fragment. Omitted atoms are excluded from the calculation; check that omissions are intended.
- An interaction region to cover, and whether interfragment fields, intrafragment fields or both are needed.
- Optionally, a compatible wavefunction file such as `.fch`, `.mwfn` or `.wfn` for actual-density sign(λ2)ρ. It must describe the intended geometry and electronic state.

Coordinate-only input uses promolecular density for sign(λ2)ρ. With suitable wavefunction input, choose actual or promolecular density at the prompt and record that choice. This affects sign(λ2)ρ used in scatter plots and coloring; the original IGM δg fields remain based on promolecular density.

## Run and inspect the common core

Use a separate working directory per structure/settings combination because exports have fixed names in the **current working directory**, not necessarily beside the input. For example, in PowerShell, after creating `D:\analysis\complex-A`:

```powershell
Set-Location 'D:\analysis\complex-A'
& 'C:\tools\Multiwfn_2026.11.29\Multiwfn.exe' 'D:\inputs\complex.xyz' -set 'C:\tools\Multiwfn_2026.11.29\settings.ini'
```

Replace these paths with the actual extracted executable, settings and structure. Keep the console output, particularly loaded atom identities, fragment definitions, grid information and exported column meanings.

A documented representative example is the archive's `examples\GC.pdb` (guanine–cytosine pair). Load that file instead of `complex.xyz`, then enter the following responses **interactively**:

```text
20
10
2
1-13
14-29
2
```

These select IGM, two fragments, the two base atom ranges, and the medium-quality spatial grid. The ranges are specific to GC.pdb: replace them with inspected selections for a new structure. The response `c` can define the remaining atoms as the second fragment when that is the intended partition. Inspect any density-choice prompt when using wavefunction input; do not replay the coordinate-only responses blindly.

For two fragments δg_inter describes their interaction. With more fragments it describes the combined interactions among all selected fragments, not an isolated pair. δg_intra covers interactions within all selected fragments. A single fragment is allowed for intrafragment analysis; its interfragment field has no fragment pair to describe.
### Set a meaningful grid

At the grid prompt, medium quality (`2`) is a starting point for a small system, as in the GC example. Cover the interaction region without cutting surfaces at the box boundary. A broad box with too few points can give jagged surfaces or holes; a narrow box can hide interactions. For large systems, even a preset high-quality grid can be too coarse. The grid menu's option `4`, “Input the number of points or grid spacing in X,Y,Z, covering whole system”, permits explicit spacing. Follow the displayed units and save the resulting bounds, spacing and point counts. The general grid guidance is in manual §3.23.1, pp.296–297, as referenced by the IGM section.

Inspect the first isosurface with the grid range visible. If truncated, expand the box and recalculate; if poorly resolved, reduce spacing. For a comparison, keep fragment conventions, density source, adequate spatial coverage, spacing, isovalue and plotting ranges consistent. A preset quality label alone does not establish equal resolution between structures.

### Select results after calculation

When grid calculation finishes, the console shows integrals and the IGM postprocessing menu. Use the following routes without redoing fragment selection:

| Need | Postprocessing action | Result |
| --- | --- | --- |
| Compare inter/intra signatures | `-1`, then `4` | Both scatter distributions versus sign(λ2)ρ, distinguished by color; suboptions `1`, `2`, `3` instead select total, inter, intra respectively |
| Save the scatter graphic | Return from the plot, choose `1` | Graphic in the current directory; use `-2`/`-3` if axis ranges need adjustment |
| Plot data externally | `2` | Plain text in the current directory; retain the on-screen column definitions and reported filename |
| Preserve spatial fields | `3` | `sl2r.cub`, `dg.cub`, `dg_inter.cub`, `dg_intra.cub` in the current directory |
| Inspect a plain isosurface now | `4`, then the named field | Direct Multiwfn visualization; set the isovalue in the graphical window |
| Rank atom/pair contributions | `6` | Read [contribution indices](references/contribution-indices.md) before calculating or interpreting these results |

Use δg_inter for between-fragment regions and δg_intra for within-fragment regions; both come from the same calculation. For the GC example, δg_inter = 0.02 shows hydrogen-bond regions, while 0.008 also reveals weaker steric regions. These are illustrative isovalues, not general thresholds. Inspect the scatter distribution and vary the isovalue to understand which features are being included.

Multiwfn's direct isosurfaces are not color-mapped sign(λ2)ρ surfaces. The cube export retains the handoff for a compatible external volumetric viewer: use `dg_inter.cub` (or `dg_intra.cub`) as the surface field and `sl2r.cub` from the **same calculation** as the coloring field. External color-mapped rendering requires separately prepared viewer software; it is not necessary for the direct-visualization/scatter path here. Manual §4.20.10(3), pp.886–887, documents the supplied VMD script route if that rendering is needed.

## Interpret and deliver

Negative sign(λ2)ρ indicates attractive interaction character; positive values indicate steric/repulsive character; values near zero are associated with weak van der Waals regions. These are density-based signatures, not a calibrated energy scale. A plain isosurface identifies spatial regions; use the scatter data or a correctly color-mapped surface to discuss their sign(λ2)ρ character. Intrafragment fields can include chemical bonds as well as weak interactions.

A missing surface at a chosen isovalue does not establish absence of interaction: check the field's scatter range, fragment membership, grid coverage and resolution. Postprocessing `5` screens δg_intra by a sign(λ2)ρ interval; `7` and `8` can replace values in δg and δg_inter outside an interval. Preserve unfiltered exports first and label filtered results with their interval and replacement value.

Deliver the selected graphics/data/cubes and a concise record of input geometry, atom-to-fragment mapping, omitted atoms, Multiwfn version, density source, grid, isovalue, plot ranges and any filtering. Keep all four cubes together to preserve their field relationship. Report integrals as IGM indices over the calculated domain, not binding energies. Follow the binary archive's `How to cite Multiwfn.pdf` and cite the original IGM method when reporting this analysis.
