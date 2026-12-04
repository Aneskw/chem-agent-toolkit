# Transition-state searches and connected minima

Use the geometry-level model from [the main workflow](../SKILL.md), preserving basis/ECP, grid, dispersion, environment and atom correspondence throughout this branch.

## Choose the available starting route

| Available structures | Optimization |
| --- | --- |
| Prepared TS guess | `Opt=(TS,CalcFC) Freq` |
| Matched reactant/product arrangements | `Opt=QST2 Freq` |
| Matched endpoints plus a TS guess | `Opt=QST3 Freq` |

For a direct guess, adapt the ordinary input layout with the TS route and a unique checkpoint. For QST input, every geometry has identical atoms in identical order, including atoms spread among fragments. Formula agreement is insufficient. Do not combine the `TS` optimization option with QST2/QST3.

The following shows the **section structure**, with deliberate placeholders to replace. General basis/ECP cards, if needed, follow the last molecular section only.

```text
%Chk=ts.chk
#p <selected method/basis and settings> Opt=QST3 Freq

Reactant arrangement

<charge> <multiplicity>
<element x y z rows>

Product arrangement

<charge> <multiplicity>
<same atoms and order>

TS guess

<charge> <multiplicity>
<same atoms and order>

```

For QST2 remove the third title/state/geometry section and change the route. Optimize and calculate matching frequencies. Require one imaginary vibrational mode with the intended bond motion; one negative number alone does not identify the step. Do not suppress eigenvalue checks merely to obtain convergence.

## Follow both IRC directions

Preserve the completed TS frequency checkpoint and copy it before path following:

```sh
cp ts.chk ts-irc.chk
```

For an HF/DFT job retaining its saved basis, this is a checkpoint-based layout. Replace the method and any consequential settings with the actual geometry-level protocol:

```text
%Chk=ts-irc.chk
#p B3LYP/ChkBasis Geom=AllCheck
   IRC=(RCFC,MaxPoints=30,StepSize=10,Report=Cartesians)

```

`RCFC` reads the Cartesian force constants from the frequency checkpoint. Use `CalcFC` instead when computing the initial Hessian is required; it still needs a validated TS geometry. Both directions run unless Forward or Reverse is specified. For separate directional runs, copy the original TS checkpoint twice and keep distinct logs/checkpoints.

Forward/reverse identify transition-vector phases, not chemical reactant/product labels. `MaxPoints=30` is an illustrative per-direction limit, not evidence of arriving at a minimum. `StepSize=10` is the documented default; positive values are in 0.01 bohr, negative values in 0.01 amu^(1/2)-bohr. Preserve the sign/units. Use the documented `IRC=Restart` controls if a path stops before reaching an interpretable basin; do not treat a point-limit stop as confirmed connectivity.

## Validate the actual endpoints

Inspect the reaction-path summary and the Cartesian geometries requested by `Report=Cartesians`. Select each side's last successfully followed point, not the TS or a failed trial. Transfer element/coordinate rows with original atom order to two independent minimum optimization/frequency inputs. Check printed units and convert Bohr to angstroms when necessary (about 0.5291772109 angstrom/Bohr).

Optimize each endpoint on the same surface; require minimum character and inspect the resulting bonds against the proposed adjacent states. An IRC endpoint is not automatically a minimum. Report unexpected connections instead of assigning the intended mechanism from input filenames.

Return TS identity, unstable-mode assignment, actual endpoint identities, convergence status and source paths to the energy ledger. This path is an electronic-energy trajectory, not a series of free-energy barriers. Compute any requested higher-level energies only on accepted states.

Official controls: [Opt](https://gaussian.com/opt/) and [IRC](https://gaussian.com/irc/).
