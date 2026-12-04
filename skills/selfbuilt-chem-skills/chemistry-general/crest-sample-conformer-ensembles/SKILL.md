---
name: crest-sample-conformer-ensembles
description: Generate, restrain, sort, cluster and export molecular conformer ensembles with CREST/GFN2, choosing
  external-xTB or integrated sampling while preserving model and ensemble coverage.
---

# Representative conformers with CREST

Use CREST to search flexible structures, remove duplicates and select representative conformers. The output is a set of candidate geometries and preliminary xTB energy rankings. DFT refinement and transition-state verification are separate tasks.

## Environment and prepared inputs

Use **Linux and CREST 3.0.2**. The external-xTB route below additionally requires **xTB 6.8.0**; the linked integrated-backend route does not. Obtain the Linux binaries from the official [CREST 3.0.2 release](https://github.com/crest-lab/crest/releases/tag/v3.0.2) and [xTB 6.8.0 release](https://github.com/grimme-lab/xtb/releases/tag/v6.8.0). Unpack the matching architecture distributions and put the directories containing `crest` and `xtb` on PATH, following the [CREST setup guide](https://crest-lab.github.io/crest-docs/page/installation) and [xTB setup instructions](https://github.com/grimme-lab/xtb/tree/v6.8.0#installation). The commands below use CREST's `-legacy` external-xTB interface.

Supply:

| Input | Meaning |
| --- | --- |
| `seed.xyz` | One complete geometry: atom count, comment, then element and Cartesian x/y/z in angstroms; include hydrogens and preserve atom order. |
| Charge, `-chrg` | Integer total molecular charge, including its sign. |
| Spin, `-uhf` | Number of alpha minus beta electrons, **not multiplicity**; zero for a closed-shell molecule. |
| Optional `restraints.inp` | Atom-indexed xTB restraint instructions and any referenced coordinate file. Coordination/TS assignments must already be established. |
| Existing ensemble, if clustering only | CREST-compatible concatenated XYZ blocks with the same atom order/composition and numeric energy comments in hartree from a consistent method. Plain labelled geometries without energies are insufficient. |

Choose unrestrained sampling for ordinary conformational exploration. If coordination geometry or a supplied transition coordinate must be retained, first read [restraint preparation](references/constraints.md). Sampling a restrained TS guess does not establish that any output is a saddle point.

## Sample and cluster

Create a fresh working directory for each molecular species or restraint definition and copy the prepared inputs into it. All commands and relative paths below refer to that directory. Retain the seed separately from generated outputs.

For a neutral closed-shell example with eight threads:

```bash
crest seed.xyz -legacy -gfn2 -chrg 0 -uhf 0 -T 8 > crest.out 2>&1
```

For a restrained search, use this command instead after preparing `restraints.inp`:

```bash
crest seed.xyz -legacy -gfn2 -chrg 0 -uhf 0 -cinp restraints.inp -T 8 > crest.out 2>&1
```

Charge, spin and thread count are replaceable example values. These commands use gas-phase GFN2-xTB sampling. CREST applies `-cinp` restraints to the xTB calculations throughout the search.

Check `crest.out` for successful completion (`CREST terminated normally.`), xTB failures and the reported constraints. A missing constraint file can leave restraints unused: confirm it exists and that the log acknowledges its contents.

| File | Use |
| --- | --- |
| `crest_conformers.xyz` | Search ensemble to retain for later selection/refinement. |
| `crest_best.xyz` | Lowest-ranked structure; subsequent sorting may rewrite this file. |
| `crest_clustered.xyz` | Representative set produced by clustering. |
| `crest.out`, `sort.out`, `cluster.out` | Sampling, retained-ensemble and clustering diagnostics. |

Sort and filter first so the clustering coverage decision uses the retained count:

```bash
crest seed.xyz -cregen crest_conformers.xyz -ewin 6.0 -chrg 0 -uhf 0 > sort.out 2>&1
cp crest_ensemble.xyz retained.xyz
```

For clustering only, substitute the supplied ensemble path after `-cregen` and supply its corresponding reference geometry as `seed.xyz`. Keep the ensemble's original energy comments. Use the correct charge and spin consistently in both sorting and clustering.

CREGEN sorts and removes duplicates. `crest_ensemble.xyz` is its retained, energy-sorted ensemble; `retained.xyz` preserves that input for clustering. `-ewin` is an energy window in kcal/mol relative to the lowest ensemble energy; 6.0 is the default, made explicit here. Changing the window at this stage cannot recover structures discarded during the original search.

**Choose coverage before requesting clusters.** In CREST 3.0.2, if the retained count `N > 100*K` for a fixed request `-cluster K`, PCA uses only the **first quarter** of the sorted ensemble (rounded to the nearest integer). Structures beyond that low-energy subset cannot supply representatives when PCA proceeds. An energy window alone does not prevent this limit. For example, N=2,000 and K=10 uses 500 candidates; K=20 avoids the reduction.

The normal path below counts the CREST-written blocks and raises the requested count to at least `ceil(N/100)`, keeping every retained structure eligible for clustering. Ten is a replaceable desired count; preserving coverage may require more representatives.

```bash
K=$(python <skill-dir>/scripts/xyz_ensemble.py plan retained.xyz --desired 10) || exit 1
crest seed.xyz -cregen retained.xyz -cluster "$K" -ewin 6.0 -chrg 0 -uhf 0 > cluster.out 2>&1
```

If the scientific task deliberately prioritizes the lowest-energy quarter instead, retain a smaller K despite `N > 100*K`, record that coverage choice, and replace `"$K"` accordingly. Do not describe its output as representative of the entire retained ensemble. After clustering, verify the participating count in `cluster.out` at `Performing SVD for ... structures`; the export below reports that actual count, the post-CREGEN retained count and the exported count together.

Clustering uses PCA and k-means, selecting the lowest-energy member of each cluster. It is not equivalent to taking the ten lowest-energy conformers. Read `cluster.out` and the actual output count: the requested count is capped by available structures, empty clusters can disappear, a one-structure ensemble is passed through, and insufficient PCA descriptors cause **all structures** to be written as representatives. An empty ensemble is an error.

## Export individual geometries

Use `crest_clustered.xyz` for representative refinement. Use the bundled splitter to validate complete blocks and consistent atom order, preserve coordinates/comments, and create a new output directory:

```bash
python <skill-dir>/scripts/xyz_ensemble.py split crest_clustered.xyz --output representatives --retained crest_ensemble.xyz --cluster-log cluster.out
```

It reports retained, participating and exported counts and writes a `manifest.json` beside individual XYZ files. If the log outcome cannot be identified, it stops rather than declaring clustering success. For an ordinary unclustered ensemble, omit `--retained` and `--cluster-log`; the manifest then reports export only. Export validation does not verify the molecular model or search convergence.

Pass these individual XYZ files, the molecular charge/spin and the restraint record to downstream refinement. Inspect that intended coordination and constrained distances/angles survive within an acceptable range for the supplied chemical task; restraints are potentials, not exact fixes.

Conformational sampling is not a guarantee of exhaustive coverage. Retain the full ensemble when selection may need revisiting. xTB ranks and cluster membership support geometry selection; they do not establish DFT free energies, barriers or reaction connectivity.


## Alternative search interfaces

The common route explicitly uses the external-xTB `-legacy` interface. For CREST 3.0.2's integrated calculator, read [integrated TOML sampling](references/integrated-sampling.md); a separate xTB executable is unnecessary for that route. Do not interchange legacy flags and TOML fields without selecting the corresponding backend. GBSA and ALPB are different solvent models.

For fragile noncovalent complexes and the associated preoptimization/`--nci` choices, read [noncovalent complexes](references/noncovalent-complexes.md). Use the same charge, spin and solvent model during preparation and sampling. Search rankings from different models or restraint definitions are not directly interchangeable.
