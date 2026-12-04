---
name: spartan-sample-conformer-ensembles
description: Use Spartan to search flexible organic molecules, refine and filter conformers in stages, and retrieve
  individual geometries and energies for downstream calculations. Covers systematic and Monte Carlo search selection
  and ensemble export.
---

# Prepare low-energy conformer ensembles in Spartan

Use **Spartan’26 for Linux 26.1.0**, with a valid Wavefunction license and a graphical session on 64-bit Intel EM64T/AMD64 Linux. Obtain the software and follow the vendor’s [Linux setup instructions](https://downloads-s3.wavefun.com/linux/InstallSpartan26Linux.html); Ubuntu 24.04 LTS is among the tested distributions. Installation and licensing must be complete before this workflow. The [Spartan documentation page](https://www.wavefun.com/spartan-documentation) provides the [Spartan’26 manual](https://downloads-s3.wavefun.com/support/Spartan26Manual.pdf).

Work from a supplied molecular structure. Choose the intended stereoisomer, protonation state, total charge and spin before searching; a conformational search does not choose these chemical identities. This workflow prepares candidate geometries, not transition states or reaction barriers.

## Load and configure

1. Use **File > Open** for a native `.spartan` document or a supported molecular format such as `.mol2`, `.mol` or `.sdf`. If necessary, select **All Files** in the file-type selector. Confirm connectivity, stereochemistry and hydrogens. For missing hydrogens, open molecular Properties from **Display > Properties** and use **Add Hydrogens** on the Utilities tab. **Replace Coords.** in Molecule Utilities generates coordinates from connectivity when needed.
2. Save a working copy with **File > Save As** in a dedicated output directory. Keep the original input separately. The native document retains calculation information that a geometry-only export does not.
3. Open **Setup > Calculations**. Select **Conformer Distribution**, rather than Equilibrium Conformer, to retain the ensemble. For quantum stages set **Total Charge** and **Unpaired Electrons** explicitly: a singlet has 0 unpaired electrons, a doublet 1. Do not enter spin multiplicity into that field. Molecular-mechanics calculations ignore these two fields.
4. Use **Geometry > Set Torsions** to inspect the degrees of freedom. **Options > Preferences > Settings > Conformer Rules** controls the rule set: Normal is the default and is appropriate for Monte Carlo distribution searches; Thorough additionally considers twist-boat forms of six-membered rings. Skeletal removes degrees of freedom and should not be selected merely because a systematic search is desired.

### Select the search mode

Spartan normally chooses between systematic and Monte Carlo searching from molecular flexibility. To select a mode explicitly, enter one of these in the Calculations dialog’s **Options** field:

| Options text | Select when |
|---|---|
| `SEARCHMETHOD=SYSTEMATIC` | The defined torsion/ring search space is tractable and systematic sampling is required. |
| `SEARCHMETHOD=MONTECARLO` | The molecule is too flexible for the systematic search budget. |

**Maximum Conformers Examined** limits search attempts; it is not the number of structures retained. Without an explicit override, a limit below the estimated conformer count forces Monte Carlo searching. Do not combine a claimed complete systematic search with a conflicting small examination cap. Both modes remain limited by the defined torsions, ring rules and subsequent filtering.
## Refine and filter in stages

For an MMFF-only screening ensemble choose **Molecular Mechanics > MMFF**. For a progressively refined ensemble, select the required **Density Functional** protocol and check **Details**. Configure the stage models, energy windows and count thresholds there, rather than repeatedly rebuilding the list by hand.

Keep these choices separate:

| Setting | Meaning |
|---|---|
| Search model/rules | Which trial conformations are generated and initially assessed. |
| Geometry model | Which method optimizes each retained geometry. |
| Final energy model | Which method ranks the final geometries and supplies ensemble weights. It can differ from the geometry model. |
| Energy threshold | Window above the lowest energy at that filtering stage; preserve the displayed unit. |
| Number threshold | Maximum conformers passed to the next stage or retained in the result. It is separate from attempts examined. |

Apply a supplied scientific protocol’s stage models and thresholds instead of silently replacing them with a preset. The Details controls allow steps to be changed or eliminated. A narrow early window can discard structures before the later model evaluates them. Preserve the actual stage settings with the saved calculation.

Do not confuse GUI window units with keyword units: the official keyword reference defines `WINDOW=` in **kcal/mol**. A value specified in kJ/mol must be converted before using that keyword. Prefer the visible stage controls when configuring multistep thresholds.

### Representative complete run

For a supplied neutral, closed-shell ethinamate structure, use the documented Spartan multistep example below. The molecule and job name are replaceable; this is one explicit current protocol, not a universal choice of quantum model.

1. Load `ethinamate.mol2`, save the working document as `ethinamate`, and confirm Total Charge **0** and Unpaired Electrons **0**.
2. In **Setup > Calculations**, select **Conformer Distribution**, **Density Functional**, **ωB97X-V**, **6-311+G(2df,2p)[6-311G*]**, **using ωB97X-D/6-31G*** geometry. Enter `SEARCHMETHOD=SYSTEMATIC` for this tractable example; select the Monte Carlo option above for a larger search.
3. Open **Details** and inspect the MMFF search and intermediate refinement/filtering steps. Keep the displayed protocol settings for this example, or replace them with the supplied protocol’s settings. Record the energy units and retention limits. Selecting **MMFF** instead of ωB97X-D/6-31G* as the geometry choice removes the intermediate refinement stages and changes the workflow.
4. Click **Submit** and save into the chosen output directory. For one molecule leave **Global Calculations** off; for a document containing several starting molecules, enable it only when the same settings should apply to all. Use the configured local execution destination. **Options > Monitor** shows queued/executing jobs; submission is not completion.
5. After completion, accept the prompt to open the auxiliary conformer document, called `ethinamate_Conf` in the manual’s example. For multiple starting molecules, open each generated auxiliary document explicitly through **File > Open**. The general naming description is `document.Conf.identifier`; inspect the returned files rather than constructing names blindly.

## Retrieve individual structures and energies

In the **auxiliary conformer document**, open **Display > Spreadsheet**. Each row represents a conformer. Select an empty column header, click **Add...**, choose **Molecule > E**, and select an explicit energy unit such as au. To compare conformers, use **Add... > Molecule List > rel. E** with relative units set to kJ/mol; the reference is the selected molecule. Select the lowest-energy row when a lowest-energy reference is wanted. Keep labels alongside the energy values.

Save this auxiliary document in native format. For downstream molecular files, use **File > Save As > Save as type** and a supported structure format such as MOL2. To hand off individual structures unambiguously, select a conformer’s row header, **Edit > Copy**, paste it into a new document through its open spreadsheet, and save that one-conformer document with a distinct label-based filename. Repeat for the retained rows needed downstream. This uses the documented document/spreadsheet copy mechanism and avoids assuming a multi-structure export layout. Copy selected spreadsheet cells through **Edit > Copy** to preserve a corresponding labeled energy table in the downstream tabular record.

Return the native ensemble, requested molecular exports and the table with units, model/stage settings, search mode and conformer labels. Keep exported filenames associated with the same labels; geometry formats do not replace the native calculation record.

## Interpret completion and coverage

The parent document displays the lowest-energy geometry but substitutes Boltzmann-averaged energy, dipole moment and charges. Retrieve individual energies from the auxiliary document; the parent’s displayed energy is not the energy of its displayed geometry.

An ensemble containing one structure can reflect a rigid molecule or the retention settings. It does not prove uniqueness. Monte Carlo searching does not guarantee the global minimum, and even systematic sampling covers only its defined degrees of freedom. Report the search and filtering limits with the result.

For incomplete jobs or absent expected results, inspect **Display > Output**, its **Output** and **Job Log** tabs, and **Options > Monitor** before treating available rows as a completed ensemble. A loaded input or partial calculation is not a successful conformer search. For thermodynamic use, distinguish calculated electronic energies and their weights from Gibbs free energies: the spreadsheet’s thermodynamic quantities require vibrational frequencies, which this ensemble-preparation workflow does not request.
## Conditional refinement and restraints

For a prepared reaction complex needing selected distance restraints during MMFF sampling, read [constrained search](references/constrained-search.md). A restrained geometry is not a validated transition state.

For a declared MMFF/B3LYP gas-phase comparison of supplied diastereomers, read [relative-energy comparison](references/relative-energies.md). Preserve that recipe's model and distinguish lowest tested electronic energy from a conformational Gibbs ensemble. The general multistep example above is a different scientific protocol.
