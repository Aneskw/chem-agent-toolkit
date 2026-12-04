# SEQCROW input preparation

Use this mode for interactive model choice and input preview. The required geometry and scientific settings are listed in SKILL.md.

## Setup

Obtain **ChimeraX 1.12** for your operating system from the official [download page](https://www.rbvi.ucsf.edu/chimerax/download.html). In ChimeraX choose **Tools → More Tools…**, find [SEQCROW in the Toolshed](https://cxtoolshed.rbvi.ucsf.edu/apps/seqcrow), install **1.10.2**, and restart ChimeraX. This release declares compatibility with ChimeraX >=1.6,<=1.14. Use ChimeraX's bundle installation, rather than installing the standalone CLI into ChimeraX's Python.

Input export does not require configuring a QM executable. The selected engine and any necessary license/executable are prerequisites for the later external calculation.

## Select, preview, export

1. Open the prepared XYZ file using ChimeraX **File → Open**. Choose **Tools → Quantum Chemistry → Build QM Input**.
2. Choose the intended molecule in the model selector and choose the file format/engine. Confirm the model, particularly when several structures are open; the builder operates on its selected model.
3. In job details set charge and multiplicity, resources and requested job type. For the illustrative SKILL.md example choose Gaussian, charge 0, multiplicity 1, optimization and frequencies. Set the supplied temperature and solvent choices where applicable.
4. Choose the method (example B3LYP) and basis (example def2-SVP). Select “other” for an engine-supported keyword absent from the short list. Set supplied dispersion/grid choices explicitly. Use the basis panel's per-element selections for mixed basis/ECP assignments; resolve any uncovered-element prompt. Read [basis and engine options](basis-and-engine-options.md) for the assignment rules.
5. Open **View → Preview** and **View → Warnings**. Compare the displayed input with the requested calculation. Preview updates with most settings, but user-defined keywords can require the refresh button in the preview's bottom corner. Refresh after those edits before export.
6. Use **Export → Save Input**, choose a destination such as `molecule.com` for Gaussian, and save. This writes the file (overwriting an existing destination); use a new path to preserve earlier versions. **Export → Copy input to clipboard** is an alternative when a subsequent editor needs the text; persist that text to the intended input file before handoff.
7. Reopen/read the saved file and check the ChimeraX log for writer warnings. Apply the shared inspection and handoff instructions in SKILL.md. Do not select the Run menu as part of this preparation task.

Changing presets or engine can change settings. Recheck the active method, job, basis coverage and solvent after such changes. Saved presets may intentionally omit job type or basis-element selections; a preset name alone does not establish the active calculation.

## Conditional engine settings

| Engine | Restrictions and input controls |
|---|---|
| Gaussian | Supports requested optimization/frequency options in the builder; Raman and high-precision normal modes are available. Additional Options accepts Link 0 commands without the leading `%`, route keywords, comments and trailing lines. Checkpoint requests require preserving the resulting checkpoint path and any existing restart file. |
| ORCA | Raman is available. Additional Options accepts simple keywords and block options; omit `%` from block names. Requests to read a Hessian or wavefunction need those external files at the referenced paths. |
| Psi4 | Additional Options accepts global settings and lines around molecule/job definitions. Separate ECP entry is not the supported route: include the ECP in the basis definition. |
| SQM | Semiempirical methods only; no orbital basis selection, frequency calculation, TS optimization or constrained optimization. CPU/memory controls are disabled. |
| Q-Chem | Additional Options accepts REM settings and extra sections; export the input for external execution. |

For constrained optimization select atoms/bonds on the chosen molecule and add them to the constraints list: two atoms or a bond define a distance; three atoms or two connected bonds define an angle; four atoms or three connected bonds define a torsion. Inspect the constraint list and generated atom indices, not just the visible selection. SQM cannot use this route.

Available controls can be disabled because either the engine or the builder cannot express that setting. Do not force the Gaussian example onto another engine. Use the selected engine's manual to check user-defined keywords and their applicability to the installed engine version.
