---
name: aarontools-compare-conformers
description: Align molecular geometries to a reference or group conformers by RMSD using AaronTools, with explicit atom correspondence, hydrogen, mirror, and energy choices.
---

# Molecular alignment and conformer grouping

Use reference mode for a fitted RMSD table or aligned coordinates. Use grouping mode for similarity groups within a supplied conformer population. Both start from prepared three-dimensional structures; conformer generation, geometry optimization, energy ranking, and population weighting require separate work.

## Environment and inputs

Use the Python distribution **AaronTools 1.1**, available from [official PyPI](https://pypi.org/project/AaronTools/1.1/). Its declared Python requirement is `>=3.5,<4`, with NumPy and SciPy dependencies. Setup, if needed in the execution environment:

```sh
python -m pip install "AaronTools==1.1"
```

See the [official installation guide](https://aarontools.readthedocs.io/en/latest/tutorials/install.html). Run `rmsdAlign.py` and `unique.py` from that environment's Scripts/bin directory, on PATH. On Windows, if `.py` command association selects another interpreter, invoke `python` with the installed script's full path. These are installed scripts, not `python -m rmsdAlign` modules.

Run the examples from a working directory containing the named files. Replace filenames, atom selections, tolerance, and energy window with task-specific values. Use fresh output names/directories. Preserve input files.

Prefer one XYZ structure per file: atom count, comment line, then `element x y z` rows in angstroms. Supply a separate file for every conformer; these commands read one geometry per input file, not every frame of a trajectory. A multi-frame XYZ leaves only the last frame for comparison. Supported calculation outputs include Gaussian `.log`, ORCA `.out`, and Psi4 `.dat`; the reader normally retains the last geometry. Confirm that this is the intended completed structure. `-if log`, `-if out`, or `-if dat` overrides format detection for candidate files with unconventional extensions; use a recognized extension for the reference file.

## Shared comparison decisions

Before invoking either mode, establish the chemical population and comparison convention:

- Compare chemically corresponding atoms. For a whole-molecule comparison, require equal atom counts and compatible element correspondence after any hydrogen exclusion. Same formula alone does not establish the same connectivity or chemical state.
- Reference mode uses existing atom order by default. Add `-s` for canonical atom sorting when ordering differs. Sorting is a correspondence heuristic, not an exhaustive symmetry-permutation search or a substitute for a known chemical map. Grouping always uses sorted RMSD.
- Both modes include hydrogens by default; `-n` excludes H from the fit and RMSD. Record this choice because it changes the metric. Aligned-coordinate output still contains the entire molecule.
- RMSD is in angstroms after translational/rotational fitting; a low value measures coordinate similarity under the chosen correspondence. It does not establish equal energy, chemical identity, or adequate conformer sampling.

## Reference mode

Given `candidate.xyz` and `reference.xyz` with corresponding atom order:

```sh
rmsdAlign.py candidate.xyz -r reference.xyz -csv -o comparison.csv
rmsdAlign.py candidate.xyz -r reference.xyz -o candidate-aligned.xyz
```

The first command writes columns `reference,geometry,RMSD`. Supply additional candidate filenames before the options to obtain more rows. The second writes a transformed copy in the reference coordinate frame, with `rmsd = ...` in the XYZ comment. It rotates/translates the full candidate without optimizing it or changing its atom order. The reference and original candidate files remain inputs. Omitting `-o` sends the selected output to stdout. `-v` selects RMSD values alone instead of CSV or coordinates.

Use the same `-s`/`-n` choices for the table and coordinate calls. For example, add `-n` to both when the requested result concerns the heavy-atom skeleton. CSV output replaces its destination initially; coordinate output appends XYZ frames if the destination already exists. A fresh filename avoids unintentionally mixing runs.

For corresponding fragments, pass **both** selections, using 1-based atom numbers, inclusive hyphenated ranges, and comma-separated entries:

```sh
rmsdAlign.py candidate.xyz -r reference.xyz -it "1-6" -rt "3-8" -csv -o fragment-comparison.csv
rmsdAlign.py candidate.xyz -r reference.xyz -it "1-6" -rt "3-8" -o fragment-aligned.xyz
```

Here the six selected candidate atoms must correspond chemically, in order, to the six selected reference atoms. These indices are illustrative. For another mapping, enumerate paired indices in corresponding order. Keep selections nonempty with equal counts after `-n` filtering; the underlying RMSD code does not reliably reject unequal counts. Omit `-s` when preserving an explicit atom mapping. The selected fragment determines both the fit and the reported RMSD, while the entire candidate moves with that fit. A fragment fit is not a whole-molecule RMSD; single-atom or collinear selections do not uniquely determine an overlay orientation.

Inspect the table and, when needed, overlay the saved coordinates with the reference in a molecular viewer. Unexpectedly high RMSD should first prompt checking atom mapping and the selected geometry/frame.

## Grouping mode

Supply an explicitly ordered population with distinct filename stems, and choose a geometrically meaningful tolerance:

```sh
unique.py conformer1.xyz conformer2.xyz conformer3.xyz -t 0.15 -d groups
```

This prints the groups, total input count, and number of groups called unique structures. It writes **every member**, including singletons, to:

```text
groups/<formula>/<first-member-stem>/<member-stem>.xyz
```

`0.15` angstrom is the tool default and an example, not a universal scientific cutoff. A candidate joins the first group containing a member with RMSD **strictly less than** `-t`; otherwise it starts a new group. It can match any member, not just the first. Consequently, groups can contain chains whose endpoints exceed the tolerance, and group membership/representatives can depend on input order. The first member names the group; it is not selected by energy. The algorithm does not merge two existing groups when a later structure matches both.

Output geometries retain their original coordinate frames; grouping does not align them for display. XYZ comments and summary RMSDs are the values from the successful member comparison. Although labeled as relative to the first member, they need not be direct RMSDs to that representative. For a representative overlay or direct distance, run reference mode against that first member (add `-s`, and use the same `-n` convention). Preserve the grouping summary separately if mirror matches matter.

Use these conditional options only when their equivalence rules match the task:

| Choice | Invocation change | Consequence |
| --- | --- | --- |
| Compare heavy-atom geometry | Add `-n` | RMSD ignores H, but preliminary buckets still require the same **full** atom count and formula. Differently hydrogenated molecules are not pooled. |
| Treat mirror images as equivalent | Add `-m` | Also tests reflection by negating the x coordinate. Enantiomers can share a group; matching entries are marked `(mirrored)` in stdout. Written coordinates remain the original, unreflected structures. Omit for stereoisomer distinction. |
| Restrict comparisons by energy | Use calculation-output inputs and add, for example, `-e 0.2` | Pairs with parsed energies differing by more than 0.2 kcal/mol are skipped. This is a pairwise similarity restriction, not an energy ranking or a global low-energy cutoff. |

For example, with completed Gaussian outputs at a comparable energy level:

```sh
unique.py conformer1.log conformer2.log conformer3.log -t 0.15 -e 0.2 -d energy-groups
```

Use an explicit number after `-e`. Energies are taken from the reader's `energy` field (internally Hartree) and differences are converted to kcal/mol. Ensure each file actually supplies the intended comparable energy; files lacking energy are **still compared** without that restriction. Ordinary XYZ comment text does not supply a parsed QM energy. If energies are missing, obtain suitable calculation outputs before claiming energy-restricted grouping. This mode supplies no thermochemical or population correction.

A singleton means that no earlier eligible comparison matched under the selected rules; all-singleton output is meaningful. Same-formula isomers can enter the same preliminary bucket, so define a chemically meaningful population before grouping. Use unique stems to prevent same-named members from overwriting each other and a fresh directory to avoid stale files. If only representatives are wanted downstream, select each group's first member from the directory/summary; counting all emitted XYZ files counts inputs, not unique groups.

For either mode, a traceback, unsupported-format error, missing reference, or missing expected artifact is a failure, not an empty scientific result. A header-only table or zero input count does not establish that a population has no matches. Check that supplied files were read and that the reported input count covers the intended population. Report the mode, input set/order, atom or fragment definition, sorting, H/mirror choices, tolerance and any energy restriction with the resulting table or groups.
