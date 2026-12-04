---
name: finalcif-finalize-crystal-structures
description: Complete an already refined crystallographic CIF with FinalCif, review checkCIF alerts and response forms, and export a completed CIF and Word publication tables, including multi-structure reporting.
---

# Complete and report crystallographic CIFs

Use FinalCif to reconcile refined CIF values with experimental records, complete publication metadata, validate the result, and generate tables. Start after structure refinement. Alerts requiring a changed structural model or new experimental facts must return to the crystallographer; exporting a file does not establish structural correctness.

## Environment and inputs

Use **FinalCif 181 on Windows 10 or later**, with a graphical desktop. Obtain `FinalCif-setup-x64-v181.exe` from the [official downloads page](https://dkratzert.de/finalcif.html); run the installer and complete its prompts. The [181 manual](https://dkratzert.de/files/finalcif/docs/) documents the controls below. A DOCX-capable application such as Word or LibreOffice is useful for inspecting the report.

Prepare:

| Input | Role |
| --- | --- |
| Already refined `.cif` | Structural model and refinement results; use its original work folder when available. |
| Experimental and author records | Supply actual missing instrument, collection, crystal, treatment and publication information. |
| Reflection/refinement records | For the documented work-folder route, retain the embedded `.hkl` and `.res` content of the CIF. Full validation needs structure factors; retain a matching `.fcf` if supplied by the refinement workflow. |
| Internet access | Online HTML and PDF checkCIF submit the structure data to the IUCr service. |

Use a compatible CIF 1.1 input. A CIF from any compatible upstream workflow can enter this completion core; Bruker acquisition is not required. For Bruker work-folder records, Rigaku/STOE/additional CIF metadata, or multiple structures, read the applicable section of [input and reporting modes](references/input-and-reporting-modes.md).

Refinement, reflection preparation and recovery of missing experimental facts are external preparation. If the supplied records cannot support a requested field or full structure-factor validation, report that specific gap rather than inventing a value or describing a CIF-only check as full validation.

## Complete one structure

The following example uses `D:\\crystals\\sample01\\sample01.cif`; replace the path and sample name with the supplied structure.

1. Launch FinalCif. Click **Open**, drag the CIF into the window, or paste its full path into the selection field. Open it in its work folder so automatic collection can find the associated records.
2. Reconcile the three main-table columns: original CIF values on the left, collected values in the middle, and user entries on the right. **User entries override all other values.** Remove or correct stale overrides before accepting a newly collected value.
3. Review question-mark fields at the top and red invalid inputs. Click a CIF keyword in the vertical header for its definition. Fill missing information from the actual records. FinalCif supplies a missing moiety formula and suggests Z; inspect both against the refined model, disorder, solvent and chemical composition rather than treating suggestions as measurements.
4. Use **Edit Loops** when necessary for loop metadata. Loop edits are saved on the next CIF save; pale blue indicates changes and red indicates invalid values. For publication authors, use the **Author Editor** and **Add Author to CIF Loop**, selecting the appropriate publication/audit author tab. The single crystallographer details template does not replace the author loop.
5. Click **save cif file** (Ctrl+S). For the example input, FinalCif writes `sample01-finalcif.cif` while preserving `sample01.cif`. Continue with the current completed data in FinalCif.

## Validate and respond

1. Run **CheckCIF Online HTML** (Ctrl+H), with structure factors enabled. Inspect the returned report, including the validation coverage, before interpreting alerts. CIF-only checks are less thorough. FinalCif can retry a failed online check by sending an FCF with the CIF; inspect the reported outcome rather than assuming a retry succeeded.
2. Correct metadata errors using supported records. Refer structural or scientific problems for appropriate model/experimental work. Reopen the updated refined CIF and repeat completion if the model changes.
3. After the HTML run with structure factors, validation response forms appear in the main table. Enter factual explanations for applicable A/B/C alerts. A response documents an unresolved alert; it does not remove the underlying defect. Review every returned alert, including those without a response form.
4. Keep replies to repeated instances of one alert code together in its response form. Preserve the essential `RESPONSE:` line. If editing the CIF text directly, the key is `_vrf_<alert-code>_<data-block-name>`, for example using `PLAT911` rather than the full `PLAT911_ALERT_3_C`. Prefer the GUI editor so block association is preserved.
5. Save the CIF after corrections/responses. Repeat the HTML check when data change, then run **CheckCIF Online PDF** (Ctrl+P) for the final state. Retain the returned HTML/PDF artifacts with the completed CIF and record which validation coverage was used.

No response forms can be a legitimate result when the completed check returned no alerts needing them. A server rejection or failed request is a failed validation, not a clean result. Windows FinalCif includes PLATON for local checks when offline; local checking does not supply the online HTML response-form workflow or the requested online PDF artifact. Finish those steps when connectivity is available.

## Export and hand off

Finish the CIF before clicking **Make Tables**. Select the intended DOCX report template in the report options. Review options such as omission of hydrogen atoms from geometry tables, inclusion of ADPs, and report text. **Use picometers** changes report distances to pm and cell volume to nm³; otherwise the documented report units are Å and Å³. Check unit headings in the generated document.

If an assigned CCDC number must appear in the report, enter it in **CCDC Number**, or place the authentic CCDC response email as `.eml` in the work folder and reload the CIF. Save before generating tables. Obtaining the deposition number is a separate database action; it is not required merely to export a CIF or tables.

Click **Make Tables** and inspect the generated Word document that FinalCif opens; retain it at its generated path or save a delivery copy in the intended output folder. Check formulas, structure identity, reported refinement treatment, table coverage and units against the completed CIF. Default geometry tables include bonds, angles, torsions and hydrogen bonds; use the loop editor's corresponding `_geom_*_publ_flag` values (`y/yes` or `n/no`) when selecting reported rows. An absent table entry is not proof that no corresponding interaction exists.

Deliver the completed `*-finalcif.cif`, the Word report, available HTML/PDF validation reports, and a brief list of remaining alerts or missing facts. State whether structure factors were checked. Keep each report associated with the CIF state that produced it.
