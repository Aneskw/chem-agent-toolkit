---
name: gaussian-nbo-analyze-natural-bonding
description: Use Gaussian with external NBO7 to extract natural charges, orbital occupancies, Wiberg or Mayer-Mulliken
  bond indices, and eligible second-order donor-acceptor interactions from prepared molecular geometries.
---

# Natural populations, bond indices and donor–acceptor interactions

Use a single-point electronic-structure calculation to obtain a consistent set of bonding descriptors. Select the common path for natural populations, NBO occupancies and NAO-basis Wiberg indices. Add the Mayer control below when that index is requested. Interpret second-order interaction energies only for a density with an appropriate effective one-electron Hamiltonian, such as HF or Kohn–Sham DFT.

## Environment and inputs

Target **NBO 7.0.10 with Gaussian 16 Rev. C.02**, using Gaussian's external NBO7 interface. The command example uses a configured UNIX/Linux installation. Obtain licensed software through the [NBO site and order link](https://nbo6.chem.wisc.edu/) and [Gaussian orders](https://gaussian.com/orders/). Follow [Gaussian installation/support](https://gaussian.com/techsupport/) and the host-interface instructions supplied with the licensed NBO distribution. Both the NBO executable and its Gaussian interface script must be configured; a working `g16` alone does not establish that NBO7 is installed. See the [NBO7 manual, A.2](https://nbo6.chem.wisc.edu/nboman.pdf) for distribution details and [Running Gaussian](https://gaussian.com/running/) for the execution environment and scratch-directory setup.

Required scientific inputs are a prepared geometry, charge, multiplicity, and deliberately selected method/basis (plus solvent, ECP or other model data when needed). Geometry optimization, conformer selection and choosing the composition/electronic state are external preparation. Keep an atom-number mapping to the input coordinate order. When starting from XYZ, transfer the element/Cartesian-coordinate rows, omitting the atom-count and comment lines; coordinates in the example are in angstroms.

For HF or DFT the common path also yields the default second-order table. For MP2/CASSCF or other correlated densities, natural population analysis may remain meaningful while orbital energies and second-order energies are unavailable: do not manufacture them or silently replace that density with an SCF density. Gaussian's `Density` keyword controls which density is analyzed; record it whenever departing from the default.

## Run the common calculation

Save the following complete illustrative input as `bonding.gjf` in a dedicated job directory. The water-dimer coordinates and RHF/4-31G model are a small manual-based example, not a required production model. Replace the coordinates, title, charge/multiplicity and method/basis with the supplied scientific inputs; adjust memory, CPU count and checkpoint name to the installation. Preserve the blank line after the geometry and after the NBO keylist.

```text
%chk=bonding.chk
%mem=2GB
%nprocshared=2
#p RHF/4-31G Pop=NBO7Read

Water dimer bonding analysis

0 1
O   0.699995  -1.217080   0.000000
H   1.280646  -1.217080  -0.759460
H   1.280646  -1.217080   0.759460
O  -0.740005   1.277073   0.000000
H  -1.664288   1.032867   0.000000
H  -0.262005   0.449153   0.000000

 $NBO BNDIDX $END

```

`Pop=NBO7Read` requests full analysis and reads the NBO keylist from the input stream. Plain `Pop=NBO`/`NBORead` selects Gaussian's legacy built-in version, so it is not a substitute. Do not use `Pop=NPA7` for this combined task: it requests only the NPA phase.

From the job directory, after loading the site's configured Gaussian/NBO environment, run:

```sh
g16 < bonding.gjf > bonding.log
```

The log contains the analysis; `%chk` names the checkpoint in this directory. Retain the input and log together with the atom map. On a batch system use the site's submission wrapper around this same calculation. Check that the log reports the intended Gaussian revision and NBO7 release, the requested NBO controls, a converged electronic calculation, completed NBO analysis and normal Gaussian termination. An external-program/script error or missing NBO7 banner requires repairing the configured interface before interpreting the job.

### Select additional output

