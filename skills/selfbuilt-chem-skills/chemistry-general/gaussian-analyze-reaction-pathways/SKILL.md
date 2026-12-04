---
name: gaussian-analyze-reaction-pathways
description: Optimize and validate supplied reaction-path structures with Gaussian, check transition-state connectivity,
  and assemble electronic or free-energy comparisons under an explicitly selected complete calculation protocol.
---

# Characterize and compare reaction pathways with Gaussian

Use prepared molecular states and a proposed pathway to obtain validated stationary points, optional IRC connections and consistently referenced energies. Begin at the stage supported by the supplied inputs:

| Available input | Start here |
| --- | --- |
| Starting geometries | Write optimization/frequency inputs, then validate each state |
| Validated geometry/frequency checkpoints | Preserve them and prepare the requested single points or IRC jobs |
| Completed logs | Audit the calculations and assemble the energy ledger; do not rerun accepted jobs without a reason |

## Establish the calculation contract

Supply geometry and atom correspondence, charge/multiplicity, intended minimum or TS, and the complete electronic model: functional, dispersion, per-element basis/ECP, angular-function conventions and environment. For Gibbs comparisons also establish temperature, thermochemistry and standard-state treatment. Supply the proposed connected states and balanced reaction/reference inventory. Structure/conformer generation and model selection require scientific justification outside the mechanical execution steps below.

Choose one coherent route:

| Route | Geometry and frequencies | Energy used in the comparison |
| --- | --- | --- |
| Same-level analysis | Same selected model for every state | Electronic or corrected total from that model |
| Two-level analysis | Common lower-level optimization/frequencies | Higher-level electronic energy plus the matching lower-level thermal correction |
| Solution analysis | Explicitly choose gas-phase geometry or solution optimization | Selected solvent electronic model; preserve the chosen geometry/thermal convention |

Parameter changes alone do not require a new workflow. Record them in the input/ledger. A change to geometry surface, thermal model, reference state or energy composition changes the route and must be treated explicitly. Never select a protocol solely because it appeared in a chemically related paper.

## Prepare and run

Use licensed Gaussian 16 C.02 on a platform in its [binary matrix](https://gaussian.com/g16/g16_plat.pdf), with the site's environment initialized and writable scratch. See [installation/support](https://gaussian.com/techsupport/) and [running Gaussian](https://gaussian.com/running/). In a Bourne shell, `g16root` is the parent of `g16`; source `$g16root/g16/bsd/g16.profile` and set `GAUSS_SCRDIR` to allocated scratch. Match memory/threads to the host allocation.

Read [input and basis handling](references/input-and-basis.md) when writing inputs, changing basis/ECP or transferring checkpoint geometry. It contains complete layout examples; substitute the supplied scientific model rather than adopting their illustrative parameters.

Keep separate basenames/directories for states, conformers and stages. Run each prepared deck from its calculation directory:

```sh
g16 < state.gjf > state.log
```

Preserve input, log and checkpoint together. Check route/model, convergence and final geometry. Use matching-level frequencies: a minimum has no imaginary vibrational modes; a first-order TS has one corresponding to the intended motion. Inspect small negative modes and convergence rather than deleting them by a threshold. Normal termination alone does not establish a minimum or the intended TS.

## Follow a transition step when needed

Read [TS searches and IRC](references/transition-states-and-irc.md) for a supplied TS guess, QST2/QST3 endpoints, or a connectivity question. That branch returns validated endpoint identities to this workflow. An energy-only task using already accepted structures needs no new IRC calculation.

## Assemble the requested energy

Read [energy assembly](references/energy-assembly.md) for exact output quantities, two-level combinations, standard states and optional quasiharmonic processing. Keep electronic, enthalpic and Gibbs comparisons in distinct columns.

Use [the log summary helper](scripts/summarize_logs.py) for mechanical extraction:

```sh
python <skill-dir>/scripts/summarize_logs.py R.log TS.log P.log --output results/log-summary.csv
```

It writes CSV and companion JSON, refuses existing output paths, and reports each termination-delimited segment separately. Missing quantities remain unavailable. `last_scf_hartree` is a ground-state HF/DFT observation, not a post-SCF total or automatic acceptance verdict. Inspect the selected segment, actual method, mode motion and job completeness before using any extracted value.

Return a ledger with state/conformer, charge/spin, input/log/checkpoint, model, validation status, imaginary modes, required endpoint identities, each energy/correction and the chosen comparison reference. Balance atoms and charge across the inventory, including released ligands, substrates and proton/water partners. Calculate a barrier against its stated reactant inventory, then convert the final difference (about 627.5095 kcal/mol per hartree).

Deliver the requested structures, comparison table and source artifacts. Preserve unresolved jobs and absent evidence as statuses, not zero energies. Interpret the result within the supplied pathways, conformer coverage and model; a lower calculated barrier does not establish an experimentally unique mechanism.
