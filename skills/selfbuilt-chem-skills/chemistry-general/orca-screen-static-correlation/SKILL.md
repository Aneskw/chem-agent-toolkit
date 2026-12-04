---
name: orca-screen-static-correlation
description: Screen potential single-reference limitations with ORCA fractional-occupation density maps and coupled-cluster
  T1 diagnostics for prepared molecular structures and electronic states.
---

# Screen static-correlation character with ORCA

Use **FOD** to estimate the amount and spatial distribution of fractional-occupation density; use **T1** for a complementary coupled-cluster scalar diagnostic. Run either or both, according to the requested evidence and computational budget. These are screening results: small values do not establish the accuracy of a subsequent energy or property calculation.

## Environment and common inputs

Use **ORCA 6.1.1**, including its matching `orca_plot` utility. Obtain the platform installer through the [official release/download routes](https://www.faccts.de/orca-6-1-1/) (ORCA Forum registration for academic downloads; FACCTs for academic/commercial access). Follow [manual installation instructions, section 1.2](https://www.faccts.de/docs/orca/6.1/manual/). On Windows, unpack the installer ZIP and run its installer; a serial installation suffices for these examples. Parallel jobs additionally need the installer components and MPI version specified for that distribution. Do not launch ORCA through `mpirun`; use the ORCA driver with its full executable path.

Supply:

- A prepared single-structure XYZ file: atom count, comment line, then element and Cartesian coordinates in Å.
- Total charge and spin multiplicity, plus the intended state/reference assignment. Geometry optimization, composition selection and state assignment are external preparation.
- A separate working directory/basename for each structure, state and mode. Keep atom ordering so printed indices can be mapped back to the structure; ORCA atom indices start at zero.
- For T1, basis coverage and an appropriate closed-shell or high-spin open-shell reference; see [the T1 route](references/t1.md). Spin-polarized open-shell singlets and antiferromagnetically coupled states do not have a valid T1 route through this DLPNO implementation.

Check charge, multiplicity, geometry and SCF convergence before interpreting either result. Preserve any independent wavefunction-stability assessment. If stability needs investigation, perform a separate zero-temperature HF/KS single point using `%scf STABPerform true end` with the chosen method/basis and geometry (manual section 2.16). Negative Hessian eigenvalues signal an instability in the tested space; inspect the orbitals and resolve the state/reference before proceeding. This analysis cannot be combined with finite-temperature FOD, and SCF convergence alone does not prove stability.

## FOD: calculation to spatial map

Place `geometry.xyz` and the following complete input template in a fresh job directory as `fod.inp`:

```text
! FOD
%scf
  SmearTemp 5000
end
* xyzfile 0 1 geometry.xyz
```

Replace `0 1` by the supplied charge and multiplicity. `! FOD` selects TPSS/def2-TZVP and TightSCF; the explicit temperature documents the default 5000 K smearing. This is an electronic smearing parameter, not the physical sample temperature. Verify basis coverage if extending beyond the ordinary molecular elements supported by this setup.

From that directory, run the installed driver. Example PowerShell commands (replace the installation path):

```powershell
& 'C:\ORCA_6.1.1\orca.exe' fod.inp > fod.out
& 'C:\ORCA_6.1.1\orca_plot.exe' fod.gbw -i
```

Run the second command only after the first finishes successfully. Retain `fod.out`, `fod.gbw` and `fod.densities` together. The FOD density is named `fod.scfp_fod` **inside** the `fod.densities` container; a standalone file of that name need not exist.

In `fod.out`, find `FOD:`, `N_FOD =` and `FOD BASED MULLIKEN REDUCED ORBITAL CHARGES`. Save the integrated N_FOD and atom/orbital contributions. These FOD contributions locate the density; ordinary total-density Mulliken/Löwdin populations are different quantities.

In interactive `orca_plot`, use the displayed option labels, since menu numbers can differ:

1. **List all available densities**; confirm `fod.scfp_fod`.
2. **Enter type of plot** → electron density. When asked about the default density name, decline and supply exactly `fod.scfp_fod`.
3. **Enter number of grid intervals**; 120 is a documented high-resolution example. Use adequate molecular coverage and comparable grid quality across the series.
4. **Select output file format** → Gaussian cube.
5. **Generate the plot**, record the actual emitted cube filename, then exit.

Retain a terminal transcript of the choices, grid/bounds and output filename. Load that cube in a cube-capable molecular viewer, such as [ChimeraX](https://www.cgl.ucsf.edu/chimerax/) or Chemcraft, and display the positive FOD surface at **0.005 e/Bohr³**. Keep this isovalue fixed for comparisons; a separate 0.002 e/Bohr³ view can reveal weak features, but must be labelled and compared at that same value. Save the view/image and its settings. Large grids create large cubes and can take considerable time.

### When changing the functional

Keep the default TPSS route unless there is a scientific reason to change it. FOD depends strongly on the orbital gap and therefore on exact-exchange content. A documented B3LYP alternative replaces the FOD input method line and temperature together:

```text
! B3LYP def2-TZVP TightSCF
%scf
  SmearTemp 9000
end
* xyzfile 0 1 geometry.xyz
```

Positive SmearTemp triggers FOD analysis. The manual's empirical prescription is
`Tel = 20000 K × ax + 5000 K`, with `ax` the global exact-exchange fraction (0.20 for B3LYP). It gives 10000 K for PBE0 and 15800 K for M06-2X. Do not apply a single global fraction to an uncalibrated range-separated functional. Do not combine finite-temperature SCF with SOSCF. The spin expectation value is omitted for fractional occupations; its absence in this run is expected.

## Interpretation and handoff

Compare structures under consistent geometry preparation, charge/state definitions, functional, basis, smearing temperature and display settings. N_FOD is a size-extensive integrated quantity, so a larger total for a larger molecule is not by itself stronger intrinsic multireference character. No universal N_FOD pass/fail threshold is supplied here.

Report where FOD is concentrated and whether it is localized or broadly delocalized. Significant delocalized density supports concern about single-reference descriptions; negligible density at the stated contour is only a first indication. An empty surface can mean the density lies below that contour: inspect N_FOD and atomic contributions before concluding it is absent.

For scalar corroboration, follow [T1 calculation and interpretation](references/t1.md). If the diagnostics disagree, retain both observations and investigate the state/reference and method dependence; do not turn them into an automatic reliability verdict.

Deliver the inputs and full logs, geometry/state assignments, exact ORCA version, N_FOD, relevant atom indices/contributions, density container/GBW, cube and plot transcript/settings. Add the T1 value and its calculation settings when that mode is used. State whether the evidence raises concern, gives no strong indication under these settings, or is inconclusive. A missing diagnostic, failed SCF/CC convergence or abnormal termination is a failed/incomplete screen, not a zero result.
