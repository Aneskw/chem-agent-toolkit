# Optional atom and atom-pair contribution indices

Use this route when the question is which atoms or cross-fragment atom pairs contribute most strongly to the original IGM signature. It supplements the spatial fields; it does not replace them.

From the IGM postprocessing menu choose `6`. If more than two fragments were defined, select the two fragments to analyze. At least two fragments are needed for this route. Choose the Becke multi-center integration grid: the documented GC example uses `2 High quality`. This integration grid is separate from the rectangular grid used for the field cubes. Record its quality and the selected fragment pair, and compare results using consistent integration settings.

After integration, inspect `atmdg.txt` in the current working directory. It contains atom δG_atom and pair δG_pair indices and their percentages, sorted from largest to smallest, plus the sum of pair indices. Zero pair terms may be omitted, as illustrated by the manual's example. δG_pair is the integral of the two-atom δg constructed from those atoms' free-state densities. δG_atom is the sum over partner-fragment atoms. Pair percentages normalize over all pairs between the two selected fragments; atom percentages normalize within each fragment. Do not sum the atom percentages from both fragments as one 100% allocation.

Use high-ranking pairs as candidates for inspecting spatial interaction features and identifying “hot” contacts. The manual explicitly says the pair percentages cannot accurately represent contributions to interaction energy. Do not label them an energetic decomposition or infer kcal/mol values. Pairwise index sums should not be substituted for the multi-fragment δg_inter field integral: their definitions differ.

When prompted, `y` also exports `atmdg.pdb`, preserving all atoms of the current system. Its **beta** field stores 10 × δG_atom and its **occupancy** field stores δG_atom(%). Preserve the scaling when handing this file to a molecular viewer; it is a visualization encoding, not a physical occupancy or temperature factor.

`IBSIW.txt` is also exported. Its pair index is 100 × δG_pair / d² with d in Å; the manual gives formal units a.u./Å². Keep it identified as a distinct interaction-strength indicator, not an energy. If reporting numerical rankings, retain the underlying δG values, normalization definition and integration setting alongside any percentage figure.

Interface and definitions: Multiwfn 2026.11.29 manual §3.23.5, pp.306–309; worked contribution-index example §4.20.10.1(4), pp.887–888.
