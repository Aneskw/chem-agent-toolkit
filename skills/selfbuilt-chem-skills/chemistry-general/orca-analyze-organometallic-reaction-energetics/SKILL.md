---
name: orca-analyze-organometallic-reaction-energetics
description: Use ORCA to compare organometallic reaction energies and thermochemistry, or locate transition states between supplied molecular endpoints, including Zr/Hf rearrangements and monomer-dimer comparisons.
---

# Organometallic reaction energetics with ORCA

Turn supplied molecular structures into validated stationary-point energies and balanced reaction comparisons. Choose the route before preparing inputs:

| Need | Read | Computational model |
|---|---|---|
| Rearrangement pathway and activation barrier | [Reaction paths](references/reaction-paths.md) | TPSSh/ZORA, light-atom ZORA-def2-TZVP and metal SARC-ZORA-TZVP |
| Dimerization energy and thermochemistry | [Dimerization](references/dimerization.md) | TPSSh/def2-TZVP with its applicable def2-ECP |

These routes share optimization, frequency analysis and energy accounting. Keep each comparison within one model.

## Environment and starting inputs

Use **ORCA 6.1.1**. Obtain the matching platform package through the [official download routes](https://www.faccts.de/orca-6-1-1/) and follow [official installation instructions](https://www.faccts.de/docs/orca/6.1/tutorials/first_steps/install.html). Downloads require an account and acceptance of the license; academic and commercial routes differ. ORCA provides Linux, macOS and Windows packages. The examples use serial execution. Parallel execution additionally requires the MPI runtime specified by the downloaded package; launch the ORCA driver directly, never through a manually constructed mpirun command.

Supply structures with assigned chemical identities, charges and spin multiplicities, plus a balanced reaction and chosen conformers. Mechanism proposals and missing geometries are external preparation. Use one XYZ structure per input: atom count, comment, then exactly that many element/x/y/z rows in angstroms. Extract individual blocks from a concatenated XYZ without changing coordinates, labels or atom order; retain the original separately. The charge and multiplicity come from the chemical assignment, not the XYZ comment.

Use separate writable calculation directories and unique job basenames. Place referenced XYZ files in the job's working directory. Example names, neutral singlet assignments and temperatures below are replaceable; consistent methods, atom mapping and balanced species accounting are requirements.

## Shared calculation and result handling

Each linked route supplies a complete input template. Optimize every species used as a minimum and calculate frequencies at the optimized structure. Run, for example:

```text
orca monomer.inp > monomer.out
```

On PowerShell, an explicit executable path takes the form `& 'C:\Orca_6.1.1\orca.exe' monomer.inp > monomer.out`; replace the path with the actual installation. Run from the calculation directory, not the installation directory.

Keep these file roles connected:

| File | Use |
|---|---|
| job.inp / supplied .xyz | Requested model and original coordinates |
| job.out | SCF and geometry convergence, electronic energy, frequencies and thermochemistry |
| job.xyz | Optimized coordinates; input to subsequent calculations |
| job.hess | Hessian and modes; retain with the output |
| job.interp and NEB trajectories | Reaction-path diagnostics; see the path reference |

Require SCF and geometry convergence. `ORCA TERMINATED NORMALLY` alone does not establish a converged geometry. A minimum should have no genuine imaginary vibrational mode after translational/rotational modes are excluded. Investigate small negative modes by inspecting their motion and convergence; do not discard them through a universal frequency threshold. A transition state needs one imaginary mode corresponding to the intended transformation.

The examples explicitly use 298.15 K, 1 atm, unscaled frequencies and Quasi-RRHO with a 100 cm^-1 reference frequency and 1 cm^-1 cutoff. Apply the same convention to every species. Thermochemistry is based on ideal-gas statistical mechanics with the stated low-frequency entropy treatment. It does not supply solution standard-state or solvation corrections.

Record for each accepted species: structure identity, charge/multiplicity, model, convergence, imaginary-mode count, electronic energy E, total enthalpy H and final Gibbs energy G. In the output, use `FINAL SINGLE POINT ENERGY`, `Total Enthalpy` and `Final Gibbs free energy`, respectively; check their printed units and select the intended temperature block. H and G already include electronic energy: do not add E again.

For each quantity X, calculate:

```text
delta X = sum(products' stoichiometric coefficients * X)
        - sum(reactants' stoichiometric coefficients * X)
```

For a barrier, compare the transition state with its corresponding reactant state, including any separate species needed to balance both sides. Multiply differences in Eh by 627.509608 to obtain kcal/mol. Include released or consumed molecules explicitly; comparing structures of different elemental composition directly is invalid.

Report delta E, delta H and delta G separately, with temperature, pressure, units and reference state. Negative reaction delta G favors products under the stated model and standard-state convention; it does not establish a reaction rate, experimental yield or unique mechanism. A failed path search supplies no validated barrier and does not prove that the reaction is impossible.

For interface details beyond the templates, use the [ORCA 6.1 manual](https://www.faccts.de/docs/orca/6.1/manual/).
