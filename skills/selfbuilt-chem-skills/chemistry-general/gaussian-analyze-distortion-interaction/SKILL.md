---
name: gaussian-analyze-distortion-interaction
description: Use Gaussian 16 to compare supplied two-fragment transition states through frozen-fragment electronic
  deformation and interaction energies, with explicit fragment mappings and isolated references.
---

# Frozen-fragment deformation and interaction energies

Use this workflow for prepared transition-state (TS) geometries and two chemically defined fragments. It yields a decomposition relative to supplied isolated-fragment references. Competing TSs use the same workflow. Geometry optimization, TS characterization, conformer coverage, and selection of electronic states and reference structures are external scientific preparation; obtain missing choices before evaluating energies. The result is an electronic energy comparison, not a Gibbs activation barrier or an orbital energy decomposition.

## Gaussian environment

Target **Gaussian 16 Rev. C.02**, using the UNIX command-line interface on a supported platform. Obtain licensed software through [Gaussian orders](https://gaussian.com/orders/), follow the official [UNIX binary installation instructions](https://gaussian.com/g16/g16bin_install.pdf), and check the [platform matrix](https://gaussian.com/g16/g16_plat.pdf) for the chosen binary's CPU, OS and library requirements. For example, the C.02 Linux x86_64 binary requires AVX2. Installation and site access must already be available; [technical support and maintenance](https://gaussian.com/techsupport/) provide setup assistance.

In a Bourne-compatible shell, use the site's actual installation parent and an existing writable scratch directory with adequate space:

```sh
export g16root=/site/gaussian
. "$g16root/g16/bsd/g16.profile"
export GAUSS_SCRDIR=/scratch/user/gaussian
cd /work/ts-decomposition
```

`g16root` is the directory **above** `g16`. Commands below run in the analysis directory; relative inputs, logs and named checkpoints belong there. Resource allocations must fit the machine or scheduler allocation. No network parallelism or GPU is required by this workflow.

## Prepare a consistent model and mapping

Supply these before making jobs:

| Input | Required meaning |
| --- | --- |
| Complete geometry for each TS | Cartesian element/x/y/z rows in angstrom, all atoms including hydrogens; retain the original atom order and a persistent TS identifier. |
| Fragment mapping | Two disjoint lists of 1-based coordinate-row indices whose union is every atom. Indices count atoms, excluding XYZ headers. Map corresponding chemical atoms consistently across competing TSs. |
| Electronic states | Integer charge and positive multiplicity for each complete TS and each isolated fragment. Fragment charges sum to the total charge. Multiplicities require a supplied physical state/coupling choice; do not add them arithmetically. |
| Two reference geometries | Prepared isolated-fragment structures with the same atoms, charges and multiplicities as their corresponding frozen fragments. Record their preparation and conformer/state identities. Use common references across TSs for a direct comparison. |
| Calculation convention | Functional, basis/ECP if applicable, dispersion, numerical settings and solvent/cavity policy shared by all jobs. Record any explicit overrides and the Gaussian revision in the ledger. |

For the nickel/enyne application, F1 is the neutral nickel catalyst and F2 is the protonated enyne. Do not infer fragment multiplicities or reference geometries from these labels. For a new application, the supplied chemically justified partition replaces those identities.

The following worked model illustrates the shared own-basis workflow; replace it consistently when the supplied scientific protocol specifies another method, basis or environment:

```text
PBE1PBE/Def2TZVP EmpiricalDispersion=GD3BJ SCRF=(PCM,Solvent=Ethanol)
```

`PBE1PBE` is Gaussian's PBE0 keyword; `GD3BJ` supplies D3(BJ). `PCM` selects IEFPCM. Set ethanol explicitly: omitted solvent defaults to water. All complete, frozen and reference calculations use this same route and cavity construction policy. The normal path uses independently constructed PCM cavities for each system, with Gaussian defaults and no extra PCM input. If the declared scientific convention needs explicit cavity settings, apply and record that convention consistently before calculating. Different fragment and complex cavities mean that the resulting interaction term includes the associated continuum-solvent energy difference.

For each TS, copy its coordinate rows into three molecule blocks: the complete structure, F1-only rows, and F2-only rows. For the fragments, preserve the exact coordinate numbers and their selected order; retain a `fragment_row -> original_TS_row` table. Do not relax the extracted fragments, add capping atoms, retain the other fragment as ghost atoms, or substitute a different protonation state. Such changes define different energy partitions. If starting from XYZ, remove the atom-count and comment lines before inserting coordinates into Gaussian input.

## Make and run the energy jobs

For example, label two supplied TSs `R` and `S`. These are replaceable identifiers, not assumptions about stereochemistry. Prepare this job set:

| Input basename | Molecule coordinates |
| --- | --- |
| `R_full`, `S_full` | Corresponding complete TS |
| `R_F1_frozen`, `S_F1_frozen` | F1 extracted from that TS |
| `R_F2_frozen`, `S_F2_frozen` | F2 extracted from that TS |
| `F1_ref`, `F2_ref` | Common isolated references |

This gives three TS-specific jobs plus two reference jobs per decomposition; common reference energies can be reused when their geometry, state and complete calculation convention match.

Create a separate `.gjf` for each row. This is an **input template**: replace the bracketed fields with the appropriate supplied charge, multiplicity and every Cartesian atom row. The `8GB` and `4` resource values are examples; change them to the site's allocation. Give every job a unique checkpoint name.

```text
%chk=R_full.chk
%mem=8GB
%nprocshared=4
#p SP PBE1PBE/Def2TZVP EmpiricalDispersion=GD3BJ
   SCRF=(PCM,Solvent=Ethanol)

R complete TS electronic energy

[charge] [multiplicity]
[element] [x] [y] [z]
[remaining atom rows]

```

Keep blank lines between route, title, molecule specification, and after the final atom. `SP` requests a single-point energy: no `Opt`, frequency calculation, counterpoise correction or NBO/NEDA analysis belongs in this decomposition. Use the supplied reference coordinates unchanged in their own SP jobs too.

Run the eight prepared inputs from the analysis directory:

```sh
for job in R_full R_F1_frozen R_F2_frozen S_full S_F1_frozen S_F2_frozen F1_ref F2_ref
do
  g16 < "$job.gjf" > "$job.log"
done
```

This shell loop only submits the calculations; it does not certify success. Inspect each log separately. Require successful SCF convergence and `Normal termination of Gaussian`, and confirm the route, charge/multiplicity and atom identities correspond to that job. An SCF failure or abnormal termination leaves the decomposition incomplete; repair the affected calculation without changing frozen geometry or mixing conventions. Reaching convergence does not itself establish that the chosen electronic state is chemically appropriate.

Read the converged DFT energy after `SCF Done: ... = ... A.U.` in the intended SP job. Store energies in hartree, retaining all printed digits. For this standard PCM DFT route, use the reported solution energy without adding a separate solvation or dispersion term. Do not substitute thermochemical sums, zero-point corrections or energies from an earlier optimization step. A linked/multistep log needs an explicit job-section association, not merely the last matching number in the file.

## Calculate and report the comparison

Keep an `energies.csv` with one row per job: `job_id,role,ts_id,input_path,log_path,charge,multiplicity,energy_hartree`. Retain the calculation convention, original geometries and atom maps alongside it. Reference rows can have an empty `ts_id`. These are local bookkeeping fields, not a Gaussian input format.

For each TS X, define:

```text
D1(X) = E(F1 frozen in X) - E(F1 reference)
D2(X) = E(F2 frozen in X) - E(F2 reference)
D(X)  = D1(X) + D2(X)
I(X)  = E(X complete) - E(F1 frozen in X) - E(F2 frozen in X)
T(X)  = D(X) + I(X)
      = E(X complete) - E(F1 reference) - E(F2 reference)
```

Compute differences in hartree first; multiply by approximately `627.5095` for kcal/mol. Verify the two expressions for `T(X)` agree to the retained numerical precision. A mismatch identifies bookkeeping, sign or reference errors.

State subtraction direction, for example **S minus R**. Report `D1`, `D2`, total deformation `D`, interaction `I`, and total `T` for each TS, then their S-minus-R differences. With common references, verify `T(S)-T(R) = E(S complete)-E(R complete)`. With different references, this cancellation fails: report the reference contribution explicitly before attributing a difference to the TS structures.

Positive S-minus-R deformation means S costs more to deform; negative S-minus-R interaction means S has a more favorable interaction contribution under the declared partition and solvent convention. The sum decides the net electronic preference among the supplied TSs. Negative absolute deformation calls for checking reference/state choices; it must not be forced positive. A negative interaction term is stabilizing relative to the separated frozen fragments, not an independent measurement of a particular bond or orbital interaction.

Deliver the input/log files, mappings, raw energy ledger and decomposition table with units and sign convention. Describe conclusions as conditional on the supplied states, conformers, partition and references. Do not interpret these terms as solution Gibbs barriers or claim coverage of unsupplied competing TSs. The arithmetic identity checks the ledger; it does not establish numerical convergence of the method or completeness of the chemical models.

## General basis/ECP variants

For a supplied B3LYP or other mixed-basis model, substitute the selected route and full orbital-basis/ECP cards in every complete, frozen and reference job. General basis center blocks end with `****`; the potential section is separate and is not supplied by the orbital-basis block alone. Preserve angular conventions and the intended element assignments after extracting fragments; fragment decks should contain their actual elements only. These parameter changes use the same mapping, energy extraction and algebra above.

The worked route uses each fragment's own basis and no ghost atoms. A complex-basis/counterpoise convention is a different partition and must be established explicitly; do not mix it with own-basis distortion energies. See [Gen/GenECP input](https://gaussian.com/gen/) for the section format.
