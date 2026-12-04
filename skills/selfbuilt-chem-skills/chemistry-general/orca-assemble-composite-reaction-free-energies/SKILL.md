---
name: orca-assemble-composite-reaction-free-energies
description: Refine prepared molecular minima or transition-state guesses with ORCA and assemble composite DLPNO-CCSD(T), RRHO and CPCM reaction free energies from balanced species ledgers.
---

# Composite reaction free energies with ORCA

Use this workflow for supplied conformers of intermediates, free ligands/fragments and transition-state guesses. It delivers classified stationary points, component energies and balanced relative free energies or barriers. Conformer generation, charge/spin assignment and reaction-state composition are chemical preparation inputs. A single prepared conformer uses the same path as a conformer set.

## Environment and input contract

Use **ORCA 6.1.1**, acquired under the applicable license from the [ORCA Forum](https://orcaforum.kofo.mpg.de/) (registration required) or [FACCTs downloads](https://www.faccts.de/customer/). Follow the [official installation and running instructions](https://www.faccts.de/docs/orca/6.1/manual/_static/pdf/orca.pdf), sections 1.2 and 1.4. Use the distribution for your operating system and its matching MPI runtime if running in parallel. The examples below run the serial driver by full path; no MPI launch wrapper is needed. Choose memory and CPU allocation for the molecule; `%maxcore` is MB **per process**, and actual memory use can exceed it.

Prepare:

| Input | Required meaning |
|---|---|
| One XYZ file per conformer | Atom count, comment line, then element and Cartesian x/y/z in angstroms. Split concatenated ensembles first; retain atom order and identity. |
| Species/conformer IDs, integer charge Q, multiplicity M | XYZ comments do not supply charge or multiplicity. Record separately. |
| Intended class | Minimum, or TS with a chemically suitable supplied saddle-point guess and intended bond changes. |
| Reaction-state ledger | Species and stoichiometric counts in each state, including free ligands/fragments; a common balanced reference and the reactant state for each barrier. |
| Thermochemical convention | 298.15 K, RRHO, declared cutoff and pressure; one convention across all species. |

The method fixes wB97X-D3BJ/def2-mTZVPP geometries and frequencies, RIJCOSX/def2/J, DefGrid3, gas-phase DLPNO-CCSD(T)/def2-TZVPP with TightPNO and def2-TZVPP/C, and a matched DFT CPCM(toluene) electronic-energy difference. Changing solvent, functional, basis or triples treatment changes the method.

## Refine and classify every supplied conformer

Create an isolated directory, for example `species_A/conf_01/refine/`, containing `conformer.xyz` and `job.inp`. Example input for a **neutral singlet minimum** (replace `0 1` with the supplied Q M):

```text
! wB97X-D3BJ def2-mTZVPP def2/J RIJCOSX DefGrid3 Opt Freq
%freq
  Temp 298.15
  Pressure 1.0
  QuasiRRHO false
  CutOffFreq 35
end
* xyzfile 0 1 conformer.xyz
```

Here **35 cm^-1 is an explicit workflow choice from the manual's RRHO example**, not a reported study cutoff. ORCA excludes modes below the cutoff from thermochemistry; it does not raise them to 35 cm^-1. Keep the cutoff and pressure consistent and report them. QuasiRRHO must be false to implement RRHO. The pressure above is 1 atm; these are ideal-gas thermal corrections combined with a continuum electronic correction, without an added 1 M standard-state conversion.

For **TS mode**, read [transition-states.md](references/transition-states.md) now: replace Opt with OptTS and initialize the Hessian as described there. Then rejoin the common energy path after classification.

Run from that job directory, using the real installed executable path:

```sh
/path/to/orca job.inp > job.out 2>&1
```

Windows PowerShell equivalent:

```powershell
& 'C:\Orca_6.1.1\orca.exe' job.inp > job.out 2>&1
```

Do not reuse a directory containing another conformer's wavefunction or basename files. For every run, inspect the SCF convergence, geometry convergence and completed frequency analysis, as well as normal termination. An electronic energy line alone does not establish successful optimization.

Classify from the **full vibrational spectrum**, distinguishing projected translations/rotations from internal vibrations:

- Minimum: zero imaginary vibrational modes.
- First-order saddle: exactly one imaginary vibrational mode, whose displacement matches the intended reaction coordinate; complete the TS reference instructions.
- Other outcomes: retain as unresolved, diagnose the geometry/convergence/mode and refine again. Do not hide imaginary modes with a thermochemical cutoff or a made-up tolerance.

Use the final optimized `job.xyz`, not the input guess or a trajectory frame, for subsequent single points. Keep `job.out`, `job.hess` and the optimized XYZ. Read **G-E(el)** in Eh from the 298.15 K thermochemistry block as **Gcorr**; it already contains the thermal and zero-point contributions. Do not use the total DFT Gibbs energy as Gcorr.

For a conformer set, rank successfully classified conformers of the **same species and stationary-point assignment** by final gas-phase DFT electronic energy and retain the lowest for the profile. This is the explicit ranking convention here; record the ranks, duplicates and excluded/unresolved candidates. Retain the only accepted structure for a single-conformer input. The result covers supplied candidates, not an exhaustive global search or a Boltzmann ensemble.

## Compute the three single points on the retained geometry

Create sibling directories `dlpno/`, `dft_gas/` and `dft_tol/` for each retained conformer. Copy the identical final `refine/job.xyz` into each as `optimized.xyz`; record its checksum or otherwise verify identical coordinates. Each directory contains its own `job.inp` and produces its own `job.out`. Keep Q M unchanged across these calculations. The following neutral-singlet examples are complete single-point inputs; none contains Opt, OptTS or Freq.

**Gas-phase correlated energy**, `dlpno/job.inp`:

```text
! DLPNO-CCSD(T) TightPNO def2-TZVPP def2-TZVPP/C
* xyzfile 0 1 optimized.xyz
```

Use **DLPNO-CCSD(T)** exactly: ORCA uses this keyword for semi-canonical triples, sometimes called (T0) in literature. **DLPNO-CCSD(T1)** is the iterative variant and is a method change. Check SCF and coupled-cluster convergence, and take the completed calculation's **FINAL SINGLE POINT ENERGY** in Eh as EDLPNO.

**Matched vacuum DFT**, `dft_gas/job.inp`:

```text
! wB97X-D3BJ def2-mTZVPP def2/J RIJCOSX DefGrid3
* xyzfile 0 1 optimized.xyz
```

**Matched solution DFT**, `dft_tol/job.inp`:

```text
! wB97X-D3BJ def2-mTZVPP def2/J RIJCOSX DefGrid3 CPCM(toluene)
* xyzfile 0 1 optimized.xyz
```

Run each using the same driver invocation from its own directory. Read the respective converged **FINAL SINGLE POINT ENERGY** values as Egas and Esolv. The pair differs only by CPCM: same optimized coordinates, charge/spin, functional, basis/auxiliary basis and integration settings. Do not optimize in solution when constructing this correction. Use plain CPCM defaults; adding SMD or `cds_cpcm` non-electrostatic terms would change the correction.

For Pd-containing species, verify the basis/ECP output assigns **def2-ECP on Pd** in refinement and all single points. The named def2 basis sets automatically select the matching ECP, but a custom basis override can change that behavior. Verify the functional is WB97X-D3BJ, not WB97X-D3 or another similarly named functional.

## Assemble and hand off the result

Keep a CSV or equivalent table with one row per retained species/conformer:

```text
species_id,conformer_id,Q,M,intended_class,observed_class,
imaginary_frequencies_cm-1,mode_assignment,ranking_E_DFT_Eh,
optimized_xyz,refine_out,hess,dlpno_out,dft_gas_out,dft_tol_out,
T_K,pressure_atm,RRHO_cutoff_cm-1,
EDLPNO_Eh,Gcorr_Eh,Egas_Eh,Esolv_Eh,DeltaGsolv_Eh,Gfinal_Eh,status
```

Record the ORCA version, method settings, ranking convention, candidate coverage and convergence findings alongside the table. Store all energies in hartree until the final difference:

```text
DeltaGsolv = Esolv - Egas
Gfinal = EDLPNO + Gcorr + DeltaGsolv
Gstate(s) = sum_i n(s,i) * Gfinal(i)
DeltaG(s) [kcal/mol] = (Gstate(s) - Gstate(reference)) * 627.5095
DeltaG_dagger [kcal/mol] = (Gstate(TS) - Gstate(reactant_state)) * 627.5095
```

Do not add the DFT electronic energy again. Do not subtract isolated complex energies when the states differ by a free ligand or fragment. For example, if the supplied chemistry defines a balanced ligand-release step, compare `CatLS + L` with `CatL2 + S`, using one computed Gfinal for every species. This symbolic example requires the user's chemical identities to be atom- and charge-balanced; labels alone do not establish balance.

Build a second state table with state ID, species/count pairs, summed composition and charge, total Gstate, common-reference relative energy, and (where applicable) the identified reactant state and local barrier. Check atom and total-charge balance before subtraction. Report profile heights relative to the common reference separately from local activation barriers.

Return the component ledger, balanced state table, accepted XYZ/output paths and unresolved classifications or missing components. An unfinished calculation or unavailable balanced reference yields no defensible numerical energy for that state; retain the gap rather than filling it with another level of theory.

These are computed composite free energies under the recorded thermochemical and solvent conventions. Low-frequency RRHO treatment can affect ranking and barriers. ORCA 6.1 CPCM uses a different surface discretization from pre-6.0 ORCA: this current-interface workflow does not establish identical solvation energies to an ORCA 5.0.4 calculation. Assess any requested 1 M convention or alternative low-frequency treatment explicitly as a separate, consistently applied method change.
