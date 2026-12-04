---
name: multiwfn-map-pi-electron-localization
description: Produce LOL-pi plane maps from molecular wavefunctions in Multiwfn, using direct pi detection for exactly
  planar molecules or occupied-orbital localization for nonplanar molecules.
---

# Map pi-electron delocalization with Multiwfn

Evaluate LOL after retaining only the occupations of selected pi orbitals. The result is a qualitative spatial view of preferential pi-electron delocalization pathways. Orbital selection and plotting-plane placement determine the map's meaning.

## Prepare the session

Use **Multiwfn 2026.11.29** with its [matching official manual](http://sobereva.com/multiwfn/misc/Multiwfn_manual_2026.11.29.pdf). Obtain the Windows 64-bit binary from the [official download page](http://sobereva.com/multiwfn/download.html), read its license, and unpack it with its runtime DLL and `settings.ini`. This path needs graphics; Linux noGUI cannot provide these plots. Full Linux setup is in manual section 2.1.2. Follow the package citation instructions when publishing, including the pi-detection paper in manual section 3.100.22.

Supply a calculated wavefunction with coefficients, occupations, geometry and basis information: `.fch`/`.fchk`, `.mwfn` or `.molden`. Geometry-only files and scalar grids cannot perform this workflow. Wavefunction calculation/export is external preparation; retain its method, basis, charge, spin and geometry provenance. Supply a region and plotting plane/offset. Plane-menu coordinates and distances use Bohr; graph axes can later use angstroms. LOL is dimensionless.

Use a fresh working directory per molecule/selection. Preserve the original wavefunction. Localization writes `new.fch` in the current directory and normally loads it automatically. Occupation filtering changes the wavefunction and density matrix **in memory**; reloading the original loses the filtering.

| Input condition | Route |
| --- | --- |
| Delocalized orbitals; all atoms exactly in XY, XZ or YZ plane | Direct detection below |
| Nonplanar, even if nearly planar | [Localized route](references/nonplanar-and-diffuse.md), then shared plotting below |
| Existing Pipek-Mezey localized occupied orbitals | Start at localized detection in that reference |

The direct detector requires coordinate-aligned planarity. Arrange orientation during external wavefunction preparation if necessary. Do not round coordinates or flatten a nonplanar molecule to force this mode. Localization requires a restricted or unrestricted SCF wavefunction with basis information; this route is not general for arbitrary correlated natural orbitals.

## Select pi orbitals: planar example

The replaceable input `molecule.fch` has its molecular plane at **X=0** (YZ) and no diffuse functions. From a fresh results directory, launch the installed executable, for example in PowerShell:

```powershell
& 'C:\Tools\Multiwfn_2026.11.29\Multiwfn.exe' 'D:\project\molecule.fch' -set 'C:\Tools\Multiwfn_2026.11.29\settings.ini'
```

Use ordinary LOL (`ELFLOL_type=0` in that settings file); approximate alternatives change the function. Enter one value per prompt; annotations are not input:

```text
100     Other functions
22      Detect pi orbitals
0       Orbitals are in delocalized form
2       Set occupations of all other orbitals to zero
0       Return to main menu
```

Retain detected indices, occupations and total pi-electron count. Option 2 retains all detected pi orbitals; option 4 instead retains only valence pi orbitals, a different selection. The count is the sum of occupations, not an assumed two electrons per orbital. Check it against the intended electronic structure. Use main function `0` to inspect retained occupied orbital isosurfaces, then return to the main menu. No detected orbitals, an unexplained count or unwanted occupied orbitals means selection needs correction before calling a map LOL-pi. The conditional reference includes the documented lone-pair correction.

## Plot and export: shared by both routes

Continue in the **same filtered session**. For the YZ example enter:

```text
4       Plot plane map
10      Localized orbital locator (LOL)
1       Color-filled map
200,200 Grid points in the two plane dimensions
3       YZ plane
1.2     X coordinate of plotting plane, Bohr
```

This samples 1.2 Bohr away from the molecule, as in the manual's porphyrin tutorial. The offset is illustrative, not universally optimal. The molecular plane is a node of ideal pi orbitals; do not blindly sample it for their off-plane distribution.

Adapt the plane explicitly:

- XY at Z=0: plane type `1`, then Z offset. XZ at Y=0: type `2`, then Y offset. Include any nonzero position of the molecular plane when specifying the coordinate.
- For a local ring/nonplanar molecule: type `8`, then atom indices defining its fitting plane/center, signed perpendicular distance and square side length in Bohr as prompted. Record atom order, sign and length. This is a local sampling slice, not a claim of global planarity.
- Types 1-3 enclose the molecule with a default 4.5-Bohr extension. Before selecting the plane, use `0 Set extension distance for plane type 1~5` if needed. For type 8, control side length instead.

Close the graph to reach post-processing. Option `1` sets color-scale limits; `0,0.66` is the tutorial example. Record palette and limits: rainbow values beyond the scale appear black/white. Use `-1` to replot and shared scales/comparable planes for comparisons. Check whether grid refinement changes an apparent narrow connection before interpreting it.

Option `4` enables atom labels and `8` enables bonds; select colors as prompted. Option `17` sets their distance threshold: 2 Bohr includes planar atoms at this 1.2-Bohr offset. These are overlays, not computed conjugation. Option `-8` changes graph length units to angstroms without changing the offset already entered.

Save from post-processing:

1. `-6` exports numerical data to **plane.txt in the current directory**.
2. `0` saves the image there. For PDF, first use `-3` (other settings), `10` (image format), `7` (PDF), `0` to return, then `0` to save. Capture the reported filename.

Rename/copy exports before the next calculation overwrites them. Deliver image, numerical data and a short analysis record: input identity/calculation provenance; direct/localized route and population/localization settings; retained indices/occupations, electron total and corrections; plane/offset/extent, grid, axis units, LOL definition, palette/limits and filenames. Localization's `new.fch` records that stage; do not assume it contains later pi-only occupation edits.

## Interpret the map

LOL lies in [0,1]. High values occur inside localized-orbital regions; contiguous high-LOL-pi regions can reveal preferential delocalization pathways, while low values commonly occur at boundaries. Interpret connectivity and bottlenecks with the selected orbital subspace and plane geometry. Colors have no universal chemical meaning. A missing band may reflect slice position, sampling or selection rather than absent conjugation.

The map provides qualitative pi-electron evidence; it does not itself yield a ring current, quantitative aromaticity ranking or transport rate. Nonplanar sigma/pi separation is approximate and requires orbital inspection. If selection remains unresolved, report that gap rather than assigning a pathway from a polluted map.
