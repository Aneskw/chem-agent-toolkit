# Activation-strain bookkeeping

Read this when relaxed-fragment reference energies accompany the common sobEDA calculation. It implements the supplied study's activation-strain equations for a catalyst/substrate pair and their direct sum over additional fragments. It requires the same fragment definitions and states throughout.

## Assemble the energy ledger

External preparation must supply relaxed fragment geometries and their converged **vacuum electronic** reference energies. For a barrier interpretation it must also supply a validated TS geometry. Use one DFT functional, basis/ECP definition, integration grid and dispersion convention for the complex, deformed fragments and relaxed references. Do not combine the study's solution-phase single-point Gibbs energies with vacuum sobEDA components.

For the direct equations below, use **iCP=0** in the common run. This makes each deformed fragment's energy an own-basis single point, directly comparable with its isolated relaxed reference.

1. Run sobEDA on the supplied complex/TS geometry. Read E_complex from the final-state E_tot in result.txt (or the converged SCF Done in final.out), and E_i_def from each fragment's E_tot. These are Hartree values; they include the dispersion convention selected in the template.
2. Associate each E_i_def with its fragment's original atom-index list, charge and absolute multiplicity. The generated fragmentN.gjf gives its extracted coordinates at the complex geometry. Do not optimize those coordinates before using E_i_def.
3. Read each supplied E_i_rel electronic reference energy and its calculation settings. References must describe the same atoms, charge and physical electronic state at their isolated relaxed geometry. A negative signed multiplicity in fragment.txt is a spin-flip convention for combining orbitals, not a negative multiplicity for reference calculations.
4. If a reference energy is absent or incompatible, the required reference calculation must be completed before claiming activation strain. Retain the valid fixed-geometry decomposition in the meantime.

If preparing a missing reference job, use the separately supplied relaxed geometry with the same method/basis/grid/dispersion and its isolated charge/positive multiplicity in a normal Gaussian single-point input. It has actual coordinates instead of [geometry] and does not need ExtraLinks=L608 or the trailing decomposition control line. Run from its own reference directory, for example:

```bash
g16 < fragment1-relaxed.gjf > fragment1-relaxed.out
```

Use its converged SCF Done electronic energy, not a thermal or solvent-corrected total. If a geometry still needs relaxation, that optimization is explicit external preparation; an arbitrary single point cannot serve as a relaxed reference.

## Calculate and interpret

For each fragment i, with all source energies in Hartree:

```text
E_dist_i = E_i_def - E_i_rel
E_dist   = sum_i(E_dist_i)
E_int    = E_complex - sum_i(E_i_def)
DeltaE   = E_dist + E_int
         = E_complex - sum_i(E_i_rel)
```

Multiply differences by 627.51 to match the script's kcal/mol convention; retain unrounded values until reporting. Check both expressions for DeltaE and compare E_int to the common run. A discrepancy beyond output rounding requires resolving method, geometry, state or basis mismatches.

For catalyst/substrate, report catalyst distortion and substrate distortion separately before their sum. For a validated TS, DeltaE is the electronic activation energy relative to **separated relaxed fragments**; for another complex geometry it is the relative electronic energy of that geometry. It is not a barrier relative to a preassociated intermediate unless a matching reference change is explicitly calculated. Negative distortion merits checking state and reference consistency rather than silently clipping it.

### If counterpoise was selected

Do not subtract an own-basis relaxed energy from an iCP=1 ghost-basis fragment energy and call the difference geometrical distortion. Preserve the iCP=1 decomposition as E_int_CP. For activation strain, additionally run the common workflow with iCP=0 in a separate directory on the same geometry and physical state, providing E_int_0 and the own-basis E_i_def used above.

Report E_dist + E_int_0 as the direct electronic energy difference to relaxed fragments. If also reporting E_dist + E_int_CP, label it a **counterpoise-corrected assembled energy** and list the correction E_int_CP - E_int_0 separately. These equalities require matching converged complex electronic states across the two runs; resolve state changes before combining results.

## Handoff

Deliver an energy ledger containing fragment identity, E_i_def, E_i_rel (Hartree), individual/total distortion, interaction components and assembled DeltaE (kcal/mol), with source output paths and basis convention. For a series of geometries retain the same electronic states, fragments and energy conventions. Gibbs/thermal and solvent terms require independent calculations and remain separately identified.
