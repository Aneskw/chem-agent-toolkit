# File-level centroid processing

Read this route when several continuum datasets need conversion, a persistent converted dataset is needed, or no laboratory method for interactive APD was supplied. It uses MassLynx's automatic peak-detection parameter selection. It does not recreate a laboratory's custom processing method.

## Convert the selected inputs

For example, select the continuum datasets `sample-A.raw` and `sample-B.raw` acquired in the same polarity. These names and the file count are replaceable. Process each polarity with its corresponding parameter selection.

1. In the main MassLynx side bar select **Tools**, then **Accurate mass measure**.
2. In **File Selection**, locate the intended datasets under **Input File(s)**. Right-click/select each input so its red cross becomes a green tick. Check that the selected inputs are continuum data, not earlier centroid outputs.
3. Set **Process Type** to **Automatic Peak Detection**. The tool's name does not mean that the Spectrum window's **Process > Mass Measure** should be used for ADC data.
4. On the menu bar open **Parameters > Automatic Peak Detection parameters > Positive Ions**, or the negative-ion equivalent matching the acquisition. Select **Set Automatic Peak Detection parameters automatically**.
5. Leave **Perform Lock Mass Correction** unselected for centroiding without further correction. When correction is requested, select it only with the actual acquired reference and the appropriate supplied reference mass, polarity and correction settings. Use the installed parameter dialog **Help** for those fields. A generic reference mass is not interchangeable with the one used for acquisition.
6. Click **Process**. Locate the generated result dataset and record its full path against its source input. Waters documents a separate **AFAMM**-suffixed file for data that are centroided and lockmass-corrected. Do not assume that suffix identifies every uncorrected output. Keep original acquisitions and converted results distinguishable.

## Review the converted output

On the main page choose **File > Open Data File**. Browse to the generated dataset, select it in the Data Browser, choose **Spectrum** and click **OK**. Confirm the displayed filename is the conversion result. Select the required function and scan time as described in [the main workflow](../SKILL.md#select-and-process-a-spectrum).

Continue directly to the main workflow's **Export and interpret the selected result** section. The exported text is derived from the active converted spectrum and its displayed mass range; it is a different artifact from the full converted dataset. Do not apply APD to that centroid result again.

If processing produces no identifiable converted result or the result cannot be opened, retain the original inputs and report the failed conversion/output handoff. Do not substitute an unchanged input dataset while reporting conversion success.

The [official conversion procedure](https://support.waters.com/KB_Inf/MassLynx/WKB80734_How_to_convert_Continuum_data_to_Centroid_data), ANSWER steps 1-5, documents the input-selection indicators, automatic parameters and corrected output suffix. The [dataset-opening procedure](https://support.waters.com/KB_Inf/MassLynx/WKB46298_Cannot_open_the_Masslynx_data_files_acquired_from_the_Tune_page) supplies the Data Browser handoff for MassLynx 4.2.