- **Mayer–Mulliken indices:** replace the keylist with ` $NBO BNDIDX MULORB $END`. `MULORB` also prints gross Mulliken populations; retain natural charges from the NPA table separately. Label these indices explicitly as Mayer–Mulliken rather than Wiberg.
- **Weak donor–acceptor interactions:** the default E(2) print threshold is 0.5 kcal/mol. If the question requires a lower reporting threshold, use, for example, ` $NBO BNDIDX E2PERT=0.1 $END` and record that chosen threshold. This changes table reporting, not the electronic calculation. Combine `MULORB` and `E2PERT` in the same keylist when both are needed.
- **Open-shell states:** use the supplied multiplicity and appropriate electronic method. Keep alpha/beta NBO tables and interaction channels identified separately; do not apply closed-shell occupancy expectations to individual spin orbitals. The manual describes spin-averaged `MSPNBO` for hosts lacking separate spin densities; do not enable it silently because it changes the analysis representation.

## Extract and interpret the result

Read complete tables from the matching job step, including continuation blocks of wide matrices. Atom numbers are host atom numbers; orbital numbers are NBO indices and can change between structures. Match comparisons by atom mapping and orbital character, not by NBO serial number alone.

| Log table | Extract | Meaning |
|---|---|---|
| `Summary of Natural Population Analysis` | Atom number/element, natural charge, core/valence/Rydberg/total populations | Charges in units of elementary charge; populations in electrons. These are NPA assignments, not formal oxidation states or Mulliken charges. |
| Main NBO table and `NATURAL BOND ORBITALS (Summary)` | NBO number, type, atom labels, occupancy; energy if available | Preserve BD/BD*, LP, CR and RY labels; bonding versus antibonding character matters. |
| `Wiberg bond index matrix in the NAO basis` | Off-diagonal atom-pair entries | Dimensionless Wiberg indices. Do not substitute the adjacent Natural Binding Index or per-atom totals. Wiberg indices are positive and do not distinguish net bonding from antibonding. |
| Mayer–Mulliken bond-order output, when requested | Atom-pair entries and exact printed heading | A different index definition; keep a separate field from Wiberg. |
| `SECOND ORDER PERTURBATION THEORY ANALYSIS OF FOCK MATRIX IN NBO BASIS` | Donor/acceptor labels, spin if applicable, E(2), energy gap and Fock coupling | E(2) in kcal/mol; gap and coupling in atomic units. Copy the actual table threshold. |

E(2) estimates delocalization stabilization using donor occupancy, squared coupling and the donor–acceptor energy gap. It is not a measured bond strength, binding energy or additive decomposition of the total molecular energy. A small energy gap can make a perturbative estimate large; inspect the gap and occupancies before treating a large entry as persuasive evidence. An absent row may simply fall below the printing threshold. An absent whole table for a correlated density can be the expected Hamiltonian limitation, rather than absence of interactions. Distinguish either situation from an incomplete or failed calculation.

Use natural-charge totals against the declared molecular charge as a transcription check, allowing printed rounding. Assess the reported Lewis/non-Lewis occupancies when interpreting the localized description; do not force an integer bond picture from a numerical index. Compare structures with a consistent electronic model, density selection and reporting threshold, preserving correspondence of atoms and orbital character. Do not equate these `BNDIDX` indices with NRT natural bond orders, which require a different analysis.

Deliver the input/log paths, version and model record, atom map, per-atom charges, selected orbital occupancies, requested pair indices and eligible donor–acceptor rows. A compact handoff can use `charges.csv`, `bond-indices.csv` and `interactions.csv`, with units and index definition in column names and spin in its own column. Include the log table/section for each extraction and state whether interaction coverage is threshold-limited, unavailable for the chosen density, or incomplete because of a job failure. Do not fill unavailable energies with zeros.
## Population-only requests

When only natural charges/populations are required, use `Pop=NPA7 Density=Current` instead of `Pop=NBO7Read`; omit the `$NBO` keylist for that population-only route. `Pop=Full` and legacy built-in NBO are not equivalent. Preserve the intended analyzed density for post-SCF methods.

Read Natural Charge separately from Core/Valence/Rydberg/Total populations. For ECP calculations, NBO's printed core/total accounting can already include effective-core electrons; do not add them again or compare totals only with explicitly treated valence electrons. Preserve spin labels, shell-summed values and the structure-specific atom mapping. Cartesian p components depend on orientation; they are not rotation-invariant comparison quantities.

Missing NBO7 headers, linear-dependence bypasses or nonphysical populations require inspection of host/interface and density preparation. Do not force an override or substitute Mulliken charges simply to populate the requested table.
