---
name: multiwfn-visualize-wavefunction-nci
description: Generate density-based NCI scatter plots and colored RDG interaction surfaces from a prepared molecular
  wavefunction using Multiwfn and VMD. Use for locating and comparing weak-interaction regions, not estimating binding
  energies.
---

# Density-based NCI maps with Multiwfn and VMD

Use one paired-grid calculation for either or both outputs: a scatter plot of reduced density gradient (RDG) versus sign(lambda2)rho, and a three-dimensional RDG isosurface colored by sign(lambda2)rho. The scatter plot locates density features; the surface locates them in molecular space. Structure-only promolecular NCI and alternative descriptors require different workflows.

## Prepare the environment and input

Target Multiwfn **2026.11.29**, Linux 64-bit **full GUI** build, and **VMD 2.0.0**, Linux x86-64 RHEL 8+ build, with an interactive graphical display.

- Obtain Multiwfn, its matching manual and bundled `examples/RDGfill.vmd` from the [official download site](http://sobereva.com/multiwfn). Follow manual section 2.1.2 for Linux setup: the full build requires Motif (`libXm.so.4`); configure `Multiwfnpath`, executable search path, `OMP_STACKSIZE=1000M`, and `ulimit -s unlimited`. Set `nthreads` in `settings.ini` for the available physical CPU cores. The noGUI build loses graph functions and does not serve this complete workflow.
- Obtain the release **2.0.0** from the [official VMD download page](https://www.ks.uiuc.edu/Development/Download/download.cgi?PackageName=VMD), then follow its distribution setup instructions. Acquisition requires registration/login. The [official VMD site](https://www.ks.uiuc.edu/Research/vmd/) links its visualization and Tcl documentation.
- Supply an already calculated wavefunction with Gaussian-type basis information, atomic coordinates and occupied orbitals, such as `.wfn`, `.wfx`, `.fch`/`.fchk` or `.mwfn`. An XYZ geometry alone is insufficient. Electronic-structure calculation is external preparation; record its geometry and method/basis. A Gaussian binary `.chk` needs external `formchk` conversion or a configured `formchkpath` (manual section 2.5).

For ECP wavefunctions, Multiwfn automatically adds electron density functions (EDFs) from its library when loading GTF-containing files; a `.wfx` containing EDFs supplies its own instead. Record this density treatment, especially for regions near heavy atoms (manual section 2.5).

## Calculate the common paired grid

Make a writable per-system analysis directory; run Multiwfn there so its fixed export names cannot overwrite another system. Example Bash invocation after setup:

```bash
mkdir -p /work/nci/system-A
cd /work/nci/system-A
Multiwfn /data/system-A.fchk
```

Replace these paths with the caller's input and output locations. In the interactive menus, enter `20` (visual study of weak interaction), then `1` (NCI analysis). At the grid menu, choose `3` (high-quality grid) for a typical small or medium system covering the whole molecule. This starts the calculation; it is not the later export command. Retain the displayed grid bounds and spacing.

The box must enclose the intended interaction regions. If a whole-molecule box is wasteful, features touch its edges, or surfaces are jagged, use [grid and display adjustments](references/grid-and-display.md) before accepting the result. That reference also gives a contact-centered grid route.

## Access the requested outputs

**Scatter mode.** After the grid calculation, select postprocessing `-1` to display the scatter graph. Close it to return to the postprocessing menu; select `1` to export the graph. Follow any filename/format prompts and retain the actual output path reported by Multiwfn. The horizontal coordinate is sign(lambda2)rho in atomic units; the vertical coordinate is dimensionless RDG. Each plotted point samples a spatial grid point. Low-RDG spikes indicate candidate regions to locate in the surface view.

**Colored-surface mode.** From that same postprocessing menu select `3`. This writes the paired files in the current analysis directory:

| File | Field | Role in VMD |
| --- | --- | --- |
| `func1.cub` | sign(lambda2)rho, a.u. | Surface color |
| `func2.cub` | RDG, dimensionless | Isosurface geometry |

Keep this pair together, from the same calculation. Copy the matching upstream script and launch VMD from that directory:

```bash
cp "$Multiwfnpath/examples/RDGfill.vmd" .
vmd
```

In VMD's Tcl console enter:

```tcl
pwd
source RDGfill.vmd
```

`pwd` should report the directory containing both cubes and the script. If VMD started elsewhere, first use `cd {/work/nci/system-A}` in the Tcl console, replacing the path. The manual's alternative is File > Load State and selecting the script; relative cube filenames still need the correct working directory. Reuse `RDGfill.vmd`, not the promolecular `RDGfill_pro.vmd`.

The script displays the colored surface in VMD's OpenGL window. Its documented starting settings are RDG isovalue **0.5** and color range **-0.035 to 0.02 a.u.** These are display choices, adjustable for the supplied system. For an image artifact use VMD's image/render controls and retain the chosen output path; keep the cubes and the script actually used so the view can be regenerated. The display reference explains when changing the grid or script is appropriate.

## Interpret and hand off

With the script's usual blue-green-red mapping, negative sign(lambda2)rho highlights attractive regions (blue), values near zero indicate low-density regions commonly associated with dispersion (green), and positive values highlight steric regions (red). Interpret these only on the selected low-RDG surface and in their molecular location. Color magnitude is a density descriptor, not an energy calibration; neither colors nor scatter spikes provide binding energies or establish a particular bonding mechanism by themselves.

The default `RDG_maxrho=0.05` a.u. suppresses high-density regions by assigning RDG=100 there. A sparse scatter plot or absent surface can reflect the chosen region, masking or isovalue: inspect coverage and settings before concluding an interaction is absent. In particular, surfaces ending at the box boundary are truncated, and jagged surfaces or holes can be grid artifacts. See [grid and display adjustments](references/grid-and-display.md).

Return the requested scatter artifact and/or VMD view/image with the paired cubes. Record the input wavefunction and calculation level, software versions, grid bounds and spacing, `RDG_maxrho`, RDG isovalue, color range and any script edits. For comparisons use consistent density treatment and display settings, and check that conclusions persist under relevant grid refinement. Follow the upstream citation instructions supplied with Multiwfn and VMD when publishing results.
