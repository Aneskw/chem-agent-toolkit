---
name: imagej-measure-calibrated-roi-geometry
description: Measure calibrated line widths, region areas or Feret dimensions in ImageJ with reviewed ROIs, preserving
  image identity and optional longitudinal subject/time mapping.
---

# Calibrated pore geometry with ImageJ

## Prepare the image and measurement definition

Use **ImageJ 1.54t** with a desktop GUI. Obtain a platform distribution from the [official download page](https://imagej.net/ij/download.html); extract it and use **Help > Update ImageJ** to select 1.54t, then restart. Bundled Java distributions are available, including 64-bit Java 8 for Windows; the platform-independent ZIP requires Java already installed.

Supply an image ImageJ can open, such as TIFF, trustworthy spatial calibration or a visible known-distance reference, specimen/image identifiers, and a rule for which pores and boundaries/endpoints to select. Image acquisition and that scientific selection rule are external preparation. Work on one 2D image and one measurement mode at a time; select the intended plane externally if the input is a stack.

| Mode | Selection to create | Result and meaning |
| --- | --- | --- |
| Endpoint width | Straight line joining endpoints defined by the supplied width convention | `Length`: distance along that line in calibrated length units |
| Outlined region | Closed polygon or freehand area around each selected pore | `Area`: projected area in squared calibrated units; `Feret`: maximum caliper diameter; `MinFeret`: minimum caliper diameter |

These measures describe different geometry. Do not choose endpoints, substitute Feret for a requested width, or convert area to diameter without a supplied scientific definition.

## Calibrate and annotate

For example, open `spec01_img01.tif` with **File > Open**. If its spatial calibration is trustworthy, verify the unit and pixel dimensions through **Image > Properties**. Otherwise draw a straight line over a known scale reference and open **Analyze > Set Scale**. Enter the reference's Known Distance and Unit of Length; ImageJ fills Distance in Pixels from the line. A scale bar labelled 10 um would use Known Distance `10` and unit `um`; this is a replaceable example, not a required pore size. Retain a known pixel aspect ratio; use `1` only for square pixels. Leave **Global** off so this calibration does not override other images.

Open **Analyze > Tools > ROI Manager**. Save any existing unrelated ROIs before clearing its list. Draw each selected pore line or closed boundary, click **Add** (or press `T`), and **Rename** it with an identifier such as `spec01_img01_pore001`. Use unique ROI names without dots and at most 30 characters so the full ROI identifier survives in Results labels; map longer specimen/image identifiers in the measurement record. After editing a saved selection, click **Update** to commit the change. Exclude the calibration line from the pore list.

Alternatively use ROI Manager **More > Open** to load matching `.roi` files or a ROI ZIP. In **More > Options**, disable **Restore ROIs centered**; select each ROI to verify its position on the original image. ROIs belong to image coordinates: do not apply them to resized/cropped images or assume their filenames establish image identity. Keep only this image's ROIs in the manager.

## Measure and export

In **Analyze > Set Measurements**, select **Display label**, set **Redirect to** `None`, and turn **Limit to threshold** off. Then set the mode:

- **Endpoint width:** clear the measurement-type checkboxes; straight-line measurement supplies `Length` without a separate Length checkbox.
- **Outlined region:** enable **Area** and **Feret's diameter**. This yields `Area`, `Feret` and `MinFeret` plus the associated Feret angle/coordinates.

Choose sufficient decimal places for your unit. Keep modes in separate tables so line-only and area-only columns cannot be mistaken for missing pore measurements.

Save previous Results before the next step: **Clear Results erases the current table**. With the calibrated image active and its reviewed ROIs loaded, create a macro using **Plugins > New > Macro**, paste the following, and use the editor's **Macros > Run Macro**. It measures all ROIs and exports to an existing directory you choose. Replace `stem` with a unique image/mode identifier; use a fresh stem or directory to avoid overwriting an earlier export. The same macro serves both modes after their GUI settings above.

```ijm
out = getDirectory("Choose measurement output directory");
stem = "spec01_img01_outline";
if (roiManager("count") == 0)
    exit("No pore ROIs loaded; create or open reviewed selections first.");
run("Clear Results");
roiManager("deselect");
roiManager("measure");
roiManager("deselect");
roiManager("save", out + stem + "-rois.zip");
saveAs("Results", out + stem + "-measurements.csv");
```

Deselect means **measure all listed ROIs**, not measure none. ROI Manager applies them to the active image. The directory chooser returns a path with its separator, so these output paths do not depend on the working directory. This example changes the Results table and measurement state; it does not draw into or overwrite the source image.

Keep these together:

- `*-measurements.csv`: measurement rows with image/ROI labels.
- `*-rois.zip`: editable selections; reopen on the matching image through ROI Manager **More > Open**.
- The original image and a small measurement record containing its path, specimen/image ID, mode and endpoint/boundary convention, unit, pixel width/height or calibration reference and pixel distance. A ROI ZIP is not a replacement for the source image and calibration record.

For the line mode, use a stem such as `spec01_img01_line` and read `Length`; for the region mode above, read `Area`, `Feret` and `MinFeret`. Repeat the calibration, annotation and export sequence for each image, saving and clearing the prior image's ROI list first. If ImageJ reports a save error, treat the output pair as incomplete; retain the current ROIs and Results and re-export to a writable location.

## Interpret the measurements

Check the Results labels against the saved selections and confirm one row per intended pore ROI. If no spatial calibration was established, lengths are pixels and areas are square pixels, not physical pore dimensions. No selections or no rows means no completed measurement; it does not mean zero-sized pores. A direct **Analyze > Measure** with no selection measures the whole image, so it cannot stand in for missing pore annotations. Unexpected non-finite values or missing mode-specific columns call for checking selection type and measurement settings.

These are measurements of selected geometry in the image plane. Retain specimen/image/pore identifiers in downstream summaries. **Analyze > Summarize** provides mean, SD, minimum and maximum of the current numeric columns, but pooled pore rows do not establish the number of independent specimens. Report the selected metric, units, numbers of specimens/images/pores and supplied sampling convention with any summary.

For interface lookup, consult the [Analyze menu guide](https://imagej.net/ij/docs/guide/146-30.html) for Set Scale, Set Measurements and ROI Manager, or the [macro reference](https://imagej.net/ij/developer/macro/functions.html) for `roiManager` and `saveAs`.

## Longitudinal area measurements

For serial photographs with independently reviewed boundaries and image-specific scale, read [longitudinal areas](references/longitudinal-areas.md). It supplies per-image ROI saving and subject/time mapping. Do not reuse another time point's boundary or calibration without a verified coordinate/scale relationship. Empty or missing ROIs are unmeasured observations, not zero area.
