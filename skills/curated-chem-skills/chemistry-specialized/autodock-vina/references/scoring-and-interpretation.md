# Scoring, search and validation

## What to compare

Vina reports an empirical affinity score in kcal/mol. Compare compounds under the same receptor preparation, box, scoring function and search protocol. Vina, Vinardo and AutoDock4 have different score scales. Experimental binding affinity requires its own evidence.

The parser's `ligandEfficiency` is the signed docking score divided by the heavy-atom count. It helps inspect size trends; this convention differs in sign from some experimental ligand-efficiency definitions. Compare the underlying poses, score and size together.

## Search settings

Record seed, exhaustiveness, CPU count, number of modes and energy range. Exhaustiveness 32 is a starting point used by the official imatinib tutorial; larger/flexible ligands and larger boxes may need more sampling. Compare several seeds and increase effort until the poses/scores used for the decision are stable enough for the task.

`rmsd_lb` and `rmsd_ub` measure distance from the best returned pose, with different atom-matching conventions. They describe pose diversity. A small best/second score gap marks competing poses for inspection; it alone does not measure search convergence. `atEdge` marks atoms within 1 Angstrom of a box wall or beyond it. Inspect placement and rerun with a larger/recentered box if it constrains the relevant pose.

## Validation

1. Redock a known bound ligand into an aligned receptor. Measure symmetry-aware heavy-atom RMSD to the experimental pose. A threshold around 2 Angstrom is commonly used for pose recovery; record the comparison method and atom mapping.
2. Where available, cross-dock related ligands into other target conformations to assess receptor sensitivity.
3. For ranking, test known actives and suitable decoys, reporting enrichment/ranking metrics and the compounds used.

Keep preparation settings and failed runs with the result table. Calibration supplies evidence for the intended pose/ranking use.

## Specialized cases

Vina/Vinardo use receptor PDBQT and internally generated maps. AutoDock4 needs externally prepared AutoGrid maps. Flexible side chains require separate rigid/flexible receptor files; both must be aligned to the box. Covalent ligands, unusual metals, explicit water networks and substantial backbone motion need an appropriate specialized protocol.

Official references: [basic docking and maps](https://autodock-vina.readthedocs.io/en/latest/docking_basic.html), [Python API](https://autodock-vina.readthedocs.io/en/latest/vina.html), [Meeko](https://meeko.readthedocs.io/en/release/).
