# Refine an ordered small-molecule crystal model

## Environment and starting files

Use **Olex2 1.5 RELEASE** and its bundled **olex2.refine** engine. Obtain the platform distribution through the [official installation page](https://www.olexsys.org/olex2/docs/getting-started/installing-olex2/). On Windows, select 1.5 RELEASE in the installer and satisfy its Visual Studio Redistributable requirement. macOS uses the supplied DMG; Linux uses the ZIP distribution and its `start` launcher. No separate SHELXL executable is required for this route.

Frame integration, intensity corrections and initial structure solution must already be complete. This workflow covers ordered small molecules; a model requiring disorder, twin or solvent-mask treatment needs the corresponding crystallographic method before finalization.

Work in a copy of the structure directory because refinement changes the model and regenerates derived files. Keep the supplied observations and original model available.

| File or information | Role |
| --- | --- |
| `sample.ins` or `sample.res` | Solved atomic model and instructions: cell, radiation, symmetry, composition, coordinates and existing displacement parameters/constraints. A header without atomic coordinates is not a solved model. |
| `sample.hkl` | Matching corrected reflection intensities and uncertainties in SHELX format, with reflection indices h, k, l. It must correspond to the model's cell and indexing. |
| Collection metadata | Crystal description and dimensions, instrument, radiation, temperature and absorption-correction information. Preserve associated metadata files, such as `.CIF_OD`, in the working directory. |

The representative basename `sample` and cycle/peak counts below are replaceable. Preserve supplied cell, symmetry, atom assignments and scientifically justified constraints unless evidence calls for a correction.

## Load and choose the refinement method

Drag the working copy of `sample.ins` or `sample.res` into Olex2; this also sets the working directory to the file's folder. Alternatively use **File > Open**. Within the Olex2 command prompt, an equivalent load is:

```text
reap sample.ins
```

These commands belong in Olex2, not an operating-system terminal.

Under **Work > Refine**, choose **olex2.refine** as the program and verify the **Reflections** file. A differently named HKL can be selected directly from the dropdown without renaming it.

Choose the method under **Work > Refine > Refinement Method**:

| Method | When to select it |
| --- | --- |
| **Gauss–Newton (GN)** | Normal refinement of the prepared model. |
| **Levenberg–Marquardt (LM)** | More strongly damped refinement when GN converges poorly. Reassess the model if convergence remains poor. |

Both methods use the same input and output handoff below. Use full-matrix refinement for final cycles.

## Refine in stages

Start with a short run:

```text
refine 4 5
text
```

The first argument is the maximum cycle count for olex2.refine; it may stop earlier on convergence. The second controls the number of displayed residual-density Q peaks. Both settings persist for subsequent refinements. `text` opens the accumulated console transcript.

Check that the model still has the expected connectivity and element assignments. A residual Q peak is a feature to investigate, not an automatically identified atom.

For a model whose non-hydrogen atoms still need anisotropic displacement parameters, select the intended **non-hydrogen model atoms** in the graphics window, then run:

```text
anis
refine 4 5
```

The anisotropic action affects the selection; with no selection it applies globally. Avoid accidentally including hydrogen atoms or residual peaks. Skip this conversion when the intended atoms are already anisotropic.

Once the non-hydrogen model is settled, inspect existing hydrogens. For a model needing ordinary geometrically placed riding hydrogens, use **Add H** in Toolbox Work or:

```text
hadd
refine 4 5
```

Check their placement and constraints against the chemical environments. These are geometrically placed, constrained hydrogens, not independently measured positions. Retain an existing justified hydrogen treatment rather than replacing it automatically. `labels -h -a` displays hydrogen AFIX codes for inspection.

When the model is essentially complete, enable **Weight** under Work > Refine to adopt the suggested weighting scheme. Refine further, for example with `refine 12 5`, until the weights settle and turn green and parameter shifts approach zero. Longer runs cannot correct a wrong model.

## Interpret the diagnostics

Use **Info > Refinement Indicators** and the transcript together:

| Indicator | Interpretation |
| --- | --- |
| R1 for strong reflections versus R1 for all data | Keep the populations distinct. The strong-reflection display uses Fo > 4σ(Fo). |
| wR2 | Weighted agreement statistic used to track refinement progress. |
| GooF | A value near unity is desirable with the final weighting scheme; it is not independent proof of a correct model. |
| Highest peak / deepest hole | Residual electron-density features; inspect their locations as well as their magnitudes. |
| Mean / Max Shift | Persistent shifts indicate incomplete convergence. Click Max Shift to locate the atom with the largest shift. |
| Reflection counts and parameters | Confirm that the intended dataset was read and understand the model being fitted. |

If shifts fail to approach zero, investigate the model and data association before finalizing. A high R value can indicate an incorrect solution. Small R values, green indicators or a short Q-peak list alone do not establish correctness; the displayed peak count is only a display setting.

## Assemble and retrieve the CIF

1. In **Work > Refine**, select **ACTA**, which requests a CIF including embedded reflection data, and run a final refinement after any instruction changes.
2. Open **Work > Report**. Check Collection, Crystal, Diffraction and Absorption Correction against supplied records. Olex2 searches the working folder for metadata; missing metadata must be supplied from the experiment.
3. Inspect **Source Files**. If Olex2 reports unresolved conflicts, collapse and reopen Report, choose the correct values in the conflict dialog, then reopen Source Files to verify resolution.
4. Use **Edit CIF Info** for necessary corrections. Its edits override earlier GUI and file-derived values, so check them before merging.
5. Under **Include/Exclude HKL and RES**, select **Include** to incorporate the observations and refinement instructions as CIF loops.
6. Click **Merge CIF**. Olex2 merges metadata into the CIF from the last refinement and opens the assembled file in the default text editor. Retrieve its actual path from that editor and retain it with the returned RES model and original HKL in the structure directory.

The RES records the refined model; the HKL records the observations; the merged CIF combines structural results, metadata and included refinement artifacts. Re-run refinement and merge again after model changes so the delivered CIF describes the final state. Report the selected engine/method, final diagnostics and any unresolved scientific or metadata issue with the artifacts.

For requested CIF validation, Olex2 exposes **IUCr checkCIF** under Report and the [official service](https://checkcif.iucr.org/) accepts CIF submissions. Full structure-factor validation additionally requires the FCF file; a CIF-only report has that limitation. Inspect alerts before treating the CIF as ready for publication.
