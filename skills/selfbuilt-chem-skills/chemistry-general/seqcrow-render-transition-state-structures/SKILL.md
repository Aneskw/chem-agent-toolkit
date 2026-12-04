---
name: seqcrow-render-transition-state-structures
description: Render supplied transition-state coordinates in ChimeraX with SEQCROW, adding specified forming/breaking
  bonds and persistent atom or bond highlights before image export.
---

# Annotated transition-state molecular figures

Use this workflow when coordinates and the chemical identities of the features to depict are already supplied. Choose TS-bond annotation for forming/breaking atom pairs, persistent highlighting for emphasis on atoms or ordinary covalent bonds, or both. These visual annotations do not establish a transition state, bond order, or mechanism.

## Prepare the application and inputs

Use **ChimeraX 1.12 with SEQCROW 1.10.2** in an interactive graphical session. Obtain ChimeraX from its [official download page](https://www.rbvi.ucsf.edu/chimerax/download.html). In ChimeraX, choose **Tools → More Tools…**, find [SEQCROW in the Toolshed](https://cxtoolshed.rbvi.ucsf.edu/apps/seqcrow), install release 1.10.2, and restart ChimeraX. Confirm the installed versions. The bundle declares compatibility with ChimeraX 1.6–1.14; this workflow targets 1.12.

Have these inputs ready:

- An existing coordinate file, normally XYZ, and its absolute path. SEQCROW also opens Gaussian input/output and ORCA output; for calculation output, confirm the displayed structure is the intended geometry.
- Scientifically identified atom pairs for forming/breaking bonds, plus atoms or covalent bonds to emphasize. Map those identities to the opened model; do not assume an XYZ row number equals an atom name.
- An output path, image format, dimensions in pixels, and background choice.

Keep the original coordinate file. `tsbond` replaces covalent bond representations with pseudobonds in the open model, creating a temporary covalent bond first if the pair was unbonded. Work on this display model without overwriting the source structure.

## Open, style, and identify the model

Enter commands in the **ChimeraX command line**. Paths and selections below are replaceable examples.

```text
open "D:/figures/input/ts.xyz"
```

Alternatively use **File → Open**. In the **Models** tool, note the atomic model ID and hide other structures that should not appear. Under **Presets**, choose SEQCROW's **ball-stick-endcap** for balls on nonhydrogen atoms and sticks/endcaps on hydrogens. Its **sticks** preset hides most carbon-bound hydrogens; choose it only when that omission suits the figure.

Hover over atoms to obtain names/specifiers and check them against the supplied chemical identities. For example, `select #1@C1` selects atom C1 in model 1; replace both identifiers with those actually displayed. Unqualified `@C1` can match several models.

For interactive selection, **Ctrl-click** an atom or bond to replace the selection and **Ctrl-Shift-click** to toggle additional items. Selected objects have a green outline.

## Annotate the selected features

**Forming/breaking bonds:** select exactly the two intended atoms in the same atomic model, then run:

```text
tsbond sel
select clear
```

Repeat pair-by-pair for each requested connection. The pair can be bonded or unbonded. Selecting existing covalent bonds is also supported; one pair per invocation avoids converting other inadvertently selected bonds. Inspect the **TS bonds** child group and the visible endpoints. The default is a pale cyan, partially transparent, undashed connection.

Optional `color`, `radius`, and `transparency` keywords style the TS-bond group: changing them for another pair in the same model also restyles earlier TS bonds. Start with the defaults. The transparency parameter must be strictly between 0 and 100.

**Persistent emphasis:** after TS-bond annotation, select the desired atoms or ordinary covalent bonds and run:

```text
highlight sel
select clear
```

The default green highlight, scale 1.5, remains after clearing the selection. It is a marker/link overlay attached to the original model. Highlighting handles atoms and covalent bonds, not TS pseudobonds; emphasize their endpoint atoms or style the TS group instead. For emphasis alone, skip the `tsbond` step.

To remove emphasis, reselect the original atoms/bonds and run `~highlight sel`, then clear the selection. To restart bond annotation from original connectivity, reopen the untouched coordinate file. `~tsbond sel` removes selected TS pseudobonds but only attempts to recreate a chemically reasonable covalent bond; it is not an exact restoration route.

## Compose, export, and inspect

Rotate with the left mouse button, translate with the right mouse button, and frame the requested features. Run `select clear` before saving: ordinary selection outlines appear in exported images.

Choose **File → Save…**, select **PNG**, **TIFF**, or **JPEG**, and set the destination and pixel dimensions. Set supersampling and background transparency there as needed; use a format supporting transparency, such as PNG, for transparent backgrounds. Save, then inspect the saved image at its intended display size for readable annotations and unclipped geometry.

Deliver the image path with a brief record of the source coordinates, annotated pairs/features, and export dimensions/background. The image communicates the supplied structure and annotation choices; it does not validate the stationary point.

If annotation is absent, check the selection and model visibility. The Log reports `2 atoms must be selected`, `atoms must be on the same structure`, or invalid transparency for the corresponding TS-bond errors. An empty selection has nothing to annotate. A selected TS pseudobond alone does not produce a `highlight` overlay.
