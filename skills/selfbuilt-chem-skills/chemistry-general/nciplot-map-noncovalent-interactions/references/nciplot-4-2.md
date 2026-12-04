# Visualize noncovalent interaction regions

Use NCIPLOT to locate low-density, low-reduced-density-gradient (RDG) regions and inspect their character in VMD. Choose the density model before creating the input:

| Prepared input | Mode and meaning |
| --- | --- |
| AIMPAC `.wfn` or `.wfx` for the complete system | Electronic-density analysis of the supplied wavefunction |
| `.xyz` geometry | Promolecular approximation using atomic densities; does not recover the molecular wavefunction density |

Geometry optimization and wavefunction generation/export are external preparation. Obtain a wavefunction for the intended geometry and electronic state. For XYZ, supply atom count, a comment line, then element symbols and Cartesian x/y/z coordinates in angstroms. Include the complete geometry needed to describe the contact, including hydrogens. Use one input format throughout a run; do not mix XYZ, WFN, and WFX. Separate WFN/WFX files describe contributions from those supplied wavefunctions, rather than a relaxed wavefunction of the whole complex.

For intramolecular contacts, including agostic metal–C–H regions, keep the whole system and omit interaction filtering. At this pinned commit, use `INTERMOLECULAR`, `FRAGMENT` and `LIGAND` filtering only with XYZ: the wavefunction branch does not reliably exclude intramolecular points. WFN/WFX still supports inspecting intra- and intermolecular regions without that filter, including spatial restriction with `RADIUS`. A result requiring filtered electronic density cannot be delivered by this pinned route; an XYZ approximation must be identified as a different density model. Read [filtering.md](nciplot-4-2/filtering.md) only when the scientific request calls for interactions between specified molecules/fragments or a spatial subset.

## Environment

Target x86_64 Linux (the selected VMD binary lists RHEL 8+, SSE/AVX+, OpenGL, CUDA 10 and OptiX 6.5 RTX) with a Fortran compiler, GNU Make, and a graphical VMD installation. Use [NCIPLOT-4.2 at commit 800f1647a2a46c82dbdb5e1ae58086cdbbd90dc3](https://github.com/juliacontrerasgarcia/NCIPLOT-4.2/tree/800f1647a2a46c82dbdb5e1ae58086cdbbd90dc3), including its `dat/` atomic-density library. Acquire that commit from the repository or its [source archive](https://github.com/juliacontrerasgarcia/NCIPLOT-4.2/archive/800f1647a2a46c82dbdb5e1ae58086cdbbd90dc3.zip). Follow the included README compilation procedure in the actual `src_nciplot_4.2/` directory: adjust `Makefile.inc` for the compiler, then `make mrproper` and `make`. The supplied configuration uses `gfortran` with OpenMP. The resulting executable is `src_nciplot_4.2/nciplot`.

Set these shell variables using the actual absolute distribution path; this is the directory containing `dat/`, not the source subdirectory:

```bash
export NCIPLOT_HOME=/absolute/path/NCIPLOT-4.2
export PATH="$NCIPLOT_HOME/src_nciplot_4.2:$PATH"
export OMP_NUM_THREADS=4
```

Four threads is an example allocation. Keep `dat/` available even when analyzing wavefunctions. For promolecular heavy elements, NCIPLOT uses its tabulated atomic density grids; missing required grids prevent that calculation.

Acquire the released **VMD 2.0.0 for Linux** through the [official download page](https://www.ks.uiuc.edu/Development/Download/download.cgi?PackageName=VMD), which requires registration/login, and follow the distribution's setup instructions. Use its Tcl interface to load the generated visualization script.

## Calculate and open a complete example

Work in a dedicated calculation directory containing the prepared `complex.wfx`. Create `complex.nci` as plain text:

```text
1
complex.wfx
ONAME complex
OUTPUT 3
FINE
```

The first line is the number of molecular files; give one filename per subsequent line before keywords. Relative paths resolve from the process working directory. `complex` and filenames are replaceable example values. A WFN run replaces the second line with `complex.wfn`. A promolecular run replaces it with `complex.xyz`; label the resulting analysis as promolecular. The remaining workflow is shared.

`FINE` selects a multilevel grid with final spacing 0.05 angstrom and factors 12, 8, 4, 1. It is a starting resolution, not a convergence certificate. `OUTPUT 3` requests DAT and cube outputs, with a generated VMD script. Run from the directory containing the input and structure:

```bash
nciplot complex.nci > complex.out 2> complex.err
```

Inspect the log and error stream for input/grid problems and completion (`End --`). Confirm the density mode and grid coverage agree with the requested region. Do not interpret files left by an interrupted run. This commit preserves the case of `ONAME` (so `ONAME complex` produces lowercase filenames); keep these outputs together:

| Output | Use |
| --- | --- |
| `complex.dat` | Two columns: sign(lambda2)rho in atomic units, then dimensionless RDG; plot column 2 against column 1 to inspect low-density RDG features |
| `complex-grad.cube` | RDG field, with excluded points masked; supplies the isosurface |
| `complex-dens.cube` | sign(lambda2)rho **multiplied by 100**; supplies the surface color |
| `complex.vmd` | Loads both cubes and creates the colored RDG surface |

In VMD's Tcl console, enter the calculation directory and source the script (replace the path):

```tcl
cd /absolute/path/to/calculation
source complex.vmd
```

The generated script uses cube filenames relative to VMD's working directory. Preserve its cube-loading order: density is volume 0 for coloring, RDG is volume 1 for the isosurface. Inspect the contact in the displayed structure; retain the script and both cubes as the reusable visualization result.

## Settings and interpretation

Defaults differ by mode:

| Setting | WFN/WFX | XYZ |
| --- | --- | --- |
| `CUTPLOT density_limit RDG_isovalue` | `0.05 0.5` | `0.07 0.3` |
| Generated color range, in cube units | -5 to +5 | -7 to +7 |

`CUTPLOT` controls the density limit used to mask the surface and the script's RDG isovalue. Density limits are atomic units; RDG is dimensionless. `ISORDG value` changes just the script's isovalue. `CUTOFFS density_limit RDG_limit` defaults to `0.5 1.0`; it limits DAT sampling, and the RDG limit also affects cube masking. Choose settings to expose the requested low-density features, and record changes. To compare structures, use the same density model and matched grid, filters, cutoffs, isovalue and color range.

With the generated blue–green–red scale, negative sign(lambda2)rho indicates attractive regions, values near zero are compatible with weak van der Waals contacts, and positive values indicate repulsive regions. These are density-based descriptors, not interaction energies or a quantitative decomposition of dispersion. A green surface alone does not establish a dispersion energy. DAT values are unscaled: a cube color endpoint of 5 corresponds to 0.05 atomic units, not 5 atomic units.

An absent surface can result from filtering, inadequate grid coverage/resolution, density masking, or the chosen RDG isovalue. Check those conditions and the density model before concluding that the requested contact lacks an NCI region. If a contact reaches the box edge, enlarge coverage with `RTHRES distance` (angstroms) and recalculate. For consequential comparisons, check that resolving the grid more finely does not change the qualitative region being reported.

Return the input, logs, DAT, both cubes and VMD script, plus a short interpretation stating the density mode, region/filter choice, grid and visualization settings. Report where attractive/weak/repulsive regions occur under those conditions.