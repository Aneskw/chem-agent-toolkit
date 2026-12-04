# Restraints for coordination and transition coordinates

Read this reference when the search must retain a supplied metal coordination geometry or transition-state coordinate. Atom numbers are **one-based positions in the seed XYZ**, including hydrogen atoms. Keep that ordering throughout sampling and export.

Choose restraints from the chemical structure already supplied. CREST cannot infer the intended transition state or a universally appropriate coordination restraint set. Use restraining potentials rather than exact atom fixing so the remaining conformational degrees of freedom can relax.

## Restrain a selected core

For a core whose internal geometry should stay near the input geometry, CREST can generate the file and its reference coordinates. In the sampling working directory:

```bash
crest seed.xyz -legacy -constrain 1-4 > prepare-restraints.out 2>&1
cp .xcontrol.sample restraints.inp
```

Replace `1-4` with the actual core atom list. This is a preparation call: it writes `.xcontrol.sample` and `coord.ref`, then stops without performing the conformer search.

Inspect the generated `restraints.inp`:

- `$constrain` contains the selected core atoms, a `force constant=0.5` default and `reference=coord.ref`.
- `$metadyn` selects the complementary, mobile atoms for RMSD-based metadynamics.
- Keep `coord.ref` beside the input file, or update its path if moved. It is a coordinate reference, not a new search result.

The generated strength is a tool default, not a scientific requirement. Adjust it only with a specified restraint rationale. Leave mobile atoms available for the search; restraining every atom defeats conformer exploration. Preserve the generated reference and metadynamics selection when editing the core-restraint file.

## Restrain selected coordinates

Use individual distance/angle restraints when the intent is to preserve selected metal-ligand coordinates or a TS reaction coordinate rather than a whole core. Create `restraints.inp` with the flags in the first column:

```text
$constrain
  force constant=0.05
  distance: 1,2,2.30
  distance: 1,3,2.45
$end
```

This is an illustrative pair of restraints, not a metal-specific prescription. Replace atom indices with the required pairs and 2.30/2.45 with the supplied target distances in angstroms. To preserve a seed distance, calculate the Euclidean distance between those two XYZ coordinate rows once and write that numerical value. Use explicit targets throughout CREST's repeated xTB calls. xTB also accepts `auto`, but it evaluates that target from the geometry supplied when an xTB calculation initializes; it does not by itself encode a permanent seed-geometry target. The illustrated coefficient is 0.05 in xTB's atomic-unit convention (Eh/bohr squared for a quadratic distance potential); select the strength for the intended geometry preservation.

An angular restraint can be written as `angle: 2,1,3,90.0`, with a supplied numerical target in degrees. The middle index is the angle vertex. A single distance does not generally preserve an entire coordination geometry; supply the distances/angles that define the intended structure.

For a TS guess, use the same syntax on the relevant forming/breaking coordinate, such as `distance: 1,2,2.30` with its numerical target replaced by the supplied TS distance, and include any separately necessary coordination restraints. This keeps the reaction coordinate near the supplied guess while sampling other degrees of freedom. It does not locate or validate a transition state.

Use an explicit `$metadyn`/`atoms:` selection only if the sampling design requires an RMSD subset. CREST's generated core template supplies one automatically; a coordinate-only file can omit it and use the ordinary RMSD selection. Do not copy a mobile-atom list from another molecule.

## Apply and inspect

Return to the main workflow's restrained command with `-cinp restraints.inp`. Verify that `crest.out` acknowledges the file and prints its interpreted restraints. A path typo must be corrected before relying on the result: CREST can continue without a missing constraint file.

Inspect representative coordinates against the intended targets. If the core dissociates or the TS coordinate changes materially, revise the supplied restraint design or strength and rerun in a fresh directory; changing the cluster count will not fix the sampled geometry. Preserve the restraint file and reference with the exported conformers. Downstream stationary-point refinement must explicitly decide whether to retain or release these sampling restraints.

For syntax details, use the [xTB 6.8.0 xcontrol manual](https://github.com/grimme-lab/xtb/blob/v6.8.0/man/xcontrol.7.adoc) and [CREST 3.0.2 constrained-sampling example](https://github.com/crest-lab/crest/blob/v3.0.2/examples/expl-4/run.sh).
