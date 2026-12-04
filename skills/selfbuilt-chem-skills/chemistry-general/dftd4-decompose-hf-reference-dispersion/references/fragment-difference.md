# Estimate fragment dispersion with DFT-D4

Use this workflow for a supplied noncovalent two-fragment geometry, including hydrogen-capped groups extracted from a larger structure. It returns a geometry- and preparation-dependent dispersion contribution. Chemical fragment selection and cap placement require supplied preparation; this workflow does not select them or optimize geometries.

## Environment and prepared inputs

Use the `dftd4` executable from **DFT-D4 4.3.1**. Obtain the Linux standalone distribution from the [official release](https://github.com/dftd4/dftd4/releases/tag/v4.3.1), or follow the version's [official installation instructions](https://github.com/dftd4/dftd4/blob/v4.3.1/README.md#installing) for package or source setup. Put the executable on PATH and check `dftd4 --version`. The subtraction example below uses Python 3 standard-library modules; the DFT-D4 Python API is unnecessary.

Supply three nonperiodic XYZ files with coordinates in angstroms (atom count, comment line, then element and x/y/z rows):

| File | Required meaning |
| --- | --- |
| `complex.xyz` | Both prepared interacting fragments, with their supplied relative placement and any hydrogen caps. |
| `fragment-1.xyz` | First fragment alone, retaining exactly its atoms and coordinates from the prepared complex, including caps. |
| `fragment-2.xyz` | Second fragment alone, retaining exactly its atoms and coordinates from the prepared complex, including caps. |

Before calculation, establish the atom mapping and cap definitions. The complex must contain the same two capped fragments used in the isolated calculations. Do not substitute the entire parent molecule or relax either isolated fragment. Confirm each file represents the intended chemical species and supply its total charge explicitly; the fragment charges should sum to the complex charge for this two-fragment construction. Do not infer neutrality from XYZ files.

## Calculate the three dispersion energies

Work in a fresh calculation directory containing the three files. Replace the filenames and charges below with the supplied values. The three zero charges illustrate a neutral complex made of two neutral fragments; they are not required scientific settings.

```sh
dftd4 --func hf --charge 0 --json complex.json --noedisp complex.xyz > complex.log
dftd4 --func hf --charge 0 --json fragment-1.json --noedisp fragment-1.xyz > fragment-1.log
dftd4 --func hf --charge 0 --json fragment-2.json --noedisp fragment-2.xyz > fragment-2.log
```

Check successful completion of each command before using its output. All paths above are relative to that directory. Use distinct JSON paths to retain all three results; `--noedisp` suppresses the shared `.EDISP` file. Explicit `--charge` overrides any `.CHRG` file beside the geometry.

`--func hf` selects the HF damping parameterization; it does not run an HF electronic-structure calculation or require a wavefunction. Keep the same DFT-D4 version and settings across all three calls: standard D4, default EEQ charge model and default many-body scaling (`s9 = 1`, including the ATM three-body contribution). Do not switch to D4S, EEQBC or a pair-resolved calculation for one member of the subtraction. The [versioned CLI manual](https://github.com/dftd4/dftd4/blob/v4.3.1/man/dftd4.1.adoc) documents these options.

## Subtract and retain the result

Each JSON file contains a scalar `energy` in **hartree (Eh)** and a `version` string. After all three successful calculations, run the following Python example from the same directory:

```python
import json
import math
from pathlib import Path

names = ("complex", "fragment-1", "fragment-2")
results = {
    name: json.loads(Path(name + ".json").read_text(encoding="utf-8"))
    for name in names
}
if any(results[name]["version"] != "4.3.1" for name in names):
    raise ValueError("Expected DFT-D4 4.3.1 for all three results")
energies = {name: float(results[name]["energy"]) for name in names}
if not all(math.isfinite(value) for value in energies.values()):
    raise ValueError("Non-finite dispersion energy")
delta = energies["complex"] - energies["fragment-1"] - energies["fragment-2"]
report = {"energies_Eh": energies, "delta_Edisp_Eh": delta}
Path("dispersion-difference.json").write_text(
    json.dumps(report, indent=2) + "\n", encoding="utf-8"
)
print(f"Delta Edisp = {delta:.12g} Eh")
```

A negative difference indicates a stabilizing modeled dispersion contribution under the chosen fragment/cap preparation. A positive or near-zero difference is a result to inspect, not a software failure. Missing or malformed JSON, an absent `energy`, a failed command or non-finite values cannot be interpreted as zero interaction; resolve the failing calculation before subtraction. Use fresh outputs rather than files left by an earlier run.

Retain the three XYZ files, charges, atom/cap mapping, commands, logs, JSON energies and subtraction report together. Compare alternative structures only with consistent fragment definitions, cap treatment and settings. This difference is not a total binding energy, free energy or atom-pair decomposition; charge-dependent D4 terms and the three-body contribution are evaluated separately for each system. Its magnitude depends on geometry, charge assignments and capping, and it carries no statistical uncertainty estimate from these three calculations alone.