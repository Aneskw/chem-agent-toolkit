# Nonplanar inputs and diffuse basis functions

Read before selection when the geometry is nonplanar, the input already contains localized orbitals, or diffuse basis functions are present. These steps replace the main file's direct detector; plotting/export remain shared.

## Localize occupied orbitals

Load the untouched SCF wavefunction in a fresh working directory. It must contain basis information, e.g. fch, mwfn or molden; wfn/wfx do not supply the required basis-function information. The default localization is Pipek-Mezey based on Mulliken populations. Do not substitute Foster-Boys: its banana bonds mix sigma and pi character and cannot feed this detector.

Without diffuse functions, use:

```text
19      Orbital localization
1       Localize occupied orbitals
```

Check printed iterative convergence. The resulting LMOs are saved to `new.fch` in the current directory and automatically loaded by default. Confirm this load before proceeding. For unrestricted inputs alpha and beta occupied sets are localized separately. Do not switch off automatic loading unless you explicitly load the resulting localized file yourself.

**If diffuse functions are present**, enter menu 19, choose `-6 Set localization method`, then `3 Pipek-Mezey based on Becke population`, before choosing `1`. This is more expensive but compatible with diffuse functions. Do not remove necessary diffuse functions from a file or change the basis silently.

## Detect and filter localized pi orbitals

With the LMOs in memory, enter:

```text
100     Other functions
22      Detect pi orbitals
-1      Orbitals are in localized form
```

Before detection, keep the orbital range restricted to occupied LMOs (option `3` controls the considered range). With diffuse functions, use `6 Set the method for calculating orbital composition` and choose **Hirshfeld or Becke by its displayed name**, replacing Mulliken+SCPA. This is a separate setting from the localization method and both changes are needed. The ordinary default Mulliken+SCPA detector is incompatible with diffuse functions.

Then choose `0 Detect pi orbitals and then set occupation numbers`, inspect the list/count, and choose `2` to zero occupations of all other orbitals. Return to the main menu.

The detector defaults skip an orbital if its largest atomic contribution exceeds 85%, and test whether densities at two points along the dominant atom-pair connection are below 0.01 a.u. (manual section 3.100.22). These are identification tolerances, not aromaticity thresholds. Keep defaults unless the scientific selection justifies changes; record any change. Atom-range constraint option `5` keeps only orbitals whose two largest contributing atoms both lie in the specified range. Use it only for an explicitly requested local subspace and label the map accordingly.

## Inspect before plotting

The manual warns that automatic detection can retain lone-pair LMOs and pollute LOL-pi. Use main function `0` to inspect every retained occupied orbital. If a lone-pair LMO was wrongly retained, record its index, return to the main menu, choose `6`, then `26`, enter the unwanted indices and occupation `0`. Reconcile the corrected retained occupations and pi-electron total before plotting. Do not indiscriminately discard chemically intended lone-pair contributions merely because they are lone pairs.

The manual's cycloheptatriene example identifies three LMOs containing six electrons; those numbers are specific to that example. Nonplanar sigma/pi separation is approximate, not a unique observable. If the set cannot be justified, stop the interpretation and report the unresolved selection.

Now follow **Plot and export** in [SKILL.md](../SKILL.md) from menu `4`, function `10`, in this same filtered state. For curved structures, use a deliberately chosen local fitting-plane slice (type 8); one plane may miss parts of the three-dimensional pathway. Use consistently documented additional slices when the requested region cannot be represented by one.

Interface details: Multiwfn 2026.11.29 manual sections 3.22, 3.100.22 and 4.100.22, available through the setup link in the main file.
