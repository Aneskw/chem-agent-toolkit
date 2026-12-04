# Input and reporting modes

Read the relevant preparation section before the shared completion workflow. Use the final section only for combined reporting.

## Bruker work-folder collection

Keep the matching records beside the refined CIF, preserving their actual names and contents:

| Record documented by FinalCif | Purpose in preparation |
| --- | --- |
| SADABS `.abs` | Absorption-correction record |
| SAINT `_0m._ls`, `_01._ls` | Integration list records |
| Bruker `_0m.p4p` | Experiment metadata |
| A frame such as `_ib_01_0001.sfrm` | Frame information |
| Embedded `.hkl` and `.res` content in the CIF | Reflection and refinement records |
| CCDC `.eml`, if available | Assigned deposition number |

The suffixes are documented examples, not instructions to rename unrelated files. Open the CIF from this folder, then reconcile collected values with the original and user-entered columns as described in SKILL.md. A missing record means its facts must come from another verified record or remain unresolved.

This package uses standalone FinalCif 181. The special FinalCif integrated into Bruker APEX reads the APEX database instead of collecting work-folder files; do not assume these two acquisition routes are interchangeable.

## Additional CIF-formatted metadata

For Rigaku, use the experiment's `.cif_od`; for STOE, its `.cfx`. A Bruker `.pcf` or another suitable CIF-formatted file can also supply metadata.

With the refined CIF already open:

1. Click **Import** at the left center and choose the matching experiment metadata file.
2. Inspect the proposed keys/values and loops. The dialog preselects everything except unit-cell and space-group information; that broad default is not a guarantee that every item belongs in the refined result.
3. Keep the appropriate items selected and click **Import Selected**.
4. Return to the shared three-column review, completion, save and validation steps. Check that imported values refer to the same sample and experiment and that user overrides do not conceal intended changes.

This imports metadata into the current structure; it does not refine the model.

## Multi-CIF completion and comparison reports

FinalCif opens multiple `data_` blocks, but **automatic filling is disabled** in multi-CIF mode, and block renaming is unavailable there. Complete and validate each individual structure first.

For example, to report completed structures A and B together:

1. Ensure their data-block names are distinct. If renaming is needed, do it while each is open individually, save, and verify its response-form association before consolidation.
2. Assemble `series.cif` by concatenating the complete saved CIF texts with a separating newline, preserving each full `data_` block, loops, semicolon-delimited text and embedded records. This is a text-assembly step, not a new refinement or a metadata merge. Do not concatenate unrelated global headers as though they were structure blocks.
3. Open `series.cif` in FinalCif. Use the block selector to check the identities and completeness of every structure. HTML checking and response forms also support multi-CIFs; retain block-specific explanations and save any edits.
4. Select the default or another **single-CIF DOCX template** in report options and click **Make Tables**. FinalCif creates the normal report plus `series-multitable.docx` beside the CIF, and opens both. The comparison document groups structures in CIF order, up to three per table, with subsequent tables on new pages.
5. Inspect all groups and headings. Completion of one selected block does not imply that the other blocks are complete.

If the selected DOCX template already references the multi-CIF context `blocklist` or `block`, FinalCif creates only that selected report and skips the additional built-in comparison report. A previously generated `*-multitable.docx` may remain on disk without being regenerated; do not hand it off as current merely because it exists.

Automatic additional comparison output is not generated for HTML/LaTeX reports or when the first block is named `global`. For the normal path, use DOCX and ordinary, distinct structure block names. Keep the completed individual CIFs alongside the assembled multi-CIF so each structure's validation and reporting history remains identifiable.

For custom templates, consult the [manual's report documentation](https://dkratzert.de/files/finalcif/docs/#report-document). In per-structure columns, use that block's values, not unqualified values from the currently selected block. The report's `completeness` alias refers to completeness at `theta_full`; it is not necessarily overall completeness at `theta_max`. The explicit `completeness_theta_full` and `completeness_theta_max` values are already converted from CIF fractions to percentages. Do not multiply them by 100 again.
