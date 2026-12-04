---
name: olex2-solve-and-refine-crystal-structures
description: Solve or resume ordered small-molecule crystal structures in Olex2 from prepared reflections/models;
  refine with SHELXL or the explicit bundled-engine route and assemble reviewed CIF artifacts.
---

# Small-molecule crystal structure determination

Use Olex2 to manage structure solution, iterative model refinement, and experimental metadata together. Choose **new structure** when the prepared instructions have no solved model; choose **continue refinement** when atomic coordinates and refinement instructions already exist. Both routes join at model review and produce the same model, diagnostics, and reporting artifacts.

This workflow covers ordered molecular structures. Raw-image collection, indexing, integration, and absorption correction must already have been performed. Twinning, substantial disorder, and solvent masking require additional modelling beyond this workflow.

## Environment and prepared files

Use **Olex2 1.5 RELEASE**, **SHELXT 2018/2**, and **SHELXL 2018/3**.

- Obtain Olex2 from the [official installation page](https://www.olexsys.org/olex2/docs/getting-started/installing-olex2/). Choose the RELEASE series. Windows needs the Visual Studio Redistributable offered by the installer; Linux distributions use the supplied `start` script. Record the installed build because Olex2 updates within its major series.
- Obtain SHELXT and SHELXL from the [official SHELX download page](https://shelx.uni-goettingen.de/download.php). Registration supplies download credentials; academic and commercial licensing differ. Put the appropriate platform executables on PATH, or add their folder under **Home > Settings > Path** in Olex2. On Windows, ensure `shelxt.exe` and the intended `shelxl.exe` are discoverable; Olex2 uses the first executable named `shelxl.exe` it finds. Confirm the selected engines in the Work panels.

Work on copies in one structure folder; preserve the supplied files. Throughout this example, `sample` is a replaceable basename, not a required filename.

| File or information | Role |
|---|---|
| `sample.ins` | Prepared SHELX instructions: measured cell, wavelength, symmetry, element/scattering-factor list and cell contents; also atomic parameters when continuing a model. Cell lengths and wavelength are in angstroms, angles in degrees. |
| `sample.hkl` | Integrated, corrected reflection intensities and uncertainties. For ordinary `HKLF 4`, records contain h, k, l, Fo², sigma(Fo²), optionally a batch number, in SHELX fixed-width format `(3I4,2F8.2,I4)`. |
| Expected composition and Z | Chemical composition and formula units per unit cell, from the supplied experiment and chemical information. Z is distinct from Z-prime, the formula units per asymmetric unit. |
| Experimental metadata | Instrument, radiation, temperatures, crystal description and absorption-correction details; keep accompanying metadata files such as `.CIF_OD` in the folder. |
| Existing `sample.res` | Updated model and instructions from a previous refinement. Copy this to `sample.ins` for continuation, retaining the matching reflection data. |

For new work, keep the `.ins` and `.hkl` basenames identical. Reflection data should retain measured equivalents and systematic absences rather than being premerged or filtered; corrections for Lorentz, polarization and absorption are external preparation. Keep negative measured intensities: SHELXL refines against intensities. A display CIF or calculated structure-factor table alone does not establish these prepared inputs.

## Open and select the entry mode

Open `sample.ins` with **Home > Start > Open**, or enter the following in the **Olex2 command prompt**, not the operating-system shell:

```text
reap sample.ins
```

Use File > Open with the full path when the structure folder is not current. Confirm the reflection file in **Work > Refine > Reflections** before running either route.

**New structure:** In **Work > Solve**, select **ShelXT** and enter the expected composition. Include the actual heavy elements: omitting one, or adding one that is absent, can mislead solution. Check the space group from data processing; **Suggest SG** (command `sg`) lists alternatives, and `text` opens the detailed output. Select the appropriate group, then click **Solve**. Inspect the returned space group and atom assignments. SHELXT can return suffixed solution names; subsequent filenames follow the active model, so retain its actual reflection-file association.

**Continue refinement:** Start with the supplied `.res` copied to `.ins` and its corresponding `.hkl`. Open that `.ins` and skip Solve so the existing model is retained.

Q peaks represent electron density, not confirmed atom identities. If solution produces no interpretable model, review composition, cell/symmetry and reflection inputs before proceeding. Do not turn an empty or implausible solution into a completed structure report.
## Refine and inspect the shared model

1. In **Work > Refine**, choose **ShelXL** and **L.S.** (full-matrix least squares). Confirm the reflection file belongs to the active model. Run an initial refinement:

   ```text
   refine 12 4
   ```

   Here `12` is the number of cycles and `4` the number of residual Q peaks displayed. These illustrative settings persist for subsequent refinements until changed; SHELXL carries out the specified cycles regardless of convergence.

2. Review connectivity, atom types and displacement parameters against the expected chemistry and residual density. Correct misassigned atoms using the element buttons. For example, after selecting atoms that should be oxygen, `name sel O` changes their type to oxygen; this is an editing example, not an identification rule. Refine again after changes. Small apparent displacement alone is insufficient to identify an element, and automatic heavy-atom assignments can be wrong.

3. Once the non-H model is assigned and stable, deselect atoms with `sel -u` and make the non-H atoms anisotropic if they are not already:

   ```text
   anis
   refine 12 4
   ```

   Inspect the resulting ellipsoids and any non-positive-definite displacement warnings. Large shifts or implausible displacement parameters call for revisiting the model rather than merely increasing the cycle count.

4. If suitable geometrical riding hydrogens are not already present, add and refine them:

   ```text
   hadd
   refine 12 4
   ```

   Inspect the generated positions and constraints, especially where the chemical environment is ambiguous. **Tools > Hydrogen Atoms** provides HFIX controls; `labels -h -a` displays hydrogen AFIX codes. Preserve an existing justified hydrogen model during continuation rather than blindly replacing it.

5. After the model has settled, apply the suggested weighting scheme using the **Weight** control in Refine, and refine again. When automatic weight updates are enabled, repeat until the suggested weights stabilize. Keep full-matrix L.S. for final cycles.

Interpret the **Refinement Indicators** together:

| Indicator | Use |
|---|---|
| R1, including all-data R1 | Agreement between observed and calculated amplitudes; distinguish the displayed strong-reflection subset from all data. |
| wR2 | Weighted agreement based on intensities, used to track refinement. |
| GooF | Assessment of fit with the weighting scheme; a value near unity is desirable, not a sufficient acceptance rule. |
| Highest peak / deepest hole | Residual electron density requiring review in relation to the atom model. The displayed Q-peak count limits what is shown. |
| Mean / maximum shift | Changes between cycles; persistent large shifts indicate incomplete convergence. |

A converged model can still have wrong atom assignments or symmetry. Use the detailed `.lst` listing, residual density, chemistry and displacement parameters alongside fit indices. Report unresolved model problems explicitly; low R factors alone do not establish a correct structure. Severe disorder, twinning or a required solvent mask changes the modelling task and needs additional guidance.

## Produce the CIF and report

In Refine, select **ACTA**, rather than **No ACTA** or **ACTA NOHKL**, and run the final refinement to generate a CIF with embedded refinement instructions and reflection data. In **Work > Report**:

1. Inspect **Source Files** for metadata conflicts. Check radiation, cell/symmetry, collection and cell-measurement temperatures, crystal information and absorption correction against the supplied experiment records.
2. Resolve conflicts by choosing the supported source. Report-panel entries override imported metadata; **Edit CIF Info** edits override those entries. Missing metadata must be supplied from the experiment, not guessed from refinement results.
3. Click **Merge CIF** to combine the last refinement CIF with the reviewed metadata. The merged file opens in the default editor. Keep HKL/RES included, using **Leave as is** for the SHELXL embedded files or **Include** for the IUCr loop representation.
4. Choose the report name and, if desired, an existing image from the working folder, then click **HTML Report**. Open the resulting HTML file to access the report.

Use the active model's actual basename for these files:

| Output | Access and meaning |
|---|---|
| `.res` | Updated model and refinement instructions; retain for continuation. |
| `.lst` | Full refinement listing and diagnostics; inspect errors/warnings and final cycles. |
| `.cif` | Merged structural results and experimental metadata, with embedded inputs when ACTA/inclusion settings are retained. |
| `.fcf` | Observed/calculated structure-factor output produced with ACTA; retain alongside the CIF. |
| `.html` | Human-readable report in the working folder. |

These artifacts describe a model refined against the supplied diffraction data. Creating them does not itself resolve model or metadata problems.

## Direct SHELXL continuation when needed

For an existing prepared model, run the external program from the folder containing `sample.ins` and `sample.hkl`:

```text
shelxl sample
```

Inspect `sample.lst` and the updated `sample.res`. SHELXL rewrites `.res` after each cycle; after a satisfactory run, copy the reviewed `.res` to `.ins` before the next run, otherwise the old starting model will be reused. Retain the original reflection file. `ACTA` in `.ins` enables CIF/FCF output. Reopen the updated `.ins` in Olex2 and follow the common metadata merge/report steps above. See the [SHELXL user guide](https://shelx.uni-goettingen.de/shelxl_user_guide.pdf), sections 1.1-1.4, for the file contract and instruction syntax.
## Conditional entry and model assessment

For an archival SHELXL CIF containing both `_shelx_res_file` and `_shelx_hkl_file`, drag a working copy into Olex2 to extract model and reflections, then verify their association and continue refinement. A coordinate-only CIF does not supply observations. Preserve accompanying metadata and include files.

For an ordered solved model when using bundled **olex2.refine** instead of SHELXL, read [bundled-engine refinement](references/bundled-refinement.md). Its GN/LM choices and maximum-cycle behavior differ from SHELXL; do not combine their engine-specific settings.

For absolute structure in a fully refined eligible non-centrosymmetric model, read [absolute-structure assessment](references/absolute-structure.md). This requires suitable diffraction evidence and cannot be inferred from a chiral drawing or low R values.

After the final model changes, recompute any refinement-derived geometry uncertainties before reporting them. In the SHELXL route, **View > Geometry > Refine and Save e.s.d. Info** obtains the required covariance information; an ordinary display-only CIF cannot supply it.
