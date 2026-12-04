# Grid, density masking and display adjustments

Read this when analyzing a local contact, when whole-molecule defaults give poor surfaces, or when changing the displayed density range. These controls apply to density-based NCI (`20`, then `1`).

## Choose the region before resolution

At the grid menu, `-10` sets the extension beyond the molecular boundary in Bohr; then select a grid mode to calculate. Zero extension is appropriate only when all intended regions lie inside that boundary, as in the manual's phenol-dimer example. Enlarge it when a surface reaches the box edge.

For a local contact, choose grid mode `7`. Supply two atom indices from the loaded wavefunction to center the box at their nuclear midpoint, then the numbers of points in X,Y,Z, then the half-widths in X,Y,Z in Bohr. For example, the manual's phenol-dimer contact uses:

```text
7
1,14
40,40,40
3,3,3
```

This is an interactive grid-menu example, not a complete stdin script. Atom indices `1,14`, counts and half-widths are replaceable values, meaningful only for that input. The box extends 3 Bohr in each direction from its center (6 Bohr total width). Choose indices after inspecting the actual loaded atom ordering. A local grid will omit interactions outside it, so do not describe that map as an exhaustive molecular survey.

At fixed bounds, increase point counts to reduce spacing when edges are jagged or surfaces contain holes. Grid mode `4` lets you enter counts or spacing for a whole-system box; follow its prompts and units. The preset high-quality mode uses about 1,728,000 points; its name does not guarantee fine spacing for a large molecule. Make the box enclose the interesting region without excessive empty space. Calculation time grows approximately with grid-point count. Record actual bounds and spacing, not just the preset label. Recalculate and re-export both cubes together after a grid change.

## Distinguish calculation and display controls

- **Density masking:** `RDG_maxrho` in the active Multiwfn `settings.ini` defaults to 0.05 a.u. Where rho is at least this threshold, RDG becomes 100, excluding those points from the usual 0.5 surface. Setting it to `0` disables masking. Change it only when the intended density range requires this, reload settings by restarting Multiwfn, then recalculate and export both cubes. Disabling masking can expose chemical-bond regions; it changes what the map represents.
- **Surface level and colors:** edit a working copy of the matching `RDGfill.vmd` to change the RDG isovalue or color limits from 0.5 and -0.035 to 0.02 a.u. Reopen the cubes with that script in a fresh VMD session. This changes presentation without recalculating the density. Too small an RDG value yields thin surfaces; too large a value can include unwanted regions. Label the resulting settings and color scale accurately.
- **File/load problems:** if `source RDGfill.vmd` fails, check Tcl `pwd` and the presence of the two exact cube filenames and script in that directory. Keep the color and isosurface fields in their documented order; do not swap files to fix colors.

An absent feature is interpretable only after the relevant region was sampled with adequate resolution and compatible masking/display settings. For comparisons, retain consistent settings and distinguish a change in density from a change in rendering.
