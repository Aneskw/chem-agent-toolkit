# Report and CIF assembly

Read this when an HTML structure report and merged CIF are requested. Use the completed model and figure prepared in SKILL.md, the **CIF from the last refinement**, and accurate experimental metadata. A model or picture alone cannot supply the missing experimental record. Work on a copy of the complete structure directory if the original refinement CIF must be preserved: merging updates the structure's publication CIF.

## Load the metadata and resolve conflicts

Keep the model, refinement CIF, metadata sources and `molecule.png` in the same working folder, preserving supplied filenames. With the model open in Olex2, expand **Work > Report**. Olex2 searches this folder for metadata, commonly in `.CIF_OD` files. A message that no metadata sources were found means those details must be supplied through the report fields or a supplied local CIF; it is not evidence that the details are unnecessary.

Review the report panels against the experimental record:

| Panel | Material information |
|---|---|
| Collection | Sample ID, submitter/operator and collection dates. |
| Crystal | Compound name, colour, shape, crystal dimensions in **mm**, preparation, crystallisation and mounting details. The systematic name can be `?` when unknown. |
| Diffraction | Diffractometer/definition file, diffraction and cell-measurement temperatures, supplied experimental and refinement details. |
| Absorption Correction | Correction type/details and supplied transmission limits, Tmax/Tmin. |
| Publication / Reference | Supplied authorship and publication information; CCDC number or CSD refcode only when known. |

Enter supported corrections in these panels. Their values override metadata source files. **Edit CIF Info** opens the information Olex2 will add; edits saved there take precedence over the panels and other sources, and reappear in the panels. Check existing edits before assuming that a changed source file will win. Leave unavailable values unknown rather than estimating experimental details from the model.

Open **Source Files** to inspect the files used and any conflicts. For **There are unresolved conflicts**, collapse and re-expand **Report**, choose the correct source in the conflict window using the experimental record, then close and reopen **Source Files**. Olex2 should confirm that the conflicts have been resolved. **Show ALL** lists the sources. **Reset Previously Resolved Conflicts** removes manual conflict resolutions; use it only when those choices need to be revisited. Do not choose a source merely to suppress the error.

If required metadata is supplied in a separate CIF, **Add local/default CIF > local** adds an external CIF from the working folder. Recheck conflicts after adding it.

## Merge the CIF

In **CIF Part 1**, choose how to handle the reflection and model information:

- **Leave as is** preserves HKL/RES as returned by the refinement program. SHELXL normally embeds them as plain text.
- **Include** incorporates available HKL/RES in a CIF loop using the IUCr format.
- **Exclude** removes both; avoid it when preparing an archival publication CIF.

Use **Leave as is** to preserve an already embedded record. Choosing **Include** is a format choice for available data; it cannot reconstruct missing reflection measurements.

Click **Merge CIF** to combine source metadata, panel values and **Edit CIF Info** edits with the last refinement's CIF. The resulting CIF opens in the default text editor. Inspect its path and contents, including compound identity, experimental values, refinement details and retained HKL/RES. Save any intentional edits and keep this merged CIF as the deliverable. The normal merge uses refinement details from the refinement program; leave the advanced option that forces `metacif` values over refinement-derived items unticked unless a specific supported correction requires it.

## Generate the HTML report

For a representative continuation of the figure example:

1. Set the report name to `model-publication` and select `molecule.png` from the image dropdown. The dropdown lists image files in the structure's working folder. If the figure is absent, locate it with **Open folder**, correct its folder/name and select it again.
2. Select the desired report style and atom-label number/suffix style.
3. Click **HTML Report**. Open `model-publication.HTML` in the working folder and check that its image and crystallographic tables correspond to the loaded structure and merged metadata. The report name is replaceable; the default uses the currently open file's name.

Deliver the HTML report, selected figure and merged CIF, retaining any companion files needed by the generated report. A report/CIF created with unknown required experimental values remains incomplete; identify those fields in the handoff. Successful generation and resolved metadata conflicts establish assembly success, not scientific validation of the underlying structure. External validation and deposition are separate tasks.