---
name: swissadme-pkcsm-screen-admet
description: Screen checked small-molecule SMILES with SwissADME and/or pkCSM, preserving identity, endpoint-specific
  units and model limits in exported drug-likeness and ADMET results.
---

# Profile small-molecule ADMET properties

Choose SwissADME for physicochemical properties, lipophilicity, drug-likeness filters and medicinal chemistry alerts; choose pkCSM for absorption, distribution, metabolism, excretion and toxicity endpoints. Use both for complementary profiles, keeping their results separate.

## Access and preparation

Use a JavaScript-enabled browser with download access. Official entrypoints are [SwissADME](https://www.swissadme.ch/) and [pkCSM Predict](https://biosig.lab.uq.edu.au/pkcsm/prediction). These hosted interfaces were inspected on 2026-12-02; neither exposes a selectable model release. Record your actual access date and preserve submissions and results. No local installation or API is needed. For non-academic pkCSM use, follow the site's License link.

Start with a table containing a unique `compound_id`, checked identity, submitted SMILES, and chosen protonation/tautomer/stereochemical representation. Identity curation and obtaining a chemically justified representation are external preparation. Do not infer structures from ambiguous names or silently choose among unresolved isomers. Individual-structure predictions do not describe a measured isomer mixture.

For SwissADME, use the relevant neutral form unless the molecule is a permanent ion or zwitterion. Its models do not uniformly neutralize input; its log P predictions are not pH-dependent log D. Record changes against the original identity. For pkCSM, use checked canonical SMILES; SwissADME's neutral-form recommendation does not establish a pH-specific pkCSM preparation method. If submissions differ, retain both and identify the difference when comparing results.

SwissADME's models apply mainly to druglike organic small molecules, very short oligopeptides and short oligosaccharides. Accepting a SMILES does not establish applicability to very different structures. pkCSM also predicts small-molecule endpoints; do not extend claims to macromolecules.

## Run the selected service

Read the complete route for each selected service:

- [SwissADME execution and CSV export](references/swissadme.md).
- [pkCSM single input, conditional batch upload and interpretation](references/pkcsm.md).

For a representative complementary run, use a checked aspirin record `aspirin_demo` with neutral SMILES `CC(=O)Oc1ccccc1C(=O)O`. Replace this example with the user's prepared identity and structure. Submit the named line to SwissADME and the SMILES alone to pkCSM, selecting ADMET there. Follow both routes through identity inspection and output capture. This example supplies no numerical predictions.

## Reconcile and deliver

Use separate `swissadme/` and `pkcsm/` output directories. Save exact submissions, exports, access dates and selected model classes. For pkCSM single results, save the result page and transcribe its labeled table into a service-specific CSV if no download is offered; label that CSV as transcribed. These directory names are local conventions.

Create an identity-matched summary:

| Field | Meaning |
| --- | --- |
| compound_id | Original identifier, not inferred row rank |
| service, access_date | Predictor provenance |
| submitted_smiles, returned_identity | Submission and returned SMILES or inspected depiction |
| endpoint, model | Exact labels, including CYP isoform and substrate/inhibitor distinction |
| value, unit_or_category | Raw value and displayed scale/unit, or classification label |
| status, notes | Matched, missing, invalid or unresolved identity; interpretation limits |

Reconcile coverage against submitted identities. Do not join by row position: invalid entries may be ignored and tables may be sorted. Use names plus structures/SMILES. If batch output lacks sufficient identity information, resolve entries through single-molecule results before attributing predictions. Preserve failed or missing entries; zero is not a missing value.

Filter acceptance is not demonstrated efficacy, an alert is not measured toxicity, and a negative toxicity class is not proof of safety. Do not convert classes into calibrated probabilities, invent confidence intervals, or average services into a consensus ADMET score. Report disagreements with their model and input representation. Use profiles to prioritize follow-up assessment.

## Model-specific submission and results

For detailed SwissADME output/group meanings, read [SwissADME screening](references/swissadme.md). For pkCSM output units and batch submission limits, read [pkCSM screening](references/pkcsm.md). Use only the service needed by the task; an overlapping endpoint from two models is not automatically a consensus estimate. Preserve supplied structures and ionization/stereochemical conventions rather than altering them to improve predictions.
