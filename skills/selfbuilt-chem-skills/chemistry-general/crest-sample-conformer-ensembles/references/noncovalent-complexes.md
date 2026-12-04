# Weakly bound complexes: preoptimization and NCI sampling

Use this branch when relative arrangements of supplied molecular fragments matter. It needs the main workflow's CREST 3.0.2 and external xTB 6.8.0 environment, complete complex XYZ, state and solvent choices. Preserve the original structure and work in a fresh directory. NCI sampling applies an ellipsoid wall during biased dynamics and removes it during geometry optimization; it does not impose a validated binding geometry.

First preoptimize at the search model, replacing the neutral closed-shell example settings:

```sh
xtb complex.xyz --gfn 2 --chrg 0 --uhf 0 --opt > xtb.out 2>&1
```

Inspect convergence and `xtbopt.xyz` before continuing. The warning `ANCopt failed to converge the optimization` invalidates the handoff even when a geometry file exists. Inspect that the intended fragments, connectivity and protonation remain suitable; the reference geometry affects CREST topology checks.

```sh
crest xtbopt.xyz --v3 --nci --gfn2 --chrg 0 --uhf 0 -T 4 > crest.out 2>&1
```

These flags target the documented 3.0.2 external-xTB interface. For a justified GBSA-water search, append `--gbsa h2o` to both commands. Use corresponding choices for other supported solvents/models rather than mixing preparation and sampling conditions.

Return to the main completion, geometry inspection and export steps. Keep `xtbopt.log` for preparation diagnostics and the complete CREST ensemble for revisiting selection. Search energies/populations are not binding affinities or DFT free energies; successful confinement is not evidence of exhaustive sampling. For wall changes use the [official NCI example](https://crest-lab.github.io/crest-docs/page/examples/example_3.html).
