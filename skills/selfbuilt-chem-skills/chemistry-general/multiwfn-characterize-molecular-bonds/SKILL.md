---
name: multiwfn-characterize-molecular-bonds
description: Use Multiwfn to characterize selected molecular bonds with density critical-point properties, AIM-basin
  delocalization indices, fuzzy bond orders, or formulation-specific intrinsic bond strength indices from a supplied
  wavefunction.
---

# Characterize bonds from a molecular wavefunction

Use Multiwfn **2026.11.29**. Start with a scientifically appropriate wavefunction and a list of atom pairs; return identified pairs, calculated descriptors, and the settings needed to interpret them. Wavefunction calculation and chemical-model selection are external preparation. Geometry alone cannot supply density topology, DI, FBO, or wavefunction-based IBSI.

## Prepare the environment and input

Obtain the matching precompiled package and manual from the [official download page](http://sobereva.com/multiwfn/). On Windows, extract `Multiwfn_2026.11.29_bin_Win64.7z` and keep its runtime files beside `Multiwfn.exe`. No Gaussian installation is needed to analyze an already formatted checkpoint. Linux packages include full and noGUI builds; use the full build when visual inspection is needed. Follow manual §2.1.2 for Linux libraries and stack setup (`OMP_STACKSIZE=1000M`, `ulimit -s unlimited`); noGUI avoids graphical-library requirements. The [matching manual](http://sobereva.com/multiwfn/misc/Multiwfn_manual_2026.11.29.pdf) supplies platform setup and detailed menu explanations. Retain the distribution's `How to cite Multiwfn.pdf` for publication citations.

Use a dedicated working directory containing the input and a copy of the distribution's complete `settings.ini`. Multiwfn writes relative outputs in the directory from which it is invoked. Settings are read from the current directory, then `Multiwfnpath`; specify the local copy with `-set` and retain it with the results. Restart after editing it. Keep the full installation intact rather than copying only the executable.

Required inputs:

- A wavefunction, preferably Gaussian `.fch`/`.fchk`, containing coordinates, basis information, occupied-orbital coefficients and occupations. Formatting a Gaussian binary checkpoint with Gaussian's `formchk` is supplied preparation; renaming `.chk` is insufficient. `.wfn`/`.wfx` can support topology, FBO and IGMH, but lack basis-function information needed by the dedicated AIM-basin DI route. Request an appropriate `.fch`, `.mwfn`, or other supported basis-bearing file for that route.
- Target pairs identified by atom index, element, and chemical role. Indices refer to the loaded file, not crystallographic labels. Record enough coordinates or neighboring atoms to distinguish repeated elements.
- Electronic-structure provenance: geometry, method/basis, charge and spin, and all-electron versus effective-core-potential (ECP) treatment. Confirm that the loaded electron count and orbital occupations describe the intended state. Post-HF input needs suitable natural orbitals and occupations; an arbitrary checkpoint containing canonical orbitals is not automatically the correlated wavefunction (manual §2.5 and Chapter 4 introduction).

For ECP atoms, verify the load messages and density reconstruction. Multiwfn normally supplies electron density functions (EDF) from its library; a `.wfx` with EDF uses that field instead. Record `readEDF`/`isupplyEDF` settings and which EDF source was used. EDF affects density, its derivatives and their topology, but does **not** reconstruct orbital-dependent quantities such as kinetic energy density or ELF. Do not describe those quantities from an ECP calculation as reconstructed all-electron results. If a conclusion requires unavailable core-orbital properties, obtain an appropriate wavefunction. For suspect EDF electron counts, manual §2.5 documents main function `100`, subfunction `4` to integrate density and compare against the expected core-plus-valence electron count.

## Load once, choose the needed mode

Example paths and atom numbers below are replaceable. In PowerShell, with the working directory already selected:

```powershell
& 'C:\tools\Multiwfn_2026.11.29\Multiwfn.exe' '.\molecule.fchk' -set '.\settings.ini'
```

On Linux the corresponding invocation is `/path/to/Multiwfn molecule.fchk -set settings.ini`. These launch an interactive session; preserve console output, including load diagnostics. Use main function `0` to inspect the molecular structure and atom labels if needed; its Tools menu can print XYZ coordinates in Angstrom and find indices by element. Exit the viewer to return to the menus.

| Need | Main function / subfunction | Read before running |
|---|---|---|
| Locate the bond critical point and evaluate density properties | `2` topology | [Topology](references/topology.md) |
| Electron sharing between density-defined AIM basins | `9` / `12` | [Electron sharing](references/electron-sharing.md#aim-basin-di) |
| Electron sharing in fuzzy atomic space | `9` / `7` | [Electron sharing](references/electron-sharing.md#fuzzy-bond-order) |
| Normalized, formulation-specific strength descriptor | `9` / `10` | [IBSI](references/ibsi.md) |

For example, for a supplied Au–H pair `42(Au), 43(H)`, select topology to identify its BCP and obtain properties there; select DI or FBO when the question concerns sharing; select IBSI when a strength comparison is requested. Run only the relevant modes. For each additional mode, return to the main menu or restart with the **original wavefunction and the same atom mapping**. Do not substitute a density cube or a geometry export for that input.

## Deliver the result

Copy the relevant console blocks into plain-text files in the working directory (manual §5.4 documents console selection/copy). Name these files explicitly, for example `topology.txt`, `di.txt`, `fbo.txt`, and `ibsi.txt`; these are handoff names, not automatic Multiwfn filenames. Preserve values and headings without rounding away meaningful differences.

Return a table with one row per requested pair and descriptor: atom indices/elements, wavefunction path, descriptor and partition/formulation, value and units, integration/search settings, and status. Topology rows also need CP index/type/position and path endpoints; IBSI rows need reference normalization, distance and `Int(dg_pair)`. Distances are in Å when reported as such; density quantities normally use atomic units, while ELF, LOL, DI, FBO and normalized IBSI are dimensionless. Preserve the displayed coordinate units separately. Include the settings file and raw text paths.

Use explicit statuses such as `calculated`, `not located after stated searches`, `filtered from output`, or `unresolved input`. A missing line is not zero. Compare systems using compatible electronic models, numerical quality, density handling and descriptor definitions. DI and FBO need not agree, especially for polar bonds; IBSI is not a dissociation energy. Do not convert any of these into an experimental bond energy or an integer bond assignment without a separately supported relation for the systems in question.
## Additional index and spatial-region modes

For Mayer and fuzzy bond indices, read [Mayer and fuzzy bond orders](references/electron-sharing.md). Keep the definition distinct from AIM-basin delocalization, IBSI and NBO Wiberg indices.

For NCI/RDG spatial regions alongside topology, read [NCI regions](references/nci.md). Regions and critical-point descriptors supply complementary evidence; an isosurface is not a bond energy. Read only the mode needed for the requested result.

For numerical menu paths in a conditional reference, confirm its documented Multiwfn build or select the named analysis in the installed interface. A menu number alone is not a stable analysis identifier across development builds.
