# Natural transition orbitals for selected roots

Use this after the vertical TD calculation to interpret a transition. Saving NTOs replaces canonical orbitals in the destination checkpoint, so keep the original TD checkpoint unchanged and use a separate copy for each root.

Save as `nto-state1.com`, including its final blank line:

```text
%OldChk=vertical.chk
%Chk=nto-state1.chk
%Mem=8GB
# Geom=AllCheck ChkBasis Guess=Only
  Density=(Check,Transition=1) Pop=SaveNTO

```

Run in the directory containing `vertical.chk`:

```bash
g16 < nto-state1.com > nto-state1.log
```

`Transition=1` selects the transition density of computed root 1, not an orbital index. For root n, change the transition number and both destination basenames; always start from the original TD checkpoint. `Geom=AllCheck` supplies all molecular input, so append no title or coordinate section. `Guess=Only` avoids repeating the excited-state calculation and `ChkBasis` reads its basis.

Read the printed NTO analysis in the log and retain `nto-state1.chk` for orbital visualization. Check normal completion and match the root to the original energy/oscillator-strength table. Do not use this modified checkpoint to resume a canonical-orbital calculation.

Occupied transition orbitals describe holes; unoccupied transition orbitals describe electrons. Use the printed coefficients and atom labels to identify their molecular regions. Retain contributing pairs and their reported weights rather than assuming every transition is described by one pair. Hole and electron localization on the same framework supports local excitation; separation suggests charge-transfer character. Describe the observed pattern without inferring a transfer rate or a quantitative transferred charge from it.

For a graphical report, open the per-state NTO checkpoint in a compatible orbital viewer. Gaussian documents saving these orbitals specifically for visualization. Label them as NTO hole/electron orbitals, since the canonical MOs have been replaced. Record orbital identifiers, pair weights and surface isovalue; use consistent isovalues for comparison. Opposite orbital colors encode phase rather than positive and negative charge.

Input specification: [Population: NTO and SaveNTO](https://gaussian.com/population/).
