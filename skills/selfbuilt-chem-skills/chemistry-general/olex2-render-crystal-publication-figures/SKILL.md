---
name: olex2-render-crystal-publication-figures
description: Prepare labelled PNG or PostScript crystallographic figures in Olex2 from an existing refined RES or
  CIF model, including displacement-ellipsoid probability and export sizing.
---

# Crystallographic figures with Olex2

## Setup and inputs

Use **Olex2 1.5 RELEASE** from the [official installation page](https://www.olexsys.org/olex2/docs/getting-started/installing-olex2/). Choose the RELEASE channel in the Windows installer and satisfy its Visual Studio Redistributable prompt if needed. The same page supplies the Mac installer and Linux archive; on Linux launch with the archive's `start` script.

Supply an already refined `.res` or crystallographic `.cif` model. Anisotropic displacement parameters must already be present for ellipsoid rendering. Reflection data and SHELX executables are unnecessary for this presentation workflow. Structure solution, refinement and new uncertainty estimates are separate tasks.

Work with a copy of the supplied model in its own directory, for example:

| File | Role |
| --- | --- |
| `figure-work/sample.res` or `sample.cif` | Supplied refined model; keep its structural parameters intact |
| `figure-work/structure.png` | PNG export |
| `figure-work/structure.ps` | Alternative PostScript export |

Drag the model file into Olex2. Opening the structure establishes its working folder for exports. Loading a SHELXL CIF with embedded reflections/model data may also extract those files into this folder; they need no further processing for illustration.

## Prepare the shared view

The following commands are typed **inside Olex2**, not in an operating-system shell. Use the same prepared view for either output mode.

1. Press **Esc** to clear selections before applying a whole-model style. With atoms selected, drawing styles apply only to that selection.
2. Enter:

   ```text
   telp 30
   compaq -a
   ```

   Here `30` is a replaceable ellipsoid probability percentage; choose the value required for the figure. The documented default is 50%. Anisotropic atoms appear as ellipsoids; isotropic sites remain spheres sized from their Uiso values. `compaq -a` centres and fits the model.
3. Under **Tools > Images**, choose **non-H** to label non-hydrogen atoms, **hetero** to label atoms other than carbon and hydrogen, or select particular atoms and click **selected**. These graphical labels are distinct from model atom names. For symmetry-generated atoms, choose an appropriate **Symmetry label** suffix.
4. Move overlapping labels with **Shift + left-drag**. To delete a graphical label, first press **Esc** to deselect atoms and bonds, then select the label and press **Delete**.
5. Adjust orientation and background. Press **F2** once or twice for a plain white background. The bitmap includes that background, atomic labels and the legend; console text is not included.

## Export PNG

For a typical image, enter:

```text
pict structure.png 1200
```

This writes `structure.png` in the structure's working folder with a width of **1200 pixels**. Replace the filename and width for the requested deliverable. Use values of at least 100 when specifying pixel width; values below 100 are interpreted as a percentage of the display size.

Alternatively, open **Tools > Images > Bitmap Images**, select PNG, set the size and click **Go!**. **Size (px)** controls pixel width; **Resolution** is DPI, and **Width** is the physical width in inches or centimetres. These controls are linked, so increasing DPI alone does not specify the desired pixel dimensions.

## Export PostScript instead

After preparing the same view, set the image filename to `structure.ps` under **Tools > Images** and open **Postscript Images**. Set atom/bond colouring, outline widths and label font settings as needed, then click that section's **Go!** button. It writes a `.ps` file in the working folder. Inspect it in a PostScript-capable viewer.

## Use and inspect the result

Open the working folder using the **Open folder** toolbar button or `dire` in the Olex2 console. Inspect the actual exported file for clipping, legible labels and the requested dimensions. If the file seems missing, check this structure folder rather than the shell's current directory. If the view is blank, resolve model loading before exporting.

A sphere at an isotropic site is an expected representation, not evidence that export failed; changing `telp` cannot create missing anisotropic parameters. The figure depicts the supplied refinement and does not validate its atom assignments. In the caption, state the chosen ellipsoid probability and any atoms omitted from the displayed view.

## Optional report and publication CIF

When refinement outputs and experimental metadata are available and a publication handoff is requested, read [report and CIF assembly](references/report-and-cif.md). Figure creation alone does not finalize metadata or validate a crystal model. Creating an ellipsoid picture needs no new refinement; keep any reporting/model edits in the working copy.
