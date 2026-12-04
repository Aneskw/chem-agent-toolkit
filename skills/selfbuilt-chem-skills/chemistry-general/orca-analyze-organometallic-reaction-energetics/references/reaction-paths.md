# Reaction paths and transition states

Use this route for a proposed elementary rearrangement with supplied reactant and product configurations. Both endpoints must have the same atoms in the same order, total charge and multiplicity. Include all atoms of any departing fragment in both endpoint configurations; do not submit an isolated product with atoms deleted. Separate-fragment thermochemistry requires its own balanced species accounting.

## Optimize the endpoints

Save this as `reactant.inp`, with `reactant_start.xyz` in the same directory. The example is for a neutral singlet Zr complex containing light atoms through Kr; replace charge/multiplicity as chemically required.

```text
! TPSSh ZORA Rel1C ZORA-def2-TZVP SARC/J RIJCOSX NoECP TightSCF TightOpt Opt Freq
%basis
  NewGTO Zr "SARC-ZORA-TZVP" end
end
%method
  IntAccX 5,5,5
  GridX 3,3,4
end
%freq
  Temp 298.15
  Pressure 1.0
  ScalFreq 1.0
  QuasiRRHO true
  QRRHORefFreq 100
  CutOffFreq 1.0
end
* xyzfile 0 1 reactant_start.xyz
```

For Hf, replace the NewGTO element Zr with Hf. If both are present, assign both explicitly. Other heavy elements require separately verified compatible orbital bases. SARC/J is the Coulomb-fitting basis; it does not replace the orbital bases. NoECP makes this route all-electron. Do not substitute ordinary def2-TZVP on the metal.

Run `orca reactant.inp > reactant.out`. Make `product.inp` with the same model and its supplied `product_start.xyz`, then run `orca product.inp > product.out`. Confirm both optimizations and frequency checks before proceeding.

Copy the resulting optimized files to `reactant_opt.xyz` and `product_opt.xyz`, preserving atom order. This separates supplied geometries from optimized results and prevents a later job from overwriting an endpoint. The resulting optimized structures, rather than the starting guesses, enter NEB.

Rel1C explicitly retains the one-center relativistic approximation used for ZORA gradients/Hessians. Retain it in every calculation contributing to the energy comparison, including separate frequency or single-point jobs. Energies from full ZORA and one-center ZORA cannot be mixed. The relativistic orbital bases are explicitly requested because current ORCA does not perform the older automatic substitutions.

## Locate the saddle point

Save as `path.inp` in the directory containing the optimized endpoints:

```text
! TPSSh ZORA Rel1C ZORA-def2-TZVP SARC/J RIJCOSX NoECP TightSCF NEB-TS
%basis
  NewGTO Zr "SARC-ZORA-TZVP" end
end
%method
  IntAccX 5,5,5
  GridX 3,3,4
end
%neb
  neb_end_xyzfile "product_opt.xyz"
end
* xyzfile 0 1 reactant_opt.xyz
```

Apply the same Hf and charge/multiplicity replacements used for the endpoints. Run `orca path.inp > path.out`. NEB-TS combines a climbing-image path search with subsequent eigenvector-following transition-state optimization.

Inspect the convergence and path summary in path.out. Use `path_initial_path_trj.xyz` to assess the initial interpolation, `path_MEP_trj.xyz` for the converged path, and `path.interp`/`path.log` for profile and force diagnostics. A successful transition-state optimization writes `path.xyz`; trajectory existence alone does not demonstrate convergence.

Warnings about poorly resolved image angles or intermediate minima require path inspection. For an actual intermediate minimum, optimize that structure and run separate elementary segments on either side. Improve endpoint mapping or path resolution when indicated; do not treat a distorted interpolation as mechanistic evidence.

## Validate and obtain thermochemistry

Make `ts_freq.inp` from the complete endpoint template: replace `TightOpt Opt Freq` with `Freq` and its geometry line with `* xyzfile 0 1 path.xyz`. Keep all model, basis, grid and thermochemistry blocks unchanged. Run:

```text
orca ts_freq.inp > ts_freq.out
```

Inspect the printed vibrational frequencies and normal-mode displacements. To export a mode trajectory with the bundled utility:

```text
orca_pltvib ts_freq.out 6
```

Here 6 is a replaceable mode index: use the index printed for the imaginary mode, not an atom index. The utility produces a file such as `ts_freq.out.v006.xyz`. Inspect its coordinate displacements or animate it in a molecular trajectory viewer. The motion must correspond to the intended bond rearrangement; one negative eigenvalue alone is insufficient.

When endpoint connectivity remains uncertain, perform an IRC check: make a further input from ts_freq.inp, add `IRC` to the keyword line and retain the same method and geometry. ORCA computes a Hessian if needed and writes forward/backward endpoint XYZ files and an `_IRC_Full_trj.xyz` trajectory. Inspect the connections and optimize the IRC endpoints before assigning them to the intended minima.

Use accepted endpoint and TS results with the shared energy-accounting instructions. The NEB profile gives electronic energies; a Gibbs activation barrier comes from the consistent frequency-derived G values, with balanced fragments included.
