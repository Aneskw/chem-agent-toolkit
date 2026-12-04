# Competing-channel conformer analysis

Read this when accepted TS conformers have been assigned to competing channels. Use the correction, scaling, standard-state and per-file checks in [the main workflow](../SKILL.md), adding labels to the same invocation.

## Establish meaningful channel sums

Inputs must describe competing pathways on a common energy reference, with comparable composition, charge, multiplicity, electronic-structure/solvation treatment and thermochemical conventions. Supply already validated TSs connecting the intended reactant/product states. Interpret Boltzmann-weighted TS sums as a kinetic selectivity model only when that competition and conformer accessibility are scientifically justified.

Provide distinct conformers with an appropriate counting convention. Repeated optimization outputs of the same conformer do not constitute extra pathways. The CLI sums one contribution per included file; it has no label-argument degeneracy weights. If the intended analysis needs additional statistical weights or kinetic factors not represented by these files and energies, establish that treatment before using this route. Do not manufacture duplicate files as weights.

## Label and compute

Example: three accepted TS conformers lead to one enantiomer and one leads to the other. Their counts need not be equal. Place their frequency files and, when used, matching `_TZ` single points in the analysis directory. Then:

```sh
goodvibes "TS_*.log" -q --qs grimme --fs 100 --fh 100 --bav global --temp 298.15 --conc 1.0 -v 1.0 --zpe-vscal 1.0 --spc TZ --check --imag --label "major=TS_major_*" --label "minor=TS_minor_*" --json channels.json --output channels
```

Replace filenames and settings as in the common path. Omit `--spc TZ` for frequency-only analysis and restrict the input list to frequency files. Names `major`/`minor` are input labels, not a guarantee of which population is larger; `R`/`S` or product identifiers may be clearer.

Patterns match each file's basename or immediate parent-directory basename. The first matching label wins. Unmatched files are silently outside the channel sums. Use nonoverlapping patterns and check every intended file appears exactly once in `files_per_label`. A label with no matching files is an error. Missing individual energies can be skipped while other files contribute, so perform the per-file energy checks from SKILL.md on all expected contributors.

Default counting includes every file. `--check` can flag duplicates but does not remove them. If choosing `--dedup`, inspect the exclusions: automatic similarity is not a substitute for identifying physically distinct pathways and can change channel weights. Keep the resulting counting policy with the result.

## Access and interpret the ensemble result

Use the per-file `results` energy checks first. Then read the separate selectivity block:

```python
import json
from pathlib import Path

data = json.loads(Path("channels.json").read_text(encoding="utf-8"))
block = data["selectivity"]
if block["key"] != "gibbs":
    raise ValueError("Expected quasi-harmonic Gibbs weighting")
for result in block["results"]:
    print(result["temperature"], result["files_per_label"])
    print(result["populations"], result["preferred"])
    print(result["ee"], result["ddG"])
```

`selectivity.results` has one entry for this single-temperature run. Fields:

| Field | Meaning |
|---|---|
| `files_per_label` | Assigned input paths; audit against expected contributors and any duplicate exclusions. |
| `populations` | Fractions normalized to sum to one over included channels; multiply by 100 for percent. |
| `raw_boltzmann` | Sums of exp[-(G_i - G_min)/(RT)] after a shared energy shift; not absolute partition functions. |
| `preferred` | Label with maximum population. At an exact tie the returned label reflects order, not a preference. |
| `ee` | Two labels only: absolute population difference * 100, in percent. It is enantiomeric excess only when labels represent enantiomeric product channels. |
| `ddG` | Two labels only: nonnegative RT ln(p_larger/p_smaller), in Hartree. Null when a zero population makes the ratio divergent. |

The default `key="gibbs"` uses `qh_gibbs_free_energy`. Do not add `--boltz energy` to this workflow: it changes selectivity to electronic-energy weighting. A zero population can reflect underflow, omitted/unusable contributions or extreme model preference; inspect the inputs before interpreting it as physical exclusion.

The CLI also emits `selectivity_lowest`, using only the lowest-energy conformer per label. Use `selectivity` for the promised full-ensemble result. With more than two labels the same grouping produces populations, while `ee` and `ddG` are null; report channel fractions rather than inventing a multiway ee.

Report temperature, correction/scaling/standard-state choices, channel membership, corrected energies, populations, preferred label and, for enantiomer pairs, absolute ee. These are model estimates conditional on conformer coverage, relative energies and counting; this output supplies no calibrated uncertainty or experimental measurement.
