---
name: multiwfn-assign-localized-orbital-oxidation-states
description: Assign atomic or fragment oxidation states with Multiwfn LOBA from canonical or localized molecular
  orbitals, and assess sensitivity to the electron-attribution threshold.
---

# Oxidation states from localized orbitals

Use Multiwfn 2026.11.29 to localize occupied orbitals when necessary, then apply threshold-based localized orbital bonding analysis (LOBA). The useful result is an electron-assignment model with explicit orbital provenance, threshold sensitivity and atom/fragment identity. It is distinct from natural partial charge or a bond-strength descriptor.

## Prepare the input and workspace

Obtain the **2026.11.29** binary and matching manual from the [official download page](http://sobereva.com/multiwfn/). On Windows, extract the Win64 package and keep its runtime files together; no compilation is needed. The executable is `Multiwfn.exe`. For platform setup, consult manual §§2.1–2.3; the official Linux noGUI binary also supports this text workflow. Follow the distribution's license and `How to cite Multiwfn.pdf` when publishing results.

Supply a scientifically appropriate molecular wavefunction, atom identities/order, molecular charge, basis/ECP information and orbital provenance. Wavefunction calculation is external preparation. Coordinates or a density cube alone do not provide the occupied orbitals needed here.

| Input mode | Required file and action |
|---|---|
| Canonical orbitals | Prefer `.fch`/`.fchk` containing basis functions, coefficients and occupations. Localize occupied orbitals first. Main function 19 supports restricted and unrestricted SCF wavefunctions; alpha and beta orbitals are treated separately. |
| Already localized | Supply `.mwfn`, `.fch`/`.fchk` or `.molden` containing LMOs, NBOs or NLMOs with occupations. Record how they were generated and skip localization. The filename extension alone does not establish localization. |

`.fch` and `.fchk` are equivalent formats. If only a Gaussian binary checkpoint is available, obtain a formatted checkpoint through Gaussian's `formchk` utility before this workflow. Do not treat arbitrary post-HF orbitals as a verified localization input.

Use a separate working directory for each wavefunction/localization choice. Keep the original input separately and do not name it `new.fch`: localization exports **`new.fch` in the current working directory** and, by default, reloads it, replacing the orbital coefficients in memory. Preserve that localized file and the terminal transcript with the analysis.

## Run the common path

For example, put `molecule.fchk` in `D:\analysis\loba-case`. Replace these paths with the actual installation and case directory. Launch from PowerShell:

```powershell
Set-Location 'D:\analysis\loba-case'
& 'C:\tools\Multiwfn_2026.11.29\Multiwfn.exe' 'molecule.fchk' -set 'C:\tools\Multiwfn_2026.11.29\settings.ini'
```

The explicit `-set` avoids accidentally using another case's settings. Preserve the settings file used. The following blocks show **interactive input only**, one line per prompt; explanatory prose is not input.

For canonical orbitals, at the main menu enter:

```text
19
1
```

This uses the default **Pipek–Mezey localization based on Mulliken populations**, localizing occupied orbitals only. Check that localization converges and that `new.fch` is exported/reloaded before proceeding. Do not analyze an unfinished localization. Do not reload the canonical input between localization and LOBA.

If the wavefunction heavily uses diffuse functions, the manual cautions against PM–Mulliken localization. Before choosing `1` in menu 19, use `-6` and select `3` (Pipek–Mezey based on Becke populations), then localize occupied orbitals with `1`. This is more expensive and changes the localization model; record it and keep it fixed throughout the threshold sweep. Do not remove scientifically necessary diffuse functions merely to retain the default.

For supplied localized orbitals, launch with that file instead and start here. With localized orbitals in memory, enter from the main menu:

```text
8
100
50
```

`8` opens orbital composition analysis, `100` opens LOBA/mLOBA, and `50` is a **percentage**, not the fraction `0.50`. It requests LOBA. Current LOBA attribution uses **Hirshfeld orbital compositions**; this is separate from the population method used to localize the orbitals. Entering `m` would select mLOBA, a different assignment rule, so it does not implement a LOBA threshold comparison.

## Fragments and threshold sensitivity

Read the printed `Oxidation state of atom ...` lines and `The sum of oxidation states`. For a chemically defined fragment, use `-1` at the LOBA threshold prompt, supply its atom indices, then enter the threshold. For example:

```text
-1
1-5,7-11
50
```

Here `1-5,7-11` is the manual's illustrative ferrocene fragment, **not a selection for an arbitrary molecule**. Build the selection from the loaded file's atom numbering and verify its composition. The fragment oxidation state is printed alongside the atomic results. LOBA assigns fragment electrons from the **combined fragment contribution to each orbital**; do not replace this by summing the separately thresholded atomic oxidation states. Redefine the fragment with `-1` when another selection is needed, and retain its indices with every result.

At the same threshold prompt, enter further percentages to repeat the attribution on the same localized orbitals. For an initial comparison, `50` and `60` follow the manual's examples; choose additional thresholds to address the supplied chemical question and resolve changes. Record the exact tested values. These examples are not a universal acceptance interval. Keep wavefunction, localized orbitals, localization settings, attribution method and fragment membership fixed; changing these defines a separate comparison.

Preserve a compact result table, for example:

| Threshold (%) | Target atom OS | Fragment OS and indices, if used | Sum of all atomic OS |
|---|---|---|---|
| actual tested value | transcribed output | transcribed output | transcribed output |

Also retain the full atomic output, input/localized filenames, Multiwfn version, wavefunction method/basis/ECP and localization provenance. LOBA results are printed to the terminal; `new.fch` is the localized wavefunction artifact, not a results table. Copy or capture the terminal output and save the table explicitly; do not assume a separate LOBA report file is produced.

## Interpret and report

An oxidation state reflects the electrons attributed by the chosen model. In LOBA an occupied orbital's electrons are assigned when the atom or fragment contribution exceeds the selected threshold, counting its occupation. Sensitivity to the threshold is therefore part of the result.

Compare the sum of **all atomic** oxidation states with the known molecular charge. Agreement supports a consistent total assignment but does not establish unique atomic values. A mismatch exposes an incomplete/inconsistent global assignment at those settings; do not present that set as a charge-conserving description of the entire molecule. It can coexist with a stable target-metal value. Report that distinction explicitly rather than forcing the sum to agree or silently discarding ligand results. A fragment can give a meaningful collective assignment where separate atomic assignments are unsuitable.

Report a target value as stable **over the actual tested thresholds**, with the localization and attribution methods. If it changes, report the observed alternatives and thresholds; choosing a convenient threshold does not resolve the ambiguity. This workflow does not establish statistical uncertainty or confidence intervals.

Use the [matching manual](http://sobereva.com/multiwfn/misc/Multiwfn_manual_2026.11.29.pdf), §3.10.100 for attribution rules, §4.8.4 for atom/fragment examples and §3.22 for localization settings or convergence problems. Missing basis/orbital data, failed file loading or failed localization must be resolved before interpreting a LOBA assignment.
