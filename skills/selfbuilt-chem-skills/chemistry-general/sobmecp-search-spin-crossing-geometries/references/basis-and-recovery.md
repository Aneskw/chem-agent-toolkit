# Conditional basis input and recovery

## Gen / GenECP input

Read this section only when the chosen basis/ECP needs definitions after the geometry. Both headers and the common tail must agree. The author's FeO+ example uses charge +1, multiplicities 4 and 6, separate A.chk/B.chk, and this route in both headers:

```text
#n B3LYP/genecp force guess(read)
```

For that specific example, write Input_Tail as below. Keep the blank separation between orbital basis and ECP sections, and a blank line after the final SDD line.

```text
O 0
6-311G*
****
Fe 0
SDD
****

Fe 0
SDD

```

The geom file still supplies the blank line ending the coordinate section. For other molecules, replace the element groups, basis and ECP definitions with the scientifically selected definitions for all atoms; do not copy this iron/oxygen model indiscriminately. For Gen without an ECP, provide only the required orbital-basis section. This interface appends the same tail to A and B; state-specific incompatible tails need a separately verified workflow.

## Recover or adjust a search

- **SCF/Gaussian failure:** inspect both most recent logs in JOBS/ (or Job0 logs before the driver starts). The upstream sub_script recognizes “Convergence failure” and Fortran errors, but this is not a complete Gaussian error detector. Missing/extra energy records or incomplete force blocks invalidate the data passed to the optimizer. Resolve the underlying input, SCF or resource problem before another search.
- **Interrupted or exhausted search:** preserve the complete calculation directory first. The author's restart path is a fresh search from the current geom: run prepare.sh, runfirst.sh and runMECP.sh again in that order. This clears checkpoints, history and optimizer progress; it is not an exact continuation. Preserve the current geom as the restart input and record that it may be an unevaluated proposal.
- **Iteration cap:** edit the `while ($num < 100)` limit in temp/runMECP.sh before prepare.sh. A new limit changes the budget, not the convergence requirements.
- **Threshold changes:** the five parameters are in temp/MECP.f, in TestConvergence's PARAMETER statement beginning TDE. Edit only when the scientific task requires it, re-run prepare.sh to compile, and record the actual thresholds with the result. TDE tests the absolute difference between A and B energies, not the energy change between iterations.
- **Oscillation:** first inspect state identity and the starting geometry. The author mentions reducing STPMX in temp/MECP.f from 0.1d0, but explicitly describes the benefit as unverified. It is not a default remedy or a guarantee. Any deliberate change requires preparation/recompilation and preserving the old calculation.

Never re-run preparation before archiving results that must be retained. On a fresh DFT search ensure extract_energy is the SCF extractor and no stale extract_energy2 remains.
