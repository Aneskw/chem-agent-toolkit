# Transition-state refinement and mode assignment

Read this when the supplied structure is intended to be a transition state. A supplied chemically suitable guess is required; this route does not generate one from separated reactants. Use a separate refinement directory per guess, with `conformer.xyz`. Use the same charge, multiplicity, DFT method and thermochemical convention as the common path.

For a neutral singlet example, write `job.inp`:

```text
! wB97X-D3BJ def2-mTZVPP def2/J RIJCOSX DefGrid3 OptTS Freq
%geom
  Calc_Hess true
end
%freq
  Temp 298.15
  Pressure 1.0
  QuasiRRHO false
  CutOffFreq 35
end
* xyzfile 0 1 conformer.xyz
```

Replace Q M and the XYZ with the declared inputs. Run the full-path ORCA driver from this directory as in SKILL.md. `Calc_Hess true` initializes an exact Hessian before optimization; an arbitrary minimum-search model Hessian is inadequate for a TS search. The final `Freq` evaluates the optimized structure; the initial Hessian alone is not a stationary-point classification.

Inspect geometry convergence and the final vibrational spectrum in `job.out`. Exactly one imaginary internal mode supports a first-order saddle. Inspect its atomic displacement against the intended bond formation, cleavage or transfer, retaining atom correspondence with the supplied guess. A torsion or unrelated rearrangement is not evidence for the intended barrier.

To generate an animation with the utility shipped in ORCA, use the **mode index printed by ORCA** (zero-based). For example, only if the relevant imaginary mode is labeled 6:

```sh
/path/to/orca_pltvib job.out 6
```

This writes `job.out.v006.xyz`, a multi-frame XYZ animation. Open it in a molecular viewer that supports XYZ trajectories, or inspect its coordinate displacements against the supplied bond assignments. Replace 6 with the actual mode number; do not assume the first non-translational mode always has this index. A compatible viewer may also read the ORCA output directly; the [official ORCA manual](https://www.faccts.de/docs/orca/6.1/manual/_static/pdf/orca.pdf), sections 1.3 and “Animation of Vibrational Modes”, describes viewer options and this utility.

If the search converges to a minimum, multiple imaginary modes, or the wrong reaction mode, keep it unresolved and revise the chemically supplied guess or Hessian/mode targeting before repeating. Geometry-search Hessians may appear as `job.001.hess`, `job.002.hess`, etc.; use the **final frequency calculation's** spectrum and `job.hess` for classification and Gcorr. Do not confuse an initial or intermediate Hessian with the final result.

Record imaginary frequency, mode index, affected atoms/bonds and the inspection outcome in the component ledger. One relevant imaginary mode establishes local saddle character; it does not by itself establish connection to the named reactant and product. If that connectivity is required and has not already been supplied independently, obtain a separate reaction-path/endpoint verification before calling the barrier connectivity-confirmed.

After acceptance, return to the common path: use `job.xyz` for all three single points and the final thermochemistry block's G-E(el) for Gcorr. Preserve the TS label when selecting among conformers; do not rank different reaction pathways as though they were conformers of one assigned TS.
