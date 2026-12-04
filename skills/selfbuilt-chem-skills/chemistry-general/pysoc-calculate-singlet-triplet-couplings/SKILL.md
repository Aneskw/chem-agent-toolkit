---
name: pysoc-calculate-singlet-triplet-couplings
description: Calculate state-labeled singlet-triplet SOC components and root-sum-square couplings with PySOC from compatible Gaussian TD-DFT or TDA logs and preserved RWF files.
---

# Singlet-triplet spin-orbit couplings with PySOC

Use the Gaussian-backed Linux workflow below to obtain S0/Tn and Sm/Tn couplings in cm^-1. The calculation uses the supplied geometry and excited states; geometry optimization and choosing the electronic-structure method, solvent, basis and scientifically relevant states are external preparation. DFTB+ and transition-rate prediction are outside this workflow.

## Environment and artifacts

Use **PySOC 2.3.0**, author commit `1a520c682f4851a8ec6e551a04ec5cc89ebc2894`, from the [author repository](https://github.com/gaox-qd/pysoc). Obtain the [pinned source archive](https://github.com/gaox-qd/pysoc/archive/1a520c682f4851a8ec6e551a04ec5cc89ebc2894.zip) and extract it, retaining the `pysoc/data` tree. The commands below address its Python entrypoint directly.

Prerequisites:

- Linux x86-64 capable of running the included `pysoc/data/bin/molsoc` and `soc_td` ELF executables. They need execute permission and compatible native libraries; source inspection does not establish compatibility on a particular host.
- Python 3 with `cclib`, `tabulate`, `periodictable`, `scipy` (upstream `requirements.txt`) and `importlib_resources` (imported by PySOC). Upstream does not pin dependency versions. Arrange these in the execution environment before running; use the pinned [README setup](https://github.com/gaox-qd/pysoc/blob/1a520c682f4851a8ec6e551a04ec5cc89ebc2894/README.md).
- Licensed **Gaussian 16 C.02** and its `rwfdump` utility available on PATH. Obtain/configure Gaussian through [Gaussian](https://gaussian.com/gaussian16/), its [installation/support page](https://gaussian.com/techsupport/), and [runtime setup](https://gaussian.com/running/). Use the site's configured Gaussian environment. This path requires compatible Gaussian utilities even when the calculation artifacts already exist.

Set the repository root (the directory containing the `pysoc/` Python package) on PYTHONPATH:

```bash
export PYSOC_ROOT=/path/to/extracted/pysoc
export PYTHONPATH="$PYSOC_ROOT${PYTHONPATH:+:$PYTHONPATH}"
```

| Required input | Contract |
| --- | --- |
| `calculation.log` | Completed Gaussian TD-DFT/TDA calculation containing both singlet and triplet excited states and printed AO basis data |
| `calculation.rwf` | Preserved binary RWF from that same job, in the log directory, with exactly the same basename |
| Basis representation | Cartesian `6D 10F`, printed using `GFInput`; no g or higher shells |
| Scientific context | Geometry/state assignment, method/basis/solvent and requested state coverage |

A checkpoint or a log alone does not replace the required RWF. Copy a matched pair together if moving artifacts. The pinned CLI does not forward its RWF override argument to the calculator: use matched basenames. For a Gaussian `.out` file add `-p Gaussian`; only `.log` is auto-detected as Gaussian.

## Prepare compatible Gaussian output

Skip this step for an already compatible pair. Otherwise run a fresh excited-state single point at the prepared geometry, preserving its RWF from the outset. Missing RWF data cannot be reconstructed by editing the log.

Save the following adaptable upstream formaldehyde example as `calculation.com`. The molecule, charge/multiplicity, method, basis, memory and state count are example values. Retain the artifact and basis-printing requirements when replacing them.

```text
%mem=1GB
%chk=calculation.chk
%rwf=calculation.rwf
# TD(50-50,NStates=5) wB97XD/TZVP 6D 10F GFInput

SOC single point

0 1
C         -0.131829      -0.000001      -0.000286
O          1.065288       0.000001       0.000090
H         -0.718439       0.939705       0.000097
H         -0.718441      -0.939705       0.000136


```

`TD(50-50,NStates=5)` requests five singlets **and** five triplets. For Tamm-Dancoff calculations replace `TD(50-50,NStates=5)` with `TDA(50-50,NStates=5)`; keep the same artifact requirements and downstream commands. These are alternative scientific approximations, with no assumed numerical equivalence.

In a writable calculation directory, with the site's Gaussian environment initialized:

```bash
g16 < calculation.com > calculation.log
```

Confirm normal termination and converged excited states, and preserve `calculation.log` together with `calculation.rwf`. Use a single completed excited-state job per pair so the log geometry/state data and binary records refer to the same calculation.

## Calculate and retain results

From the directory containing the matched artifacts:

```bash
python "$PYSOC_ROOT/pysoc/program/main.py" calculation.log -c -o soc-intermediates > SOC.csv 2> SOC.stderr
```

The parent directory for `soc-intermediates` must exist; PySOC creates that directory. Use a fresh intermediate directory for each calculation to avoid stale files after failures. `-o` preserves intermediate files, including `molsoc.inp`, `molsoc.out`, `soc_td_input.dat` and `soc_out.dat`. Omitting it uses a temporary directory that is deleted. `SOC.csv` is stdout redirection, independent of `-o`; the shell overwrites the destination.

Default state coverage is every parsed singlet and triplet, including ground-singlet couplings. To restrict coverage, add `-s 2 -t 3` for S1–S2 and T1–T3, with S0 included. If only excited-singlet results are needed, filter S0 rows from the finished table. Keep the default ground-state inclusion: the pinned native source has an indexing defect in its `-n`/no-ground branch. These options are **counts of the lowest states**, not lists of arbitrary state indices. Never request more states than the Gaussian job contains.

The normal invocation uses `-T auto`: screened-nuclear-charge (ZEFF) SOC when every element is supported; otherwise PySOC emits a warning and uses ordinary one-electron SOC (ONE). Inspect `SOC.stderr` and the keyword line in `soc-intermediates/molsoc.inp`, and report which was used. A fallback changes the model; if screened-charge SOC is required, a ONE result does not satisfy that requirement. The default scale is 1.0 and CI-coefficient threshold is 1e-5. Preserve these unless the scientific protocol specifies otherwise. Do not use the advertised `-T zeff` spelling with this pin: the calculator rejects it; supported-element ZEFF is reached through `auto`.

## Read and qualify the table

The CSV header is:

```text
Singlet,Triplet,RSS (cm-1),+1 (cm-1),0 (cm-1),-1 (cm-1)
```

Each row identifies one singlet/triplet pair. The last three values are the reported coupling magnitudes (complex phases are not retained in this CSV) to the triplet sublevels with ms = +1, 0, -1; they are not Cartesian x/y/z columns. RSS is `sqrt(component_plus1^2 + component_0^2 + component_minus1^2)`, without division by three. All four coupling columns use cm^-1.

Read rows by their state labels rather than row position. The pinned parser preserves labels such as `S(0)`, `S(1)` and `T(1)`; these correspond to S0, S1 and T1 in the notation above. S0 is the singlet ground state; excited-state numbering is within each multiplicity, not the combined Gaussian excitation index. Track state character from the original calculation when comparing geometries or methods: equal labels alone do not establish the same electronic state.

Accept the table only after the process succeeds and the requested state pairs are present. A header-only file or missing pair is not a zero coupling. A displayed zero at the text table's four decimal places can reflect rounding; use CSV values for comparisons, while retaining the native output precision limit (components are written to five decimal places before Python reads them). RSS summarizes these three reported components; it is not an ISC rate, uncertainty estimate or triplet yield.

| Failure signal | Action |
| --- | --- |
| Missing RWF / failed `rwfdump` | Check the same-job matched basename and Gaussian utility environment; recover the original binary or rerun the compatible Gaussian job |
| Missing basis section / `Failed to parse QM output file` | Inspect the chained error, `GFInput`, Cartesian shell representation and state data; regenerate incompatible artifacts |
| Requested state count exceeds parsed states | Compare requested counts with the log; reduce the request only if it still meets the scientific objective, or calculate more states |
| Native loader/permission error, missing `molsoc_overlap.dat` or `soc_out.dat` | Resolve host compatibility; inspect retained native outputs and stderr before accepting any redirected file |

Deliver the CSV with its matched input provenance, geometry identity, method/basis/solvent, TD-DFT versus TDA, state coverage, PySOC/Gaussian versions, Hamiltonian keyword and any changed scale/threshold. Native execution and numerical validity must be established in the execution environment.
