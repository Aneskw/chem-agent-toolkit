---
name: olex2-analyze-crystal-geometry
description: Use Olex2 to measure crystal-model geometry, fit planes or lines, search geometric contacts, or overlay
  corresponding fragments within or between prepared structures.
---

# Crystal-model geometry with Olex2

Use measurement mode for distances, angles, torsions and fitted objects; contact mode for hydrogen-bond or aromatic-ring contact searches; overlay mode for fragment comparison. These routes share a loaded, interpreted crystallographic model. Structure solution and model repair are external preparation.

## Prepare and load

Use **Olex2 1.5, Release channel**, from the [official installation page](https://www.olexsys.org/olex2/docs/getting-started/installing-olex2/). Windows needs the Visual Studio Redistributable offered by the installer; macOS has a DMG; Linux uses the supplied archive and `start` launcher. Release installations update within the 1.5 series; record the installed build when reporting results.

Required input is a prepared `.cif` or `.res` model (or another Olex2-supported model format), with atom identities, coordinates, cell and symmetry. A second model is needed only for comparisons between structures. Refinement-derived uncertainties additionally need the matching reflection data and refinable instructions/model described below. A coordinate-only CIF is sufficient for coordinate geometry, not that uncertainty branch.

Work on a copy in an analysis directory, especially for refinement or hydrogen-bond searches. Open the primary model using **File > Open**, or type `reap` in the Olex2 command line and choose the file. For example, `reap model.res` opens that replaceable filename. Dragging a model into Olex2 explicitly sets the current directory to its parent folder; use this route when relative-path context matters. Keep the primary file path and analysis directory with the results. All commands below are **Olex2 console commands**, not shell commands.

Confirm atom labels and the intended fragment before selecting atoms. Clear the previous selection with `sel -u`; click individual atoms or Shift-drag a box for a ring. Identify the actual symmetry copy when measuring across symmetry-related fragments. Choose one of the modes below; for overlays read [fragment comparison](references/overlay.md).

## Measure geometry

Open **View > Geometry**. Clear selection between unrelated measurements.

| Question | Selection and action | Result access |
| --- | --- | --- |
| Distance | Two atoms; **Distances and Angles** | Numerical output window |
| Angle | Three atoms in the intended sequence, central atom second; **Distances and Angles** | Numerical output window |
| Torsion | Four atoms in the intended sequence; **Distances and Angles** | Torsion and tetrahedron-volume output |
| Mean plane | At least three non-collinear atoms; `mpln sel` | Displayed plane and centroid; output equation, normal direction and atomic RMS deviation in angstroms |
| Best line | At least two distinct atoms; **Best Line** | Fitted line displayed like a bond |

For a representative ring analysis, load your model, clear the selection and select **all atoms of the ring of interest**. Type `mpln sel`, then read the plane output. Report the ring atom labels and RMS deviation in angstroms. Clear the selection, select the two atoms defining a distance and click **Distances and Angles**. Repeat with three or four atoms for an angle or torsion. The ring and labels are replaceable inputs; selection completeness and ordering determine what is measured. Do not run `mpln` with an empty selection: its default can fit all visible atoms.

A three-atom plane defines an orientation but cannot assess ring planarity; use the full ring for that question. Delete a displayed plane or line by selecting that object and pressing Delete. For a plane-plane angle, create both planes, select the two plane objects and use **Distances and Angles**.

### When uncertainties are required

Use a refinement-ready copy with its matching `.hkl` and `.ins`/`.res` instructions, including the correct cell, symmetry and composition. In **Work > Refine**, select the matching reflection file. This branch performs a refinement and can change the model; measure the resulting model, not stale pre-refinement coordinates.

The documented SHELXL route uses **SHELXL 2018/3**, obtained through the [official registration/download page](https://shelx.uni-goettingen.de/download.php). Registration credentials are required; make the `shelxl` executable available on PATH and select it under **Work > Refine > Refinement Program**. Use full-matrix LS for this small-molecule uncertainty route. Olex2 also has a built-in refinement engine, but the covariance-file explanation here concerns SHELXL.

In **View > Geometry**, click **Refine and Save e.s.d. Info** and wait for successful refinement. This saves the information needed for accurate geometry e.s.d.s. The tutorial's SHELXL mechanism is `MORE -3`; negative MORE writes parameters and the full covariance matrix to `.mat`. Prefer the button over reconstructing this operation manually. Select the required two, three or four atoms and type `esd` to print geometry with its e.s.d.s. Repeat the save/refine operation if the model changes.

If matching reflections are missing, refinement fails, or saved uncertainty information is absent, report coordinate geometry without claiming accurate refinement-derived e.s.d.s. A fitted-plane RMS deviation is a geometric residual, not an uncertainty estimate.

## Search contacts

Clear selection and run the relevant command:

| Command | Supported result |
| --- | --- |
| `pipi -g` | Searches aromatic-ring interactions associated with the asymmetric unit, prints geometric data including ring-centroid distances, and generates neighboring fragments for display |
| `htab -g` | Calculates a hydrogen-bond table and generates the hydrogen-bonded structure |

Inspect the printed table together with the generated symmetry-related fragments. For hydrogen bonds, inspect the model's atom types and hydrogen positions: Olex2 can display HTABs regardless of their validity. The hydrogen-bond operation also enters bonds into the refinement-program list for later CIF inclusion. Keep that mutation in the analysis copy.

Use `fuse` to return the contact display to the asymmetric unit. An empty search means no contacts were returned under that command's criteria and model; it does not establish that no intermolecular interaction exists. These commands provide geometry, not interaction energies, and supply no universal chemical-significance threshold.

## Capture and interpret results

Type `text` (or click the notepad icon) to open the full console transcript in the configured text editor. Save the relevant output to the requested results directory. For overlay numbers printed on the graphics screen, also transcribe the displayed RMS results as described in the overlay reference.

Deliver a concise result table plus the retained transcript: source model path/build, operation, atom labels or fragment correspondence, symmetry-copy identity when relevant, value and displayed unit, and e.s.d. only when the uncertainty branch succeeded. For contacts include the returned table and for fitted objects include their selected atoms. Geometry describes the supplied model; overlay similarity does not establish absolute configuration. Use task-specific scientific criteria supplied by the user to interpret differences rather than inventing RMS or contact cutoffs.
