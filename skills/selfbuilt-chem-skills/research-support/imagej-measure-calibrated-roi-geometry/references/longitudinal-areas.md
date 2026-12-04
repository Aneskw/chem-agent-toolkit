# Calibrated wound areas across serial photographs

Use ImageJ 1.54t to produce an area table and editable wound annotations. This workflow measures reviewed regions in photographs; it does not supply automated segmentation, healing percentages, or interval healing rates.

## Prepare ImageJ and the inputs

Obtain ImageJ from the [official download page](https://imagej.net/ij/download.html). Choose a platform distribution bundled with Java, or the platform-independent ZIP if Java is already available. Extract it and launch ImageJ. Use **Help > Update ImageJ** to select **1.54t**, restart, and verify the version in **Help > About ImageJ**. Use the desktop interface for calibration and boundary review.

Supply:

- Original photographs readable by ImageJ, such as JPEG, PNG or TIFF, with an unambiguous subject and time for each image. Include a wound identifier when a subject has multiple wounds.
- Trustworthy calibration for each photograph: verified spatial metadata or a visible known-distance reference applicable to the wound plane. Image dimensions alone do not establish physical scale. Obtain suitable photographs/calibration externally if these are missing.
- A consistent wound-boundary convention supplied by the study owner, including treatment of scab, obscured edges and disconnected regions. Do not infer this convention from image color.
- Optionally, matching ImageJ `.roi` files or ROI ZIP archives made on the same image geometry. An ROI from another day is not a matching boundary simply because the subject is the same.

Create an output directory. Maintain an `image-map.csv` with `subject_id`, `time_value`, `time_unit`, `image_path`, `roi_name`, `roi_zip`, `spatial_unit`, and `calibration_reference`. Record the calibration values used (known distance and its pixel span, or verified pixel width/height) with that reference. Retain the supplied boundary convention alongside the mapping. Example identifiers below, including `S01`, day `3` and paths, are replaceable; calibration values must come from the actual photograph.

## Calibrate and review each photograph

1. At the start of a measurement session, save any existing Results table, then use **Analyze > Clear Results** once. Open each photograph separately with **File > Open**. Keep this session's Results table while processing subsequent images.
2. Check **Analyze > Set Scale** for the active image. Disable **Global** so one photograph's scale is not applied to all photographs. Verify existing calibration against its provenance, or draw a straight line along the known-distance reference and reopen Set Scale. Enter **Known Distance** and **Unit of Length**; ImageJ fills **Distance in Pixels** from the line. Use a common length unit, such as `mm`, across the series. Keep **Pixel Aspect Ratio** at 1 only for square pixels; otherwise use the verified ratio. Record the scale before proceeding. A nominal initial wound diameter does not calibrate later photographs.
3. Open **Analyze > Tools > ROI Manager**. After saving the previous image's annotations, empty its list; the macro equivalent is `roiManager("reset");`. This deletes stored ROIs, not Results rows.
4. Choose the boundary route:
   - **Trace:** use the polygon or freehand **area** selection tool to outline the wound according to the supplied convention. Click **Add** in ROI Manager, then **Rename** to a unique label such as `S01_day03_wound1`.
   - **Import:** under ROI Manager **More > Options**, disable **Restore ROIs centered**, then use **More > Open** to load a matching `.roi` or `.zip`. Select the intended ROI and inspect its placement on the original photograph. Do not reuse it after resizing, cropping or rotating the image without a verified coordinate transformation. If you edit the outline, click **Update** to replace the stored ROI.
5. Select the intended ROI in the list and confirm the restored outline encloses the intended wound. Reject line/point selections and accidental full-frame selections. Imported archives can contain several ROIs: choose the correct entry explicitly. Do not use Multi Measure across a stack of differently calibrated photographs.

## Measure and save

In **Analyze > Set Measurements**, enable **Area** and **Display label**, disable **Limit to threshold**, and set **Redirect to: None**. Threshold restriction would change the measurement from the whole outlined region to only thresholded pixels. Display label retains the image name and ROI name in Results.

With the correct photograph active, click the intended ROI and use ROI Manager **Measure**. Verify that one row was appended and that its label matches the image and ROI. A missing selection can cause ordinary Analyze > Measure to measure the whole image; an unselected ROI Manager list measures all stored ROIs.

The following ImageJ macro excerpt is an alternative measurement/export handoff **after** calibration and review. Paste into **Plugins > New > Macro** and run it. It assumes the intended ROI is entry **0** (the first entry), the Results table belongs to this session, and `D:/wound-study/out/` already exists. Change the index when importing a multi-ROI archive. Run this instead of the GUI Measure action to avoid duplicate rows.

```ijm
roiManager("select", 0);
roiManager("measure");
setResult("Subject", nResults-1, "S01");
setResult("Time", nResults-1, 3);
setResult("TimeUnit", nResults-1, "day");
setResult("AreaUnit", nResults-1, "mm^2");
updateResults();
roiManager("deselect");
roiManager("save", "D:/wound-study/out/S01_day03.zip");
saveAs("Results", "D:/wound-study/out/wound-areas.csv");
```

`AreaUnit` is a descriptive column, not a unit conversion: set it to the square of the actual calibrated length unit. With GUI measurement, retain subject/time and units through `image-map.csv`. Save all reviewed ROIs for the current photograph in its own ZIP before resetting ROI Manager or closing the image. The ZIP contains annotations, not the photograph or a substitute for its calibration record.

Repeat calibration, review and measurement for each subject/time image. Saving Results to the same CSV writes the accumulated table; it does not append a separate disk-only record. Preserve the original images and deliver `wound-areas.csv`, per-image ROI ZIPs, `image-map.csv` and the boundary convention together. Reopen the matching photograph and its ROI ZIP for later boundary edits; re-establish its documented calibration before remeasurement.

## Interpret the result

**Area** is the selected region's area in squared calibrated units (for example, mm²); without calibration it is pixel area. It describes the region in the photograph under the supplied boundary convention. Comparisons require consistent boundary interpretation and trustworthy per-image scale; the table does not quantify calibration or tracing uncertainty.

An empty ROI list, untraceable boundary, missing photograph or invalid calibration is an unmeasured observation. Record that status in the mapping and resolve the input problem before claiming a calibrated result. An absent ROI does not establish complete healing and must not be replaced with zero area. Check unexpected full-frame areas, wrong labels, duplicate rows and mixed units before longitudinal use. No normalization or rate formula is supplied here.

For interface details, use the official [Analyze and ROI Manager guide](https://imagej.net/ij/docs/guide/146-30.html) and [macro function reference](https://imagej.net/ij/developer/macro/functions.html).
