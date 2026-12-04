# Supplied transition-state guesses

Read this only when a prepared geometry is intended to be a first-order saddle point. The minimum route otherwise remains unchanged. Supply charge/multiplicity and the intended reacting atoms/bonds with the guess; use a separate directory and checkpoint for every spin state.

In the main `state-opt.gjf` template, replace the route line with:

```text
#p TPSSTPSS/Def2SVP EmpiricalDispersion=GD3BJ Opt=(TS,CalcFC) Freq Temperature=300.15
```

Replace the water title, charge/multiplicity and coordinates with the supplied TS input. Keep the same Link 0 checkpoint/resource lines and blank-line structure. Run:

```sh
g16 < state-opt.gjf > state-opt.log
```

`TS` selects a saddle-point search rather than minimum optimization. `CalcFC` computes the initial force constants at the requested method, providing an initial Hessian for the TS search. This route assumes a credible supplied guess; it is not an automatic search over possible mechanisms. See [Gaussian Opt](https://gaussian.com/opt/) for the TS and CalcFC definitions.

After optimization and frequency analysis:

- Require a converged stationary point and exactly one imaginary vibrational frequency, represented by a negative value in Gaussian's frequency output.
- Read that mode's atomwise Cartesian displacements, associated with the corresponding `Frequencies --` column. Compare displacement along the mode with the intended bond formation/cleavage or rearrangement. A single imaginary torsion unrelated to the intended reaction does not characterize the desired TS.
- If there are multiple imaginary modes, none, or an inappropriate mode, revise the supplied guess or optimization setup before proceeding. Do not relabel a converged minimum as a TS or accept a failed Hessian/convergence check as a result.

For the accepted TS, retain its `Thermal correction to Gibbs Free Energy` from this frequency calculation and its optimized checkpoint. Return to the main skill's solvent-single-point, XYZ/D4 and assembly steps without changing the geometry. The same `G = E_smd + E_d4 + g_corr` formula applies. Use a balanced reactant reference for an activation energy; comparisons between spin surfaces do not establish spin-crossing kinetics.

Frequency count and mode inspection characterize the local saddle point. They do not by themselves establish which optimized minima are connected to it. If endpoint connectivity is required, it needs a separately specified path-verification calculation rather than an inference from the energy table.