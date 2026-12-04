# Electron sharing: choose the partition

Both routes start from the original orbital wavefunction and preserve its atom indices. The index is dimensionless and can serve as a bond-order metric. The spatial partition is part of the result's identity; record it rather than reporting only “DI”.

## AIM-basin DI

Use a file carrying **basis-function information**, preferably `.fch`/`.fchk`. Follow manual §3.11.12, p. 136:

1. Load the wavefunction, enter main function `9` (bond order analysis), then subfunction `12` (DI between AIM basins).
2. Select integration grid quality from the displayed choices. The function uses uniform together with atom-centered grids; increasing quality increases cost and accuracy. Record the choice.
3. Let the calculation finish and retain the printed DI results and any integration diagnostics. Extract the entries for the requested atom indices, preserving element labels and matrix headings if results are tabulated. A CP index from the topology session is not an atom index here.
4. For values whose numerical precision affects the comparison, repeat at a higher offered grid quality and report the observed change. Do not add digits beyond the demonstrated precision. If a requested pair is absent, inspect the output/menu filtering or available complete matrix before assigning a meaning; absence alone is not zero.

This dedicated entrypoint supplies density-basin DI without requiring manual construction of basin grids through main function 17. Topology CP searches are not a prerequisite for entering `9` / `12`.

DI measures electron sharing between density-defined AIM basins. It can be interpreted as a covalent bond-order metric, but tends to be smaller for more polar bonds; values for nonpolar bonds are often closer to Mayer/FBO values. Use the program's total DI; if spin components are printed, label them and distinguish their sum. The general DI formulation and occupations are described in manual §3.18.5; do not label the index as a literal number of electron pairs or double/halve the printed value.

## Fuzzy bond order

Follow manual §3.11.6, pp. 130–131:

1. Load the original wavefunction, enter `9`, then `7` (fuzzy bond order).
2. Retain the printed pair values and their atom indices. Multiwfn uses Becke fuzzy atomic spaces, sharpness `k=3`, with modified CSD radii. Report this as **FBO (fuzzy-space DI)** rather than AIM-basin DI.
3. The documented default numerical integration is 40 radial × 230 angular points. When refinement is needed, edit the complete local `settings.ini`: set `iautointgrid=0`, and select increased supported `radpot` and `sphpot` values according to the settings-file comments. Restart and rerun the same input and pairs. Record both grids and the observed differences.
4. `bndordthres` in `settings.ini` controls which pair values print. Lower it sufficiently and rerun if a weak pair is missing. Retain the threshold with the result; do not treat a suppressed entry as a vanishing FBO.

FBO is a fuzzy-space electron-sharing measure and is usually more stable to basis-set changes than Mayer bond order. It is not required to match density-basin DI, particularly for polar bonds. Compare the same definition and settings across a molecular series. Numerical refinement assesses integration sensitivity, not uncertainty in the chemical model.
## Mayer bond order

Use a basis-bearing orbital wavefunction (`.fch/.fchk`, `.mwfn`, `.molden` or `.gms`); `.wfn/.wfx` lacks the basis information for this mode even when FBO is available. Diffuse functions can make Mayer indices unreliable; disclose that limitation rather than silently changing the wavefunction.

From the shared session, select bond-order analysis `9`, then **Mayer bond order** (subfunction `1` in the documented builds), then answer `y` to full-matrix export. Preserve working-directory `bndmat.txt` as a distinct file such as `mayer-matrix.txt` before another export overwrites it. Return with `0`, then use the fuzzy route above only when that second descriptor is requested. Numerical menu identifiers must match the installed build; use the named analysis rather than blindly replaying numbers from another snapshot.

For weak pairs, read the full matrix and the printed threshold. `bndordthres` controls screen filtering (documented default 0.05); a suppressed pair is not zero. Lower it and restart when necessary for FBO. On open-shell input, retain alpha/beta and total headings: the summed alpha-plus-beta total differs from the separately labelled mixed-density result.

Join comparisons by chemical atom mapping, not row position. Retain signed values, descriptor identity, basis/ECP, spin and settings. Do not average Mayer, FBO and AIM DI into one index or use a universal coordination cutoff. Preserve program/method attribution from the main distribution's citation guide.
