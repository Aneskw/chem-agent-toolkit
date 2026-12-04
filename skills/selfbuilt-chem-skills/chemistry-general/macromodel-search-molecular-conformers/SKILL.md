---
name: macromodel-search-molecular-conformers
description: Use MacroModel to search conformations or minimize prepared 3D molecular structures, retaining calculation failures and writing optimized structures for further analysis.
---

# Molecular conformer search and minimization

Use the same file-processing workflow for two tasks:

| Mode | Select when | Result per successful input |
| --- | --- | --- |
| Search | Alternative conformers are needed | A list of sampled conformer structures |
| Minimize | Existing geometries need local relaxation | One minimized structure |

## Environment and prepared inputs

Use **Schrödinger Suite 2026-4 with licensed MacroModel**. Obtain the distribution and platform requirements through the [official release/download page](https://www.schrodinger.com/release-download/). Set `SCHRODINGER` to that installation's root and use its supplied Python environment: `$SCHRODINGER/run` sets the executable and library paths. A separately installed Python cannot import the Schrödinger modules. The example uses Bash on a supported Linux installation and the Suite's Apache Beam transforms.

Supply `prepared.maegz` (or a Maestro `.mae` file) containing one or more chemically prepared 3D structures. Connectivity, stereochemistry, protonation, and any oligomer end groups must already be resolved. SMILES or 2D structures need external 3D preparation, such as LigPrep, before this workflow. Polymer construction and oligomer truncation are also external preparation.

Choose the physical model explicitly. The example selects `OPLS3e`; the API default is `oplsaa2005`, and `OPLS4` is another accepted value. Set `use_solvation=False` for gas phase or `True` for **GB/SA water**. This Boolean does not select chloroform or an arbitrary solvent.

## Run either mode

Save the following adaptable example as `workflow.py` in a new working directory beside the prepared input. Relative paths resolve from that directory. Use distinct output paths for separate calculations so their structures and logs stay together.

```python
import json
import apache_beam as beam
from schrodinger.application.transforms.chemio import (
    ReadFileToStructures,
    WriteStructures,
)
from schrodinger.application.transforms.macromodel import RunMacroModel

MODE = "search"  # Change to "minimize" for local relaxation.
if MODE not in {"search", "minimize"}:
    raise ValueError("MODE must be search or minimize")

config = dict(
    force_field="OPLS3e",
    search_method="mcmm" if MODE == "search" else None,
    use_solvation=False,
    steps=500,
    energy_window=50.0,
    crms_distance=0.25,
    max_conformers=0,
    random_seed=17,
)

def report_and_extract(result):
    source = str(result.source_id)
    print("MM_RESULT " + json.dumps({
        "source_id": source,
        "success": result.success,
        "output_count": len(result.output_structures),
        "error_message": result.error_message,
    }), flush=True)
    if result.success:
        for index, st in enumerate(result.output_structures, start=1):
            st.property["s_user_Input_Source"] = source
            st.property["i_user_Conformer_Index"] = index
            yield st

if __name__ == "__main__":
    print("MM_CONFIG " + json.dumps(config), flush=True)
    with beam.Pipeline() as pipeline:
        _ = (
            pipeline
            | "Read prepared structures" >> ReadFileToStructures("prepared.maegz")
            | "Calculate" >> RunMacroModel(**config)
            | "Report and extract" >> beam.FlatMap(report_and_extract)
            | "Write structures" >> WriteStructures("optimized.maegz")
        )
```

Run it from that working directory:

```bash
"$SCHRODINGER/run" ./workflow.py > run.log 2>&1
```

The settings below are adaptable search choices, not universal scientific requirements:

| Key | Meaning |
| --- | --- |
| `search_method` | `"mcmm"` requests conformational search; `None` requests minimization only. |
| `steps=500` | Search effort; change for the molecule and sampling need. |
| `energy_window=50.0` | Conformer acceptance window in kJ/mol. |
| `crms_distance=0.25` | Maximum atom-distance criterion for duplicate detection, in angstroms. |
| `max_conformers=0` | No cap on the number retained; this does not establish exhaustive sampling. |
| `random_seed=17` | Explicit search seed; the API value `0` means random. |

Search controls do not turn minimization into a search when `search_method=None`. Both modes use the same force field and solvent selection. The API also exposes `minimizer`, `max_minimization_steps`, and `convergence_threshold` when the minimization protocol needs to be specified; consult the [2026-4 configuration reference](https://learn.schrodinger.com/public/python_api/2026-4/api/schrodinger.application.transforms.macromodel.html#schrodinger.application.transforms.macromodel.MacroModelConfig) for those controls.

## Read and interpret the results

`optimized.maegz` contains successful output structures, leaving the input file unchanged. The example adds two metadata properties: `s_user_Input_Source` connects each output to its `MM_RESULT` log record, and `i_user_Conformer_Index` identifies its position within that input's returned list. This index is not an energy rank. Output file order is not an input-to-output mapping.

`run.log` contains the configuration, one reported result per processed input, and runtime diagnostics. A completed pipeline can contain individual failed calculations: inspect `success` and `error_message`, not just the shell exit status. If output is empty or absent, inspect the log for failed inputs, zero returned structures, an empty input file, or a pipeline-level error. An empty result is not evidence that the molecule has no conformations.

Minimized structures carry potential energy as a structure property with the documented naming pattern `r_mmod_Potential_Energy-*`. Inspect actual keys instead of assuming one fixed suffix. For example, run this with the same Suite Python environment after a completed calculation:

```python
from schrodinger import structure

with structure.StructureReader("optimized.maegz") as reader:
    for st in reader:
        energies = {
            key: value for key, value in st.property.items()
            if key.startswith("r_mmod_Potential_Energy-")
        }
        print(st.property["s_user_Input_Source"],
              st.property["i_user_Conformer_Index"], energies)
```

Retain energy properties as returned and compare structures under consistent force-field and solvent conditions. Search results are a sampled set; a minimized geometry is a local result. Neither alone establishes a global minimum, an equilibrium population, or experimentally confirmed folding. Use the exported structures for subsequent inspection or calculations with their preparation and configuration records.
