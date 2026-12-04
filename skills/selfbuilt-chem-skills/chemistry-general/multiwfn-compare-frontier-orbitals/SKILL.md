---
name: multiwfn-compare-frontier-orbitals
description: Inspect HF/DFT frontier-orbital energies and spatial character with Multiwfn, and produce selected
  orbital images and cube grids from supplied wavefunctions.
---

# Frontier-orbital inspection and export

Use Multiwfn to connect HOMO/LUMO-relative requests to actual orbital indices, occupations and energies, then generate native images, transferable cube grids, or both. This workflow requires supplied ground-state HF/DFT orbitals. Calculating the wavefunction is external preparation; coordinates or printed orbital energies cannot replace orbital coefficients. Virtual-orbital requests require an input retaining those orbitals.

## Environment and inputs

Use **Multiwfn 2026.11.29**, with its matching [manual](http://sobereva.com/multiwfn/misc/Multiwfn_manual_2026.11.29.pdf). Obtain the Windows 64-bit or Linux **full GUI** binary from the official [download page](http://sobereva.com/multiwfn/download.html). Extract the complete distribution. Windows can run the extracted executable directly. Linux GUI use requires a graphical session and the libraries/configuration in manual section 2.1.2, including Motif (`libXm.so.4`) and OpenGL; follow that setup before use. The Linux noGUI binary cannot deliver native images. Official support is at the [Multiwfn forum](http://sobereva.com/wfnbbs).

Supply:

- A Gaussian `.fch` or `.fchk` containing the desired orbitals, or a `.chk` plus an available, licensed Gaussian `formchk` utility. Gaussian acquisition/support starts at [Gaussian](https://gaussian.com/). Gaussian is unnecessary once a compatible formatted checkpoint is supplied.
- Species identity, charge, multiplicity, calculation method/basis/solvent and geometry provenance, where available.
- Requested labels (for example `h`, `h-2`, `h-3`, `l`), requested output modes and destination directory. For unrestricted inputs, specify alpha/beta spin; use the [conditional reference](references/spin-and-grid.md).

Use canonical HF/KS orbitals for the energy interpretation here. Natural/localized orbitals or excited-state/post-HF files require separate interpretation: an ordinary Gaussian formatted checkpoint from a post-HF or TDDFT task can still contain reference HF or ground-state KS orbitals. Do not relabel those as correlated or excited-state orbitals.

## Load and resolve orbital identity

Create a separate working directory per species because cube names are fixed. Example values below are replaceable paths and labels. In a prepared PowerShell session, with Gaussian `formchk` on PATH if conversion is needed:

```powershell
Set-Location 'D:\orbital-work\allene'
# Only for a binary checkpoint; inspect the resulting .fch or .fchk filename.
formchk allene.chk
& 'C:\Tools\Multiwfn_2026.11.29\Multiwfn.exe' '.\allene.fch' -set 'C:\Tools\Multiwfn_2026.11.29\settings.ini'
```

For an existing `.fchk`, pass that filename instead. `.fch` and `.fchk` are equivalent formats; renaming a binary `.chk` does not convert it. Preserve the converted file for reuse. On Linux invoke the full `Multiwfn` executable with the same input and `-set` arguments. The invocation directory is the current folder used for exports; launching by double-click on Windows instead uses the executable directory.

1. After the input loads, enter **main function `0`**. The console prints featured-orbital information and the GUI displays the molecule. Confirm species/geometry before proceeding.
2. Select **Orbital info. > Show all**. Preserve the console listing of index, energy, occupation and type; its energy columns are labelled `Ene(au/eV)`. Keep both units or label whichever you retain.
3. In the bottom-right selection box enter `h`, then `h-2`, `h-3` or `l` as requested, pressing Enter for each. These labels are supported for R/U/RO HF/KS wavefunctions. Resolve each to the actual index and occupation from the listing. For a closed-shell HOMO index H, `h-2` is H-2, not the second occupied orbital. Check that each requested index exists; an absent virtual orbital cannot be reconstructed from occupied coefficients.

Keep one selection table for both output modes: species, requested label, resolved index, spin/type, occupation, energy in a.u. and eV. Copy values from the loaded file; do not substitute values from a paper or another species.
## Native image mode

For each resolved orbital in function 0:

1. Keep **Other settings > Choose plotting wavefunction or density** on **Wavefunction** for signed orbital surfaces. Set the magnitude using **Other settings > Set isovalue**, or the isovalue slider. An example is `0.05` in atomic units of orbital amplitude; it is a replaceable visualization choice, not a universal threshold.
2. Set **Isosur. quality** to **high-quality** for a medium-sized molecule, increasing it if the surface is visibly coarse. Changing quality deletes the present surface: reselect the orbital to regenerate it. If lobes terminate at the box boundary, follow the linked grid reference before saving.
3. Choose a viewpoint exposing the region of interest. **Set view > Set rotation of viewpoint** allows explicit angles for repeatable views. Retain consistent isovalue, representation and comparable viewing orientation when comparing spatial character across species.
4. Click **Save picture** and save in the working directory with a species/orbital-specific filename and an offered image format. Record the actual saved path. Repeat for the other selections.

Default green and blue surfaces indicate positive and negative wavefunction regions. Record a phase-color legend if colors are changed. Save isovalue, grid quality/extent and viewpoint with the image record. **Tools > Write settings to GUIsettings.ini** can preserve visualization state; its destination is the current folder unless `Multiwfnpath` redirects it to that directory. Record its actual location rather than assuming it accompanies the images.

## Cube mode

Click **RETURN** to close the GUI and return to the main menu while retaining the loaded wavefunction. Select **`200`**, then **`3` (Generate cube file for multiple orbital wavefunctions)**.

1. Enter the selected orbital indices in the requested comma/range format, for example `3,5,9-17`. Those numbers illustrate syntax, not a recommended orbital set. Use the actual resolved indices from your selection table. For a restricted single-determinant input, supported relative labels such as `h-3` and `l+2` may also be used; follow the displayed prompt for combining labels. For unrestricted export use the reference's combined-index rule.
2. Define the grid. For an ordinary medium-sized molecule, **`3` (high-quality)** is a useful starting point. It allocates roughly 1.7 million points, not a fixed spacing; larger boxes lower spatial resolution. Inspect the resulting spacing/range. The [grid reference](references/spin-and-grid.md) covers increased extent, explicit spacing and matching an existing cube.
3. Choose **export scheme `1`** for separate files such as `orb000003.cub`, where the six-digit suffix is the orbital index. This is the normal portable handoff. Choose **scheme `2`** when the receiving viewer supports multiple orbital datasets in one cube; it writes **`orbital.cub`** in the current folder.

These grids contain signed orbital wavefunction samples, not probability density. Cube export calculates its own grid; do not assume the GUI grid or appearance settings transfer. Isovalue is a subsequent rendering choice and does not change the exported amplitude samples. Copy or rename files with species-specific names after export, retaining the original index-to-file mapping. Before another species/export, preserve existing fixed-name outputs.

## Deliver and interpret

Deliver the selection table, requested images/cubes and a short settings record containing input path, calculation provenance, Multiwfn version, actual output paths, phase legend, image settings and cube grid parameters. For a combined cube, retain the ordered orbital selection so the recipient can select the intended dataset. Record any missing requested orbital explicitly.

Inspect saved images or cube isosurfaces for clipping, omitted lobes and coarse-grid artifacts. A missing surface can mean no sampled amplitude reaches the chosen isovalue, a truncated box, or no selected orbital; resolve the cause before claiming absence of orbital character. Reduce the isovalue or enlarge/refine the grid as appropriate and record changed settings.

Describe localization, nodal structure and energies as properties of the supplied calculation. An overall orbital sign is arbitrary: phase colors are neither charge signs nor interaction-strength scales. Probability density is a different quantity; if **Density** is intentionally selected, label it and do not interpret its surface using a positive/negative phase legend. Orbital-energy gaps and pictures support comparison but do not themselves provide activation barriers, interaction energies or proof of a reaction pathway. Compare energies across species only with their calculation conditions identified.
