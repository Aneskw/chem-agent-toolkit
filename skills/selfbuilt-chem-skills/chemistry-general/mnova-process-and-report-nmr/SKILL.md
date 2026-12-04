---
name: mnova-process-and-report-nmr
description: Process or review 1D NMR spectra in Mnova, export peak/integral/multiplet data, and optionally link
  1D/2D assignments or reapply reviewed processing templates.
---

# NMR characterization with Mnova

Use Mnova 17.0.1 with a licensed NMR module or applicable trial. Obtain the platform installer and license/trial through the [official download page](https://mestrelab.com/download) (Windows 10 or later for Windows). The [Mnova 17 manual](https://mestrelab.com/downloads/mnova/manuals/latest/) documents these interfaces. Linked 2D work requires full Mnova NMR; it is unavailable in Mnova Lite.

## Inputs and mode selection

Acquisition is external: obtain complete vendor experiment directories with FID/SER and acquisition metadata, or an existing editable Mnova document. Preserve the vendor directory structure rather than passing an isolated FID without metadata.

| Input | Needed for |
| --- | --- |
| Nucleus, solvent, identified reference signal and justified shift in ppm | Each spectrum's chemical shift calibration |
| Suitable normalization signal and its known nucleus count | Relative integration; avoid unresolved or contaminated reference signals |
| Supplied structure, atom numbering and corresponding 1D/2D experiments | Linked assignment mode |
| Separately prepared, appropriate processing template (`.mnp`) | Reprocessing existing 1D proton spectra |

Use the routine path for referenced spectra, integral regions and relative values, multiplet reports and an editable characterization document. For linked assignments, also read [linked 1D/2D assignments](references/linked-assignments.md). For repeated template processing, read [embedded Python templates](references/python-templates.md), apply processing before analysis, then return here for review and saving.

Relative integrals are not validated concentration measurements. Assignment links do not automatically determine an unknown structure or establish stereochemistry.

## Routine 1D path

Example inputs: a complete proton experiment folder, CDCl3 solvent with an identified residual signal to set to 7.26 ppm, and an isolated methyl signal known to represent three protons. Replace these with the experiment's justified choices; the largest peak need not be a suitable normalization reference.

1. **Open and inspect.** Use **File > Open** or drag the experiment folder into Mnova. Mnova processes the imported FID automatically. Alternatively open an existing Mnova document and select its spectrum. Inspect phase, peak shape and baseline; adjust processing if required before accepting the analysis. A folder containing a `.mol` file also displays its structure.
2. **Reference each spectrum.** Zoom to the identified signal. Choose **Analysis > Reference > References** (shortcut **L**), click the reference peak and enter its justified ppm value, or consult the dialog's solvent list. Selection snaps to a local maximum; **Shift** permits an arbitrary position when justified. Confirm nucleus and signal identity for every dataset. In this example set the proton solvent signal to **7.26 ppm**. Carbon spectra require their own nucleus-specific value. This solvent-reference route is distinct from **Absolute Reference**.
3. **Correct the baseline before integration.** Use **Baseline Correction** and inspect the result across measured regions. A sloping baseline changes areas; display-height adjustment does not correct it.
4. **Integrate and review.** Under **Analysis > Integration**, use Manual Integration (**i**, click-drag each range) or Autodetect. Include complete signals and review solvent, impurity and artifact exclusions. For peak-based detection, review peak picking first. Inspect the calculation method in the Integral Manager:

   | Method | Contribution |
   | --- | --- |
   | Sum | Classical sum of spectral intensity in the region |
   | Peaks | Deconvoluted GSD peak integrals, restricted to selected peak classes |
   | Edited Sum | Sum corrected by the ratio of selected-peak to all-peak contributions |

   Select a method appropriate to the analysis and record it. Peak-derived methods depend on the peak model and classification.
5. **Normalize deliberately.** The first manual integral defaults to **1.0**; subsequent integrals are relative to it. Double-click the justified reference integral, set its **Reference** value to the known nucleus count in the Integral Manager and confirm. For the example methyl use **3**; all integrals rescale. Review **View > Tables > Integrals** for ranges in ppm and normalized/absolute values. Retain measured relative values; normalization does not justify forcing every value to an integer.
6. **Analyze multiplets.** Run **Multiplet Analysis**, then review detected peaks, solvent/impurity recognition, group boundaries, multiplicities and coupling constants. Double-click a multiplet box to normalize its multiplet integral to the appropriate count; check reported multiplet values as well as standalone integrals. Right-click a multiplet box and choose **Report Multiplets** to place a report on the page. Use **Copy Multiplets**, or **Copy Text** in the Multiplet Table, to obtain external characterization text. Report shifts in ppm and coupling constants in Hz; retain unresolved overlap as ambiguity.

## Save and hand off

Optionally use **View > Tables > Parameters**, then **Report**, to add acquisition parameters to the page. Keep the reference signal/value, nucleus, solvent, normalization signal/count and integration method with the characterization record.

Save an editable native Mnova document using **File > Save As**, choosing a new result name when preserving an input document. Export a PDF through the File ribbon or available PDF choice. For numerical handoffs, **File > Save As** offers CSV, JCAMP, JSON, NMReData and text; choose a format supported for the selected object and downstream use. Export integrals using the integrals text choice (documented labels include **MestReNova Integrals (*.txt)** and **Script: Integrals 1D (*.txt)**). Retain the native document for editable regions and assignment links.

Deliver the native document, requested PDF/data export and copied or on-page multiplet report, identifying unresolved signals or assignments. Compare exports with the selected spectrum and reviewed tables. An empty integral/multiplet report may mean missing analysis or missed detection; inspect the spectrum before interpreting it as absence of signals. Relative areas and correlations support characterization but supply neither an uncertainty estimate nor an automatic structural conclusion.

## Carbon spectra and precise numeric exports

For routine broadband-decoupled 13C spectra, process and reference the carbon experiment independently. A justified CDCl3 solvent-reference convention may use the middle triplet line at 77.0 ppm; do not substitute that value for an absolute-reference protocol. DEPT/APT and mixed-sign experiments need experiment-specific treatment.

Use **Analysis > Peak Picking** with Standard when a straightforward list suffices, or GSD when fitted/deconvoluted peaks are wanted. Auto Classify is part of the GSD path. Inspect solvent, impurity and artifact classifications; carbon peak heights do not represent carbon counts. For proton GSD-derived multiplets, review peak membership and the multiplet integral method; normalizing a standalone integral does not normalize the independent multiplet list.

For existing documents and exact peak-table/spectral-trace export choices, read [review and export](references/review-export.md). Review selections before issuing operations: the active spectrum has green handles, and other selected spectra may also be affected. Full multiplet analysis requires Mnova NMR rather than Lite.

Apply a processing template only to compatible acquisition conditions, including quadrature detection. A 1D/1H filter alone does not establish compatibility. For interactive reuse, save reviewed operations in **Processing > Processing Template** as `.mnp`, select the intended compatible spectra, and apply it before referencing/analysis review. The embedded Python route in the linked reference processes only the active spectrum of each matching item, not every spectrum in a stack.
