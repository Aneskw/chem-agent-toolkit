# Monomer-dimer thermochemistry

Use this route for a supplied monomer structure and chemically assigned dimer structure. It compares the stationary species in `2 M -> D`; it does not search association pathways or supply a kinetic barrier.

Check that the dimer has twice the monomer's elemental composition and charge. Assign each spin multiplicity independently: it is not obtained by doubling the monomer multiplicity. Binding geometry and conformer selection are supplied scientific preparation.

## Optimize and calculate frequencies

Save the following as `monomer.inp` beside `monomer_start.xyz`:

```text
! TPSSh def2-TZVP def2/J RIJCOSX TightSCF TightOpt Opt Freq
%freq
  Temp 298.15
  Pressure 1.0
  ScalFreq 1.0
  QuasiRRHO true
  QRRHORefFreq 100
  CutOffFreq 1.0
end
* xyzfile 0 1 monomer_start.xyz
```

The neutral singlet assignment is illustrative. Replace it with the supplied monomer charge/multiplicity. Run:

```text
orca monomer.inp > monomer.out
```

Make `dimer.inp` with the identical computational and thermochemistry settings, change the geometry filename to `dimer_start.xyz`, and set the dimer's assigned charge/multiplicity. Run `orca dimer.inp > dimer.out`.

Ordinary def2-TZVP invokes its matching def2-ECP on applicable heavy elements, including Zr/Hf; def2/J supplies the Coulomb-fitting auxiliary basis. Do not add ZORA or copy NoECP/SARC assignments from the reaction-path route. RIJCOSX is explicit here and is the ORCA 6.1 hybrid-DFT default. These comparisons must use the same model for both species.

Accept each structure only after convergence and minimum-mode checks described in SKILL.md. Retain monomer.xyz/dimer.xyz as optimized structures and their .hess files with the outputs. Low-frequency intermolecular modes can materially influence association entropy; inspect them and retain the declared thermochemistry convention.

## Compare the species

Read the final E, H and G from the accepted monomer and dimer outputs at the same temperature and pressure. Compute:

```text
delta E = E(D) - 2 E(M)
delta H = H(D) - 2 H(M)
delta G = G(D) - 2 G(M)
```

Convert Eh differences to kcal/mol using the shared conversion. Report these per mole of dimers formed. For two different supplied monomers, the same accounting becomes X(D)-X(M1)-X(M2); calculate both monomer species.

A favorable electronic association energy can coexist with unfavorable Gibbs association energy because the separate species have different entropic contributions. A negative delta G indicates favorable association under the specified gas-phase standard-state model. It does not establish the solution equilibrium population, experimental yield or association rate. Report the supplied conformers and spin assignments so the scope of the comparison is clear.
