# Linked 1D/2D assignments

Read this when a supplied structure and corresponding 1D/2D datasets are available. Use full Mnova NMR 17.0.1. Prepare the 1D spectra using the common workflow before linking assignments.

## Bring the objects together

1. Open the corresponding experiments in the **same Mnova document**. Drag the complete 2D experiment folder into Mnova, or use **File > Open** on its FID (SER for Bruker) while keeping the vendor metadata alongside it. Mnova selects processing functions including Fourier transformation and phase correction; inspect and adjust them as needed.
2. Import the supplied structure using **Open** or file drag-and-drop. Supported choices include `.mol`, `.sdf`, `.cdx` and `.cdxml`. A structure can occupy its own page or share a spectral page in that document. Enable atom numbers in the molecule's **Properties**. Compare them with the supplied numbering; double-click an atom to edit its **Number**, or highlight it and type the desired number. Duplicate numbers display **#**; resolve these before entering assignments by number. Do not infer a literature atom number from import order.
3. Attach corresponding 1D traces. **File > Preferences > NMR > Import > Auto Attach Traces** allows automatic attachment. Otherwise drag the open 1D page onto the 2D spectrum. For an HSQC example, use the proton spectrum as horizontal trace and carbon spectrum as vertical trace; for other experiments match the actual nuclei on the axes.
4. Reference the 2D spectrum along **f2**, then **f1**, using the Reference dialog and justified shifts for each axis. Referenced external traces can guide alignment: **R** (Graphic Reference), click the peak to move, then its new position matching the trace. Inspect both dimensions rather than copying a proton shift onto a carbon axis.
5. Apply and review **Peak Picking** in all linked datasets, distinguishing real signals/crosspeaks from noise and artifacts. Confirm the common workflow's **Multiplet Analysis** is complete in the 1H spectrum. Add acquisition parameters using **View > Tables > Parameters > Report** if useful.

## Make and review links

Open **View > Tables > Assignments** and verify that the desired spectra are linked. Before relying on propagation, check **Automatic Deductions** in the **Assignments options**: enable it if manual assignments should trigger deduction in the linked 1D/2D spectra. When it is disabled, manual assignments and assignment-label moves do not trigger those deductions. You can instead press **Deduce** in the Assignments Table to run the deduction routines explicitly, regardless of that setting.

Use **Assignments > Manual Assignments** (**A**). Click an atom, release the mouse, then move to and click the corresponding signal. Prefer a 1H multiplet box when using cross-dataset deduction; **Ctrl-click** selects multiple atoms. For a 2D signal, alternatively enter the applicable atom numbers in the Assignments Table.

Assignments on the 1H/13C spectra can be displayed on the corresponding 2D spectrum in the same document. Deduction across datasets requires applicable signal coverage: the documented automatic route starts from a manual assignment to a 1H multiplet box, with picked 2D peaks and clear, unambiguous correlations. Assignments made in 2D can transfer to applicable 1H multiplet boxes, but do not assume every signal has acquired a link. Hover over assigned atoms/signals and inspect the table, multiplet boxes and both 1D/2D positions after deduction.

If expected links are missing, check linked spectra, picked peaks and the 1H multiplet assignment, then use **Deduce**. If one physical signal has extra peak labels, resolve the redundant labels or use **Peak Picking > Merge Peaks**, then redo the assignment to its 1H multiplet box. Do not merge distinct unresolved signals to force deduction. When correlations remain ambiguous or no applicable multiplet exists, use the manual atom-to-signal route above for each justified assignment, using the Alt dialog below to control existing values. Leave unsupported correlations unresolved and review the resulting links before saving.

A new 2D assignment can replace an existing 1D assignment. Hold **Alt with the second assignment click** to open the Assign dialog and explicitly choose **Keep Original**, **Replace** or **Add**. For diastereotopic protons, use this dialog to select the appropriate individual proton/annotation; labels alone do not establish its stereochemistry.

Editing an assignment shift in the table can affect links. If the new shift is within the multiplet range, answering **Yes** to applying the change to the multiplet changes its shift and maintains the link; **No** breaks the link and removes associated correlations/constants. A shift outside that range breaks the link. Removing a multiplet deletes its linked assignment in both dimensions. Review these relationships after edits.

Save the native document and export the requested report/PDF/data through the common handoff. Include the numbered structure and assignments table with ambiguous correlations identified. A crosspeak and a software link are observations/annotations to interpret in the experiment's context; they are not an automated NOE or stereochemical conclusion.

Operational reference: [Manual Assignments](https://mestrelab.com/downloads/mnova/manuals/latest/manual-assignments.html), [2D Assignments](https://mestrelab.com/downloads/mnova/manuals/latest/assignments-2d.html), [assignment transfer and deduction](https://mestrelab.com/downloads/mnova/manuals/latest/transfering-assignments.html), and [routine 2D processing](https://mestrelab.com/downloads/mnova/manuals/latest/fast-visual-guide-to-process-routine-2.html).
