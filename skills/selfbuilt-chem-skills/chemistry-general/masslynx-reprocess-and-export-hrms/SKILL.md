---
name: masslynx-reprocess-and-export-hrms
description: Reprocess acquired Waters small-molecule HRMS datasets in MassLynx, select centroid spectra, and export
  mass/intensity pairs for comparison with expected ion masses.
---

# Reprocess and export small-molecule HRMS spectra

Use the Spectrum window for selected-scan review and export. For persistent centroid datasets or several continuum inputs, first follow [file processing](references/file-processing.md), then return to the shared review/export steps below. Already-centroided spectra need no further centroid conversion.

## Environment and supplied inputs

Use licensed **MassLynx 4.2 SCN 1051** on a supported Waters workstation. The [desktop version guidance](https://support.waters.com/KB_Inf/MassLynx/WKB5817_What_is_the_latest_version_of_MassLynx_for_desktop_or_post-processing) lists Windows 11 Enterprise LTSC 2024, 64-bit, on Waters Lenovo P5 6 Core; or Windows 10 Enterprise LTSC 2021, 64-bit, on Waters Lenovo P5 6 Core, P5 12 Core or P520. Install the licensed media with **no instrument** selected for processing only. Obtain software through the entitlement platform or Waters using the [official acquisition instructions](https://support.waters.com/KB_Inf/MassLynx/WKB10982_How_to_request_a_Masslynx_software_upgrade).

Supply these before processing:

| Input | Material meaning |
| --- | --- |
| Native dataset | Accessible MassLynx `.raw` dataset with its contents preserved, rather than an isolated internal `.dat` file. |
| Acquisition context | Function number/type, polarity, scan time or analyte interval, continuum/centroid status and calibration status. |
| Expected ion | Ion formula/adduct, charge and expected **m/z**, with any laboratory acceptance criterion supplied separately. |
| Processing method | For interactive continuum processing, laboratory APD settings; use the automatic file-processing route if these are absent. |
| Reference information | Required only when applying lockmass correction: the reference actually acquired, its appropriate mass/polarity and the laboratory correction settings. |

Sample preparation, acquisition and suitable instrument calibration are external preparation. A centroiding operation does not establish that calibration is valid. Check existing correction history before applying a further correction.

## Select and process a spectrum

Example task: inspect a positive-ion dataset named `sample-A.raw` at a supplied scan time in the known MS function, then export a region around a supplied expected m/z of 264.1058. The name and target mass are replaceable; use the acquisition's actual time and function.

1. If the dataset is already represented in the Sample List, highlight its row using the row number and click **Spectrum**. Otherwise, on the main MassLynx page choose **File > Open Data File**, browse to the dataset, select its `.raw` entry, choose **Spectrum** in the Data Browser and click **OK**. Use the same browser to open a converted dataset.
2. In Spectrum choose **Display > Spectrum > At**. Enter the supplied acquisition time, select the intended function, and click **OK**. This selects the nearest recorded scan, not an interpolated spectrum. Confirm the displayed dataset, function and actual scan time.
3. For an already-centroided spectrum, proceed to export. For continuum data, activate the intended spectrum and choose **Process > Automatic Peak Detection**. Apply the supplied APD method; consult the installed dialog **Help** for parameter meanings. Enable lockmass correction or background subtraction only when the supplied method calls for it and its required information is available. If no APD method is supplied, use the automatic file-processing route linked above.
4. Review the resulting centroid spectrum and keep it as the active spectrum for export. For ADC data from QTof/Tof instruments, use Automatic Peak Detection: **Process > Mass Measure** is not the appropriate conversion route.

## Export and interpret the selected result

1. Fit the mass range needed for the comparison in the active centroid spectrum. Include the expected ion and any neighboring peaks needed for interpretation. **Only the displayed mass range is copied.**
2. Choose **Edit > Copy Spectrum List**, open Notepad, paste, and save as a text document, for example `sample-A-centroid.txt` in the chosen results directory. This is an exported spectrum, not a replacement for the native dataset.
3. Read the text as tab-separated **mass, intensity** pairs. For these spectra the mass coordinate represents m/z; intensity is the exported spectral intensity, not concentration or reaction yield.
4. Report the observed m/z alongside the supplied expected ion/m/z. Include source dataset, actual function and scan time, conversion settings, correction status and exported mass range so the comparison can be traced to the selected data.

Do not treat an absent expected peak as proof of compound absence. First resolve the dataset, function/polarity, scan and displayed-range selection. If conversion fails or no centroid result is produced, report the failed processing step rather than exporting the original continuum trace as a peak list. If the native dataset cannot open, select its complete `.raw` entry through the Data Browser instead of double-clicking an internal `.dat`.

Use a supplied mass-error criterion only with its stated calibration and ion-assignment conditions. Mass agreement supports the proposed ion assignment; it does not uniquely establish molecular structure. Preserve unresolved adduct/charge or calibration uncertainty in the result.

For interface lookup, see the [MassLynx 4.2 Getting Started Guide](https://help.waters.com/content/dam/waters/en/support/usermanuals/2025/715009602/715009602v00.pdf), sections 6.3-6.4, and the [Interfacing Guide](https://help.waters.com/content/dam/waters/en/support/usermanuals/2006/71500123505/71500123505v01.pdf), section 2.5.3, for the displayed-range and tab-separated export contract.
