---
name: spectragryph-characterize-ftir-spectra
description: Process measured FTIR data in Spectragryph to review band positions and widths and export numeric spectra and plots, for one sample or a comparison set.
---

# Review and export FTIR bands with Spectragryph

Use measured spectral files or numeric columns with known axis types and units. Acquisition, background/reference measurement and instrument calibration must already be supplied. This workflow produces spectral features and processed measurements; it does not identify a compound or determine concentration from ATR spectra. Spectrum images are not numeric inputs.

## Environment and inputs

Use **Spectragryph 1.2.16.1** on Windows 10 or 11. Obtain it from the [official download/setup page](https://www.effemm2.de/spectragryph/down.html). Install with administrator permissions for SPC read/write support. The download is a limited trial; obtain the appropriate noncommercial or commercial license through the [official licensing entry](https://www.effemm2.de/spectragryph/down2.html). No spectrometer connection is needed for existing data.

Supply the sample identifiers, acquisition resolution if available, x units (normally wavenumber in cm⁻¹), and y representation (absorbance or transmittance, with its units/scale). For a comparison set, supply these for every trace.

| Input route | Preparation |
|---|---|
| JCAMP-DX `.dx/.jdx` or Thermo/GRAMS `.spc` | Export the measured spectrum with its axis metadata. Other supported instrument formats are listed in the [official readable-format table](https://www.effemm2.de/spectragryph/docs/Spectragryph_Filetypes_Manufacturers.pdf). A shared extension alone does not establish the vendor format. |
| Clipboard numeric data | At least two columns: x/y. Multiple traces may use x/y/y or x/y/x/y arrangements. Axis-type metadata may occupy the row above the values, with optional spectrum names above that. Without metadata, import uses defaults, usually wavelength and absorbance. Set the defaults under **File > Options > file open, save** to the supplied types before importing unlabeled columns. |

## Import and preserve the data

For a representative run, use supplied files `sample.jdx` and optionally `comparison.jdx`, containing wavenumber/absorbance data. These names and the output names below are replaceable.

1. Start Spectragryph and use **File > Open** (`Ctrl+O`) to load one file, or select both files for a comparison. For numeric columns, use **Paste Data from Clipboard** and resolve the column-layout prompt when present.
2. Verify the trace identities, imported axis types and units. The newest file can change the plot's display axes. Under **Plot/Views**, **Change x axis** and **Change y axis** select a physical display representation. These are on-the-fly display calculations, not changes to the stored data. Renaming an axis title does not repair wrong import metadata: correct the metadata/defaults and reimport.
3. Use **File > Save Data as** to save `imported.sgd`. SGD retains spectra, metadata and styling. Keep the original input files.
4. For processing, duplicate the current spectra tab using its duplicate-tab control. For a single sample, use spectrum selectors for that sample. For a comparison set, apply all-spectrum operations only when they are appropriate for every included trace.

## Correct a baseline only when needed

Skip this step when the supplied data already have an appropriate baseline. Do not select a correction solely to make spectra look alike.

Open **Process > Advanced Baseline subtraction**, then its dropdown **Baseline Options**. Preview the selected spectrum before applying:

| Choice | Consequential controls |
|---|---|
| Linear | **Slope** changes the baseline angle; **offset** shifts it vertically. Use for a straight baseline. |
| Adaptive | Removes broad underlying features while retaining peaks. Smaller **coarseness** makes the baseline fit more tightly; **offset** shifts it. Inspect whether the proposed baseline follows real bands rather than background. |

Select the spectrum at the top of the dialog. For a comparison set, select **treat all spectra** and retain **individual baseline** so each trace gets its own baseline. Leave **remove all** unchecked to retain originals, and **keep legend** unchecked so processing adds a distinguishing legend suffix. Record the algorithm and parameter values, then click **Apply**. The main ribbon button can apply the currently configured correction to all spectra when that scope is selected; avoid applying it again inadvertently.

Processing can leave original and corrected traces together. Before all-spectrum analysis or export, create a clean **Spectra view** with **File > New View** and copy only the intended traces into it by dragging each trace onto the destination tab header. If baseline spectra were also created, keep them out of the analysis set. Preserve which input trace produced each corrected trace.

## Extract bands from the analysis set

Use the imported or corrected analysis tab, with a wavenumber x axis. For band extraction from either absorbance or transmittance inputs, use **Plot/Views > Change y axis** to select absorbance display. This changes the display representation, not the stored input values. Set the visible x range to the region to be reported, then open **Analyze > Peaks & FWHM** and leave **inverted** unchecked.

| Control | Meaning |
|---|---|
| Spectrum selector | Chooses the trace whose results are being inspected. |
| Peak finding threshold | Lower limit for detected peaks. |
| Search interval | Smaller values find less prominent features. |
| Inverted (find minima/ transm. maxima) | Leave unchecked for absorption-band detection: normal mode detects absorbance maxima or transmittance minima. Checking it selects absorbance minima or transmittance maxima. |
| Copy Peak Data | Copies the selected trace's positions and FWHM list to the clipboard. |
| Copy All Data | Copies a concatenated peak list for all spectra in the analysis set. |

Inspect each list against its trace. Choose threshold and search interval for the supplied data; there is no fixed setting for every FTIR spectrum. Record the visible range and settings. If a list is empty, check the selected trace, visible range and threshold, and confirm absorbance display with **inverted** unchecked before concluding that no feature is present.

Paste **Copy Peak Data** into a table saved as `sample-bands.tsv`, or **Copy All Data** into `comparison-bands.tsv`. Retain sample identities, position/width units and the settings used. Check the copied values against the displayed features before reporting. Preserve any `--` FWHM entries as missing widths, not zero. Report available FWHM values as the tool's spectral-feature widths; do not infer measurement uncertainty from the number of printed digits.

## Save spectra and figures

Use explicit output paths in **File > Save Data as** and **Save Plot as**. The analysis tab's contents determine which traces are included.

| Deliverable | Operation and meaning |
|---|---|
| `analysis.sgd` | Save the analysis spectra and metadata for reopening. |
| `analysis.csv` | Numeric export with paired x/y columns, spectrum names and axis-type headers. Read those headers downstream; do not assume a displayed axis conversion rewrote the stored values. |
| Optional `analysis.dat` | Common-grid export: spectra are interpolated to shared x values, with wavelength and wavenumber as the first two columns. Use only when the downstream task requires this transformation. |
| `analysis.pdf`, `.svg` or `.png` | **Save Plot as** exports the current plot. It does not replace numeric spectral data. |

For separate files per trace, use **File > Batch Export Data**, select CSV or JCAMP-DX, choose an explicit destination and naming scheme, then **Export!**. Confirm that only the intended analysis traces are loaded before using this route.

Deliver the numeric band table, spectral export and plot together, with input-to-output identities, units, acquisition resolution when supplied, baseline treatment and peak-search settings. Compare spectra only with their representations and processing history stated.

For interface details, consult the official [File](https://www.effemm2.de/spectragryph/about_help_manual_file.html), [Process](https://www.effemm2.de/spectragryph/about_help_manual_process.html), [Analyze](https://www.effemm2.de/spectragryph/about_help_manual_analyze.html) and [Plot/Views](https://www.effemm2.de/spectragryph/about_help_manual_plot.html) manual sections.
