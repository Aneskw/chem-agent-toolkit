# Energy quantities, references and thermal treatment

Use the calculation contract and accepted structures from [the main workflow](../SKILL.md). Keep unrounded absolute values in hartree until subtraction.

## Choose what is being compared

| Quantity | Read/use |
| --- | --- |
| HF/DFT electronic energy | Final converged `SCF Done` energy in the selected calculation segment |
| Post-SCF electronic energy | The method-specific total, not its HF reference or a correlation correction alone |
| Zero-point corrected energy | `Sum of electronic and zero-point Energies` |
| Same-level harmonic enthalpy/Gibbs energy | Matching `Sum of electronic and thermal Enthalpies/Free Energies` |
| Two-level Gibbs estimate | Higher-level electronic energy plus the frequency job's `Thermal correction to Gibbs Free Energy` |

Thermal corrections already include ZPE; corrected totals already include the frequency job's electronic energy. Never add either contribution twice. A solvent single point provides no new Hessian or thermal correction. In SMD the reported electronic total already contains the non-electrostatic CDS term; do not add its separately printed value again.

For the same accepted geometry/state:

```text
G_composite = E_high + Gcorr_low
H_composite = E_high + Hcorr_low
```

Keep a separately required dispersion or other additive correction in its own ledger column, with a reference convention showing it is not already in the electronic model. Combining a gas-phase correction and a solution electronic energy is an explicit approximation, distinct from solution optimization/frequencies.

## Standard states and low modes

Gaussian harmonic thermochemistry uses ideal-gas expressions. Usual defaults are 298.15 K, 1 atm, most-abundant isotopes and unscaled frequencies; record actual choices. Adding solvent does not automatically apply a 1 M reference. Apply a justified standard-state correction exactly once per species, then propagate its stoichiometry; it need not cancel when molecularity changes.

Low-frequency internal rotations can make harmonic entropy sensitive. A quasiharmonic correction changes the thermal model; do not mix harmonic and corrected G values across states. For an explicitly selected GoodVibes route, use Python >=3.9 and `goodvibes==4.4.0`, with compatible completed frequency outputs and correctly paired optional single points:

```sh
python -m pip install goodvibes==4.4.0
goodvibes R.log TS.log P.log --qs grimme --fs 100 --temp 298.15 --conc 1.0 --spc TZ --check --imag --json thermo.json --output thermo
```

This example uses Grimme entropy, harmonic enthalpy, 1 M and companions such as `R_TZ.log`; replace settings with the chosen protocol. Omit `--spc TZ` for frequency-only inputs. `--qh` additionally selects the enthalpy correction; Truhlar entropy uses `--qs truhlar`. Do not substitute one convention for another implicitly.

Verify every requested SPC was read: a missing/unreadable energy can leave an uncorrected result or a `"!"` sentinel. Require finite `results[].thermo.qh_gibbs_free_energy` and, when requested, finite `sp_energy`, with correct membership and invocation options. The corrected G is a **total**; do not add SPC or another thermal correction again. Entropy fields are hartree/K, while console T.S columns already multiply by temperature. Recompute thermochemistry for each temperature rather than reweighting a fixed G table. See the [versioned API/schema](https://github.com/patonlab/GoodVibes/tree/v4.4.0/goodvibes).

## Build a balanced comparison

Use `Delta X = sum(nu_i * X_i)`, positive coefficients for products/the state of interest and negative coefficients for the explicit reference inventory. Include free ligands, reagents, acids and water where chemically required. Compare atoms, charge and states before subtracting energies. Homodesmotic or other reference reactions need their supplied balanced stoichiometry and requested **enthalpy** or energy convention; do not relabel a Gibbs difference as that quantity.

A local activation barrier is TS minus its specified reactant inventory, not automatically its height relative to a remote plot zero. Independent pathway zeros can conceal offsets between branches. Different conformers of the same species are not separate stoichiometric molecules; retain a justified conformer/counting policy.

Deliver absolute components, resulting totals and relative values with units and source logs/segments. Missing, failed or incompatible values remain unavailable. Mode classification, conformer coverage and proposed connectivity constrain the interpretation beyond arithmetic precision.

Background and field definitions: [Gaussian thermochemistry](https://gaussian.com/thermo/).
