---
name: pyteomics-check-ion-masses-and-isotopes
description: Calculate isotope-specific cation m/z, signed mass errors and natural-abundance isotope stick tables
  with Pyteomics from complete ion formulas, including metal-containing ions.
---

# Ion masses and isotope tables with Pyteomics

Use Python >=3.10 and [Pyteomics 5.0.2](https://pypi.org/project/pyteomics/5.0.2/):

```sh
python -m pip install pyteomics==5.0.2
```

Supply a proposed **complete ion formula**, positive integer charge, and an output path. Include all ligand/adduct atoms and hydrogens: a protonated species already includes its extra H. Do not use adduct expressions such as `[M+K]+`, a trailing charge sign, peptide notation or parentheses. Use the explicit elemental formula convention throughout.

| Mode | Formula | Output |
| --- | --- | --- |
| `exact` | May contain isotope labels such as `Pd[106]` or `C[13]2` | One isotope-specific m/z; optional signed ppm error against the supplied matching observation |
| `distribution` | Unlabelled elements only | Natural-abundance fine isotopologue sticks, probabilities and individual-stick relative intensities |

Unlabelled atoms in exact mode use their most abundant isotope in the bundled mass table, which is not necessarily their lightest isotope. Neither mode discovers a formula, assigns a structure, extracts instrument peaks or fits an observed envelope.

## Calculate and export

Use the bundled [ion table script](scripts/ion_table.py). Replace example formula, charge, observation and paths with actual inputs:

```sh
python <skill-dir>/scripts/ion_table.py C42H35P2Pd[106] --charge 1 --mode exact --observed-mz 707.1263 --output results/exact.csv
python <skill-dir>/scripts/ion_table.py C42H35P2Pd --charge 1 --mode distribution --overall-threshold 1e-8 --output results/sticks.csv
```

Quote isotope-labelled formulas if the shell expands brackets. Output is a CSV plus same-stem JSON metadata. Existing files are refused unless `--force` is explicitly supplied. Exact CSV columns are `isotopes`, `mz`, `observed_mz` and `signed_error_ppm`; an absent observation remains empty, not zero error. Distribution columns are `isotopes`, `mz`, `probability` and `relative_stick_percent`. Metadata records software/table identity, inputs and, for distributions, cutoffs and retained probability.

The script sums neutral-atom masses, subtracts one electron mass per positive charge, and divides by charge. Ordinary Pyteomics `charge=` handling instead adds proton carriers by default; applying it to an already complete cation formula would double-count the adduct. Charge 2 means the formula describes the entire doubly charged ion, not one half of it.

For direct API adaptation use `mass.Composition(formula=...)`, not a positional string that may be read as a peptide sequence. The equivalent carrier route is `composition.mass(charge=z, charge_carrier={"e*": -1}, carrier_charge=1, average=False)`.

## Read the result

- m/z is mass per elementary charge. Positive ppm error means observed m/z is above calculated m/z. Compare matching charge and isotope assignments using externally justified tolerances and calibration uncertainty.
- `probability` is an unrenormalized molecular-state probability. `relative_stick_percent` sets the largest **individual retained stick** to 100; it is not an instrument-broadened peak intensity.
- The default `--isotope-threshold 5e-4` excludes rarer elemental isotopes before combinations are generated. `--overall-threshold` filters molecular compositions afterward. Neither is an analytical detection threshold; neither renormalizes retained probability.
- Inspect `retained_probability`. Lowering the molecular cutoff cannot restore elemental isotopes already excluded by the first cutoff. Lower elemental cutoffs can greatly increase enumeration cost; keep the cutoff positive to avoid admitting zero-abundance entries.
- All elements participate; limiting enumeration to Pd would omit ligand isotope contributions. Fixed isotope labels/enriched samples require a different distribution model.
- Several sticks may be unresolved experimentally. Resolution-aware aggregation and peak matching need a separately defined method; direct stick-to-peak intensity comparisons can be misleading.

Invalid formulas, unavailable mass entries or empty distributions are input/computation failures, not evidence of chemical absence. Agreement supports a proposed composition, not a unique structure, concentration or mechanism.

See the [official mass documentation](https://pyteomics.readthedocs.io/en/stable/mass.html) and [pinned implementation](https://github.com/levitsky/pyteomics/blob/15bb4b3f745f62de2c37f19c83a5bc58bd0bbb8e/pyteomics/mass/mass.py) for syntax and cutoff behavior.
