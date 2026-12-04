# Conditional basis input and checkpoint reanalysis

Read only the section needed for the supplied inputs. The common execution environment and result checks are in [SKILL.md](../SKILL.md).

## General or mixed basis input

Use general input when the supplied basis cannot be expressed by one built-in basis name. To express the main water example through `Gen` while preserving its Cartesian d functions, use:

```text
# B3LYP/Gen 6D Opt Freq
```

Keep the title, charge/multiplicity and complete atom list. After the blank line ending the coordinates, append the supplied basis blocks, then a final blank line. This illustrative block reproduces the main water example's basis through general input:

```text
O H 0
6-31G(d)
****

```

This is an input-section excerpt, not an entire job. For mixed assignments, supply a separate block for each set of elements or atom numbers. A center line ends in `0`; each block ends with `****` beginning in column 1. A block may name a supported built-in basis or contain explicit shell/exponent/contraction data. Every atom needs its intended basis. Element symbols apply to all atoms of that element; numeric centers refer to atom order. A named element absent from the molecule causes an input failure unless the documented optional-center syntax is used.

Preserve the pure/Cartesian convention when converting a built-in basis to general input. Built-in `6-31G(d)` uses Cartesian d functions (`6D`), whereas `Gen` defaults to pure d and f functions (`5D` and `7F`), even when its blocks name `6-31G(d)`. The explicit `6D` above preserves the main example's basis. For other supplied bases, choose the appropriate convention rather than applying `6D` universally. Within a job, all d shells must share their convention, as must f and higher shells. See the official [Basis Sets: Pure vs. Cartesian](https://gaussian.com/basissets/) discussion for built-in defaults. `Gen` alone does not read ECPs. If the supplied calculation requires ECPs, use the documented `GenECP`/`Pseudo=Read` input and the supplied potential section; see the official [Gen/GenECP reference](https://gaussian.com/gen/) before adapting that branch. Do not infer ECPs from a basis block alone.

Run the completed input using the same command as the main path and inspect the assigned basis and final frequency results. Using `Gen` in the combined job preserves the same basis for optimization and frequencies.

### Explicit ECP section

For an intentionally selected H/Pd mixed model with `GenECP`, the post-geometry sections can be:

```text
H 0
6-31G(d)
****
Pd 0
LANL2DZ
****

Pd 0
LANL2DZ

```

This is a section-layout example, not a recommended model. Replace all actual element assignments and preserve the selected angular-function convention. The last Pd block is the potential, without a `****` terminator; both orbital basis and ECP are required. A checkpoint-based job changing the basis still needs its new cards, while `ChkBasis` retrieves the saved basis when that is intended.

## Thermochemistry from saved force constants

Use a checkpoint from a completed, assessed frequency calculation. `ReadFC` reuses its force constants and repeats mode/thermochemical analysis; it does not repair a failed optimization or recompute a new electronic potential surface.

Preserve the original checkpoint by copying it in the job directory:

```sh
cp molecule.chk thermo.chk
```

For the main gas-phase water example, save the following as `thermo.gjf`:

```text
%Chk=thermo.chk
%Mem=2GB
# B3LYP/6-31G(d) Freq=(ReadFC,ReadIsotopes) Geom=Check

Water thermochemistry at 300 K

0 1

300.0 1.0 1.0
16
1
1

```

`Geom=Check` reads coordinates from the checkpoint; the title and charge/multiplicity are still supplied. Retain the original model chemistry and any SCRF settings when adapting this example. The additional input is temperature in K, pressure in atmospheres, optional frequency scale factor, then one isotope mass for **every atom in the original molecular order**. Here those atoms are O, H, H. All three first-line values are real numbers. Integer mass numbers select the corresponding exact isotope masses; use `18` for oxygen-18 if that is the requested isotope. Adapt charge/multiplicity and the entire mass list for another molecule.

The basis is read from the saved force constants; do not append general basis blocks to a ReadFC job. If the original calculation requested Raman, do not request Raman again here.

```sh
g16 < thermo.gjf > thermo.log
```

Read the revised frequency/thermochemistry sections in `thermo.log` and retain `thermo.chk` alongside the unchanged `molecule.chk`. Apply the main file's minimum and thermochemical interpretation checks. Record the new conditions and scale factor with the corrected totals. See [Freq: ReadFC, ReadIsotopes and the thermochemical reanalysis example](https://gaussian.com/freq/) for parameter details.
