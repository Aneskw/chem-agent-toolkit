---
name: freestyle-extract-and-review-mass-spectra
description: Select acquisition-matched Thermo RAW scans and export spectra with FreeStyle, including full-scan
  or MS/MS review and an optional peptide-fragment interpretation route.
---

# Extract reaction-monitoring spectra with FreeStyle

Produce numerical m/z–intensity data tied to the original acquisition filter and scan/time selection. Choose full-scan measurements for ion review or acquired product-ion measurements for fragmentation review. Selected-transition data cannot provide an unmeasured full fragmentation spectrum.

## Prepare the workstation and inputs

Use **FreeStyle 1.8 SP3 (1.8.91.0)**, supplied with **Xcalibur 4.8 SP1 (4.8.67.0)** and **Foundation 3.1 SP11 (3.1.387)**. This package targets that bundle's documented **US-English Windows 11 x64 IoT Enterprise LTSC 24H2** environment with .NET Framework 4.8 or later and interactive GUI control.

External preparation: an administrator obtains the bundle from the official [Thermo software download portal](https://thermo.flexnetoperations.com), subject to portal access and the EULA, and follows the [4.8 SP1 release notes](https://docs.thermofisher.com/api/khub/documents/IbcsrBIfco~aWGbUoEEhoA/content). Unzip to a local drive and launch `ThermoLauncher.exe` > **Xcalibur 4.8 SP1**, which includes FreeStyle and Foundation. Desktop, USB, network and mapped-drive installation locations are unsupported. Use the release notes for hardware requirements and existing-system upgrades.

Supply readable Thermo `.raw` measurements, acquisition context, an analysis question specifying polarity/experiment and relevant scans or times, and an output folder outside Program Files. For product-ion data, identify the required precursor and activation conditions. Retention times are in minutes; masses are m/z. Original measurement acquisition and file readability are external prerequisites. Preserve unreadable legacy files and obtain vendor-supported readable measurements before proceeding.

Acquisition, custom ion-source operation, ion-mobility separation, quantitative assay development and definitive structural assignment are outside this task.

## Select a spectrum

Example paths and interval are replaceable: `D:\reaction-review\input\reaction01.raw`, `D:\reaction-review\exports`, and **1.78–2.35 min**. Choose actual values from the experiment and question.

1. Start **Thermo FreeStyle > FreeStyle** from Windows Start. Choose **File > New Workspace**, select the RAW file and click **Open**. A mass-spectrometry RAW opens with a TIC chromatogram and a spectrum of the first scan in the default layout. If needed, **Workspace Options > Spectrum > Insert View** adds a spectrum view.
2. Right-click the spectrum and choose **Ranges**. In its row, select **Release** to disconnect it from the chromatogram. This makes **File Name**, **Detector Type** and **Filter** editable; linked spectra inherit those choices from their chromatogram. Confirm the input path, select the MS detector, and choose a scan filter present in that file that matches polarity, experiment, acquired mass range and any required precursor/activation conditions. Keep **Display** selected. This released-spectrum route keeps subsequent chromatogram clicks from changing the selected result.
3. Choose one mode in the same dialog:
   - **Single scan:** enter a supplied **Scan Number**, or one **Retention Time**, then click elsewhere in the row. The other field updates to the actual scan/time. Check it against the intended acquisition event.
   - **Interval average:** enter `1.78-2.35` (replace with the intended bounds) in **Retention Time**. FreeStyle uses a time range to construct an averaged spectrum; the corresponding **Scan Number** range updates. Retain the selected filter so the average represents the intended acquisition conditions.
4. For ordinary extraction without added background subtraction, leave **Subtract Background** off. Click **Apply** for averaging, then **OK** to close the dialog. Do not add smoothing, deconvolution or other processing unless the supplied analysis method calls for it; record any such treatment separately.
5. Inspect the resulting spectrum header: file, scan number/range, RT, **AV** (averaged scan count), polarity, full filter, mass range, **NL** (normalized intensity level) and any **SB** background-subtraction information. Resize the view if the header is hidden. Record the actual values rather than assuming the inclusive scan-number span equals the filtered scan count. Confirm the acquired profile/centroid data type from the filter/acquisition context.

If selection controls are disabled, check the **Release** state. For an empty or unexpected spectrum, check input file, detector, filter, selected interval and acquired mass coverage before interpreting missing ions. Keep different precursors, polarities and activation conditions as distinct selections.

## Export and preserve the selection

**Numerical CSV:** click the selected spectrum plot, open **Workspace Options > Exports > Export Selection As**, and select **To CSV File** in the Copy to Clipboard/Export dialog. Confirm with **OK**; in Export Data, choose the output folder, a distinct filename such as `reaction01_fullscan_avg.csv`, and **Save**. Use the CSV's actual column headings and numerical data, preserving m/z precision and intensity values. The **To Clipboard in EMF** option copies an image, not a numerical table.

For inspecting peak positions, intensities and relative intensities in a table, select the spectrum and choose **Workspace Options > Reports > Spectrum List**. Match the list to the selected spectrum before exporting that view through **Export Selection As > To CSV File**. Preserve any flags that affect interpretation; `S`, for example, identifies detector saturation.

Save a companion record such as `reaction01_fullscan_avg-selection.txt` with:

- Original absolute RAW path and acquisition identity/date, FreeStyle version, and analysis question.
- Single-scan or average mode; requested time/scan selection and actual scan/time bounds, **AV**, complete acquisition filter and mass range, profile/centroid type, processing state and **NL**.
- CSV path and column meanings, plus the derived RAW path if made.

Capture this information from the original selection before opening another file. Confirm the saved numerical rows correspond to that selection. Repeat with distinct output names for each acquisition condition. The record supplies provenance independently of what headers the CSV contains.

**Derived spectrum RAW when requested:** select the spectrum plot and choose **Workspace Options > Exports > Write to .RAW**. In Export Data, choose the destination folder, rename as needed and **Save**. FreeStyle initially appends `Scan[scan number]` to the source filename. This export supports single scans and averaged spectra and contains only the selected spectrum plus sample data. The **File Header acquisition date/time becomes the export date/time**; creation is recorded in the Audit Trail. APD data, when present in the original, are omitted. Deliver it with the selection record and preserve the original multi-scan RAW separately; do not infer original acquisition provenance from the derived file's date.

## Interpret the result

Treat intensity as measured signal under the recorded acquisition and processing conditions. Preserve absolute and relative intensity distinctions and the normalized level; equal plotted heights in normalized views do not establish equal concentrations. Averaging summarizes the selected scans and can obscure variation over that interval.

Export precision does not improve instrument resolution, calibration or mass accuracy. Evaluate mass matches against the instrument's documented performance. Missing filtered signal or a peak outside acquired coverage does not establish chemical absence. Mass and fragmentation matches support assessment of proposed ions; they do not alone identify a unique intermediate or establish a mechanism.

For interface details, consult the [FreeStyle 1.8 SP3 User Guide](https://docs.thermofisher.com/r/FreeStyle-User-guide), particularly **Select Spectra from the Spectrum Ranges dialog box**, **Spectrum Ranges dialog box**, **Export or print the contents of a view or workspace**, and **Export a selected spectrum to a new raw data file**.

## Conditional review routes

For supplied peptide identities and b/y fragment hypotheses, read [peptide MS/MS review](references/peptide-msms.md). Scan selection remains acquisition-specific; peptide assignment conventions do not apply to arbitrary small-molecule fragments.

For an existing environment specifically requiring Xcalibur **Qual Browser**, use [that interface's procedure](references/qual-browser.md). The main FreeStyle menus and export formats do not transfer to Qual Browser. Select the route matching the actual installed application; the legacy route is not a reason to install it instead of the main supported bundle.
