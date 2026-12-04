---
name: diamond-render-crystal-structures
description: Create and inspect isolated-molecule illustrations or automatic crystal overviews from refined CIFs in licensed Diamond 5.1.1 on Windows, saving editable documents and bitmap graphics.
---

# CIF illustrations with Diamond

Use this workflow when a refined crystal structure needs an inspected illustration. Choose **automatic overview** for Diamond's proposed view of the structure, or **isolated molecules** when the supplied chemistry establishes discrete molecular units. Both modes start from crystallographic parameters and finish with an editable document and an exported image.

This workflow covers automatic construction and molecule generation. Arbitrary manual packing, extended-network construction and interpretation of disorder require additional guidance. A plausible picture does not validate the refinement or establish that inferred bonds are chemically correct.

## Prepare the session

Use **Diamond 5.1.1** with a full license and Windows GUI access. The [official download page](https://www.crystalimpact.com/diamond/download.htm) provides the installer, license information and documentation; consult its [Readme](https://www.crystalimpact.com/download/diamond5/Readme.txt) for setup. Installation and license acquisition are external preparation. The download initially runs in demo mode: it cannot save changes in native Diamond formats and adds a demonstration banner to graphics. Verify version and license under **Help > About Diamond** before promising the two deliverables. This bitmap workflow needs neither COD nor POV-Ray.

Have these inputs ready:

| Input | Requirement |
|---|---|
| Refined `.cif` | Atomic coordinates, cell parameters and symmetry; refinement and validation are supplied preparation. |
| Chemical interpretation | Expected discrete units or extended structure, relevant bonds and any resolved disorder choices. Connectivity corrections must follow this information. |
| View request | Overview or isolated molecules, intended visible components, and desired image size. |
| Output location | Writable directory for a `.diamdoc` and a bitmap. |

Example paths below are replaceable: input `D:\work\sample.cif`, outputs `D:\work\figures\sample.diamdoc` and `sample.png`. Select the intended dataset if the CIF contains several; retain its identity in the handoff.

## Import and construct the picture

1. Before opening the CIF, set **Tools > Options > Picture Start**, under the crystal-structure choices:
   - **Automatic overview:** select **Create a picture proposed from structure parameters**.
   - **Isolated molecules:** select **Create a blank picture** so molecule construction starts from an empty view.

   Check the status bar for the **Auto Picture Creator** state. Its active flag overrides Picture Start, even if its pane is hidden. If active, open **View > Auto Picture Creator** and clear **Auto Picture Creator active**. Confirm the intended start setting.

2. Use **File > Open** (Ctrl+O) and choose `D:\work\sample.cif`. If the File Import Assistant appears, confirm the detected CIF format, proceed with **Next**, and use its **Picture creation** page to select the same mode as above. Press **Finish**. If the assistant was disabled, the global Picture Start settings apply. Imported atom parameters and generated picture objects are separate: atoms listed in the legend do not guarantee a populated view.

3. For **automatic overview**, inspect the resulting proposed picture. For an already imported structure with a blank view, **Picture > Create Proposed Picture** can generate the proposal without reimporting. This is a proposed representation, not a guarantee of a particular packing range or complete network.

4. For **isolated molecules**, first check **Build > Connectivity** against the supplied chemistry. Use **Build > Molecules > Define Molecules...** to inspect the units inferred from the parameter list. Then run **Build > Molecules > Get Molecules...** (Shift+Ctrl+M) and confirm the dialog to generate them.

   Get Molecules recursively completes bonding spheres and applies symmetry as needed. Use it even when unsure whether the parameter list contains complete molecules: simply adding all listed atoms can leave molecules incomplete when they have internal symmetry. Do not assume the number of generated units equals the number per unit cell.

5. Inspect the displayed components and bonds against the chemical interpretation. In molecular mode, verify that expected units are complete and separate, including required symmetry-related atoms. In overview mode, check that the proposal represents the intended components. A blank picture, truncated unit, unexpected bridge or runaway growth must be resolved before calling the illustration complete. Read [construction problems](references/construction-problems.md) for those outcomes.

## Preserve and export the inspected view

1. Use **File > Save Document As**, choose `D:\work\figures\sample.diamdoc`, and retain **Diamond 3/4/5 document (*.diamdoc)** as the file type. This saves structural parameters and picture data; graphics alone cannot restore the editable view. Subsequent **File > Save** or Ctrl+S updates that document.

2. Display the intended picture and click its graphics pane to give it input focus. Use **File > Save As > Save Graphics As...**, choose PNG (or another requested bitmap format), and explicitly set the destination and filename.

3. In the following **Save Graphics** dialog, choose **Use the following width and height** to specify pixels directly. For example, use a width of **2400 px** with **Keep aspect ratio of layout** enabled and the corresponding height. This is an illustrative output size; replace it with the delivery requirement. Set pixel density there if a physical print size is required. Choosing dimensions from layout instead can export only the current window's pixel dimensions when using Window layout.

4. Complete the export and inspect the saved image for the intended view, legibility, framing and requested dimensions. Pixel dimensions and DPI describe the illustration, not crystallographic precision. If changing the view or picture settings afterward, save the document again and export the revised view.

Return both paths, the input dataset identity, selected mode, image dimensions and any unresolved representation limitations. Label incomplete constructions as incomplete; retain the original refined CIF separately. The `.diamdoc` is the editable illustration and the bitmap is its rendered view.

For field-level help, use F1 or **Help > Manual** in Diamond. The official [version-5 image-export manual](https://www.crystalimpact.com/download/diamond5/docs/Manual_save-picture.htm) documents size, density and export options.
