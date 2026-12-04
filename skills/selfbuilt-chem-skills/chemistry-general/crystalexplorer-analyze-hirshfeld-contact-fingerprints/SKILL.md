---
name: crystalexplorer-analyze-hirshfeld-contact-fingerprints
description: Generate Hirshfeld surfaces and all-contact or element-resolved fingerprint plots in CrystalExplorer
  from a prepared molecular-crystal CIF, including reciprocal-contact area contributions and consistent figure export.
---

# Molecular-crystal Hirshfeld contacts

Use CrystalExplorer to map `d_norm` and quantify geometric contact distributions around a selected molecule. Surface mapping, the full fingerprint and element-filtered fingerprints reuse the same surface. Choose the full plot for an overview, directed element pairs for inside/outside distinctions, or reciprocal pairs for a combined contact family.

## Setup and inputs

Use the official [CrystalExplorer v25.8 release](https://github.com/peterspackman/crystalexplorer/releases/tag/v25.8), corresponding to commit `68ffe81ba2a6383ef18c2a5402be0893a2fcb692`. Its Windows x86_64 installer and macOS arm64 disk image are named **25.09**; a Linux x86_64 AppImage is also provided. Installation is external preparation. This is a desktop GUI workflow and requires an environment able to display and operate the application.

Use the complete release distribution, including its OCC backend and data. The build specifies OCC 0.7.5. On Windows the expected backend is `occ.exe` beside the application, with data under `share/occ`. Startup discovers default paths. If surface generation fails because these are missing, open **File → Preferences → Executables**, inspect the `occ` entries, and set `executablePath` and `dataDirectory` to the bundled files. Double-click the value to choose a path. Repair an incomplete distribution before continuing.

Required inputs:

- A prepared `.cif` containing the intended crystal structure, cell, symmetry and atomic coordinates, including the hydrogen model needed for H contacts. Structure refinement, missing-hydrogen placement and disorder resolution are external preparation.
- The intended CIF structure/data block and molecule or fragment, identified by atom labels or another unambiguous selection.
- Requested contact families and an output folder. Example paths and O/H filters below are replaceable.

Use the prepared coordinates consistently. Leave **Enable X-H normalization** disabled for this path (the release default); do not rely on that checkbox to establish normalized hydrogen coordinates. If the scientific protocol requires normalized X–H distances, supply an explicitly prepared CIF and record that preparation. Changing hydrogen positions changes the geometric question.

## Generate the shared surface

Example: analyze `C:/work/sample.cif`, select its intended structure and one complete molecule, and write figures under `C:/work/contacts/`.

1. Launch CrystalExplorer and choose **File → Open** for the CIF. Opening one CIF can add several structures; choose the intended one in the structure selector at the top right.
2. Click **Complete Fragments** on the main toolbar to generate all bonded atoms of incomplete molecules, including those completed by symmetry. Clear selections by clicking the background. Double-click an atom or bond to select its whole molecule/fragment. Check the highlighted atoms and labels: selecting every displayed molecule would define a different surface. For multiple independent molecules, analyze each separately unless a combined fragment is the explicit target.
3. Click **Generate Surface**. Choose **Hirshfeld**, resolution **High**, and additional property **None**. Retain the Hirshfeld default isovalue of **0.5**. The built-in distance properties are available afterward; this route needs no molecular wavefunction.
4. After generation, select that surface in the surface list. In its controller, select the mapped property **d_norm**. Set and record the color-range endpoints and transparency. For comparisons use the same resolution, hydrogen preparation and color range across structures; do not interpret automatic rescaling as a change in contact strength.
5. With the surface visible, choose **File → Export As...**, set the output path to `C:/work/contacts/sample-dnorm.png`, inspect the preview, and export. Record the color scale separately if it is not included in the figure. Use **File → Save As...** to save a CrystalExplorer project for subsequent inspection; a project is distinct from the original CIF and exported images.

A fragment surface is valid only for the declared fragment. Do not describe a partial selection as the complete molecule.

## Full and filtered fingerprints

Select the same high-resolution Hirshfeld surface and click **Display Fingerprint Plot** in its controller.

| Requested result | Filter | Inside / Outside | Include reciprocal contacts |
|---|---|---|---|
| Full contact distribution | None | Unused | Unused |
| Directed O···H contacts | By Element | O / H | Off |
| Combined O···H and H···O | By Element | O / H | On |
| H···H contribution | By Element | H / H | Off |

Inside denotes atoms belonging to the selected surface's molecule/fragment; outside denotes surrounding atoms. Set both element fields explicitly: leaving either as **None** removes that element restriction and disables reciprocal selection.

1. Start with **Filter: None**. Inspect the full plot. If contacts extend beyond the displayed axes, select **Translated** or **Expanded** in **Range** to show them. Use comparable ranges for figures being compared.
2. Click **Save As...** in the fingerprint window to write `sample-all.eps` or `sample-all.png`. EPS is useful for publication reproduction.
3. For the combined oxygen/hydrogen family, choose **By Element**, Inside **O**, Outside **H**, and enable **Include reciprocal contacts**. Read **Surface area included** and record its displayed percentage. Save `sample-OH-reciprocal.eps` or PNG. This is one combined contribution; do not add a second swapped reciprocal result.
4. Change the element pair for other requested families, such as N/H, C/H or H/H. Preserve the surface and record reciprocal status for each export. Restore **Filter: None** when returning to the full distribution or surface view.

Nonmatching contributions appear grey in a filtered plot. Clicking a plot feature can highlight corresponding regions on the surface, helping relate a fingerprint feature to its spatial location. CSV availability depends on an application setting; EPS/PNG export is the normal path.

## Interpret and hand off

The axes are nearest internal and external atom distances, `d_i` and `d_e`, in Å. The displayed contribution is an area-weighted estimate relative to the **total selected mesh surface area**, rounded to one decimal place in the GUI. It is not the fraction of bonds, atom pairs, or interaction energy. Reciprocal filtering combines both orientations by inclusion, not by doubling a directed percentage.

A zero or tiny contribution can mean that the chosen pair has no represented surface area for this molecule. Before interpreting it, verify the selected structure, complete molecule, explicit element choices and reciprocal setting. An absent or unusable fingerprint calls for checking that a Hirshfeld surface was selected and generated at High resolution. A failed backend task or missing surface is a calculation failure, not evidence of absent contacts.

Keep the project, surface PNG, full fingerprint and requested filtered figures together with a short record of: source CIF/data block, target atom labels/fragment, hydrogen preparation, application release, surface resolution/isovalue, mapped property/color range, plot range, element pairs, reciprocal flags and displayed percentages. Report only the requested contact families; a subset need not sum to 100%, and overlapping reciprocal families must not be summed as disjoint categories.

These outputs characterize intermolecular geometry and surface participation. They do not establish interaction energies, hydrogen-bond strengths or biological affinities. Energy frameworks and wavefunction-dependent properties require a different workflow.

For GUI orientation, consult the official [Getting Started guide](https://crystalexplorer.net/docs/workshop/getting-started/); its older wavefunction/backend discussion is outside this workflow.
