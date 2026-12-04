---
name: aarontools-prepare-qm-inputs
description: Prepare inspectable Gaussian, ORCA, Psi4, SQM, or Q-Chem input files from supplied molecular coordinates and calculation settings, using AaronTools CLI or interactive SEQCROW preview and export.
---

# Prepare quantum chemistry input files

Use AaronTools' native writers to translate prepared coordinates and supplied scientific settings into engine input. Choose **CLI** for repeatable generation; choose **SEQCROW** for interactive model selection, constraints, and preview. Calculation execution is a separate handoff.

## Prepare the inputs

Obtain the intended molecular geometry and these choices before writing:

| Input | Required meaning |
|---|---|
| Coordinates | One intended structure per file, with all intended atoms including H. Standard XYZ: atom count, comment line, then element and Cartesian x y z in Å. Preserve atom order when using constraints. |
| Engine | Gaussian, ORCA, Psi4, SQM, or Q-Chem; the target engine must support the requested method and settings. |
| State | Integer total charge and spin multiplicity (2S+1). Supply explicitly; CLI otherwise uses parsed values or 0 and 1. |
| Electronic model | Method; orbital basis and any ECP assignments by element. Semiempirical methods such as SQM have integral basis functions. |
| Job | Single point, optimization, frequencies, or a supported combination; identify TS/constraint selections if requested. |
| Environment | Gas phase or a specified implicit solvent model **and** solvent; any required dispersion, grid, cores, and memory. |

Geometry preparation and selection of scientifically appropriate settings are external prerequisites. Do not infer charge, spin, solvent, or a suitable basis from the filename. A multi-frame XYZ is not a batch interface here: the CLI reader leaves the final frame as the geometry. Split/select the intended frames before input generation.

## CLI setup and normal path

Target **AaronTools 1.1**, available from [PyPI](https://pypi.org/project/AaronTools/1.1/); see the official [installation guide](https://aarontools.readthedocs.io/en/latest/tutorials/install.html). Provision it in the execution environment with `python -m pip install "AaronTools==1.1"` when installation is authorized. Its Python metadata declares >=3.5,<4 and NumPy/SciPy dependencies. Use a Python environment compatible with its installed dependencies.

The distribution installs `makeInput.py` into that environment's scripts directory. Put that directory on PATH, or invoke the installed file with that environment's Python, for example `python /absolute/path/to/scripts/makeInput.py ...`. These are CLI script files, not an assumed `python -m AaronTools.makeInput` module.

Run from a working directory containing `molecule.xyz`, or use explicit paths. This illustrative Gaussian optimization plus frequency request uses replaceable settings:

```sh
makeInput.py molecule.xyz -of gaussian -m B3LYP -b def2-SVP -q 0 -mult 1 -opt -freq -o molecule.com
```

Choose a **fresh output path on every attempt**: `-o` appends, including on reruns. Never point it at the source coordinates. The result is `molecule.com` in the current directory. Without `-o`, input text goes to stdout; `-of` is then required. Always specify `-of` to avoid ambiguous extensions.

| Intent | CLI selection |
|---|---|
| Single point | `-e` |
| Optimization | `-opt` |
| Frequencies | `-freq`; `-t 298.15` sets thermochemistry temperature in K (default 298.15); add `-n` for numerical frequencies |
| TS optimization | `-opt -ts`, only for a supported engine and supplied TS starting geometry |
| Solvated job | Supply both `-sm SMD -sv water` as a replaceable example; use engine-supported model/solvent names |
| Resources | `-p 8 -mem 16` means 8 cores and 16 GB total requested memory; for Gaussian/ORCA this limits selected memory-intensive operations, not total process use |
| Supplied dispersion/grid | `-ed D3` / `-g ...`, using supported choices |

Use explicit method, state and job options for each structure. Avoid `-up/--use-previous` as a general conversion shortcut: it only reuses settings the parser can recover.

For engine selection use `-of orca`, `-of psi4`, `-of sqm`, or `-of qchem`. Appropriate output names are `molecule.inp` (ORCA/Q-Chem), `molecule.in` (Psi4), and `molecule.mdin` (SQM). These formats do not imply equal job support: **SQM has no frequency, TS optimization, or constrained optimization route**. For SQM use a supplied semiempirical method, omit `-b`, and request only a supported job.

Read [basis and engine options](references/basis-and-engine-options.md) for mixed basis/ECP assignment, custom definitions, constraints, or additional engine keywords.

## Graphical mode

Use **SEQCROW 1.10.2 in ChimeraX 1.12**. Follow [graphical input preparation](references/graphical-input.md) for official setup, model/engine selection, settings, preview and file export. It uses the same scientific input contract above and delivers the same kind of engine input file.

## Inspect and hand off

Read the generated file and writer warnings before handing it to the engine:

- Match elements, atom count/order and coordinates to the intended geometry; confirm total charge and multiplicity.
- Confirm method, complete basis/ECP coverage, job sequence, constraints, solvent, dispersion/grid and requested resources. Engine-specific spelling can change (for example Gaussian `def2svp` for `def2-SVP`).
- Inspect the engine sections, including generated basis/ECP blocks and any user-added keywords. Resolve missing-element, unsupported-option or unrecognized-keyword warnings against the requested calculation and the target engine manual. Some warnings are logged after a file has already been written.
- On CLI exceptions, nonzero exit, missing/empty output, or an accidentally appended file, correct the cause and regenerate to a fresh destination. Do not hand off a partial or concatenated file.

Deliver the input path, originating coordinate path, engine, requested settings and any unresolved limitation. If custom basis definitions or restart files are referenced rather than embedded, include those resources and their required paths in the handoff. A generated file is a preparation artifact; it establishes neither engine acceptance nor optimization/frequency results. Only subsequent external calculation can establish those.
