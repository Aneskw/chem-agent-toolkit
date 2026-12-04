# Input layout, model choices and checkpoint transfer

Read only the sections needed for the selected route. Execution, acceptance and reporting are in [the main workflow](../SKILL.md).

## A complete geometry/frequency layout

This water deck illustrates ordinary Cartesian input, not a recommended model for every reaction. Replace geometry, charge/multiplicity, model, title and resource allocation together. Coordinates are angstroms. Preserve blank separators and the final blank line.

```text
%Chk=state.chk
%Mem=4GB
%NProcShared=4
#p B3LYP/6-31G(d) Opt Freq Temperature=298.15 Pressure=1.0

Illustrative minimum

0 1
O 0.000000 0.000000 0.000000
H 0.758602 0.000000 0.504284
H -0.758602 0.000000 0.504284

```

For standard single-frame XYZ, transfer only element/coordinate rows, omitting count/comment lines. Assign charge and multiplicity independently. Use the intended state, isotope masses and atom order. `%Chk` and coordinate include paths resolve relative to the job directory; keep any included files available there. Do not strip two lines from a file already containing only coordinates.

## General basis and ECP sections

For `Gen`, place orbital-basis blocks after the geometry's blank line. Each center list ends in `0`; each basis block ends with `****`. `GenECP` additionally reads a separate potential section. The following is a section example for an explicitly chosen H/C/P/Pd model; remove absent elements and replace assignments for the actual system:

```text
H C P 0
6-31G(d)
****
Pd 0
LANL2DZ
****

Pd 0
LANL2DZ

```

The second Pd block is the ECP; the first is its orbital basis. `Gen` alone does not read potentials. An all-electron model omits the ECP section. Include every actual center and preserve the assigned potential; do not assign an unsupported metal the light-atom basis merely to make a deck parse.

Preserve angular functions when translating input: built-in 6-31G(d) uses Cartesian d functions, whereas `Gen` defaults to 5D/7F. Specify 6D, 5D, 7F or 10F as required by the scientific protocol, consistently across related jobs. A generic example's convention is not universal. Inspect the echoed basis/ECP and function counts. See [Gen](https://gaussian.com/gen/), [ECP](https://gaussian.com/pseudo/) and [basis conventions](https://gaussian.com/basissets/).

## Change the model without retyping a verified geometry

Preserve the geometry/frequency checkpoint:

```sh
cp state.chk state-sp.chk
```

A complete illustrative built-in-basis solution single point is:

```text
%Chk=state-sp.chk
%Mem=4GB
%NProcShared=4
#p B3LYP/6-311+G(d,p) Geom=AllCheck SCRF=(SMD,Solvent=Toluene)

```

`Geom=AllCheck` reads title, charge/multiplicity and geometry, so append none of those sections. New Gen/GenECP cards still follow the route blank line when using those keywords. `ChkBasis` instead reads a saved basis when retaining it. `Geom=Check` reads geometry only and still requires title and charge/multiplicity. Do not force an incompatible `Guess=Read` across a changed basis; confirm the state obtained in the new SCF.

There is no `Opt` or `Freq` in this single point. It supplies a new electronic energy, not a new geometry, Hessian or thermal correction. Confirm the checkpoint and model before interpreting the final energy.

## Preserve consequential settings

- Gas-phase optimization followed by a solvent single point differs from solution optimization. Include the same SCRF specification in optimization, frequencies and IRC when those stages share a solution surface.
- PCM/IEFPCM, CPCM and SMD are different choices. Use an explicit solvent identifier; custom dielectric/cavity data require the corresponding `Read` input. A solvent's experimental name alone is not a complete input specification.
- Preserve dispersion damping and fitted parameters. wB97XD already includes its dispersion model; do not append another correction automatically. A separately evaluated dispersion term belongs in the energy ledger exactly once.
- Use the same grid/convergence settings for related states. If an SCF stability check changes the wavefunction, reassess geometry/frequencies on that solution before reusing earlier thermal data.

For custom solvent data or additional route input, consult [SCRF](https://gaussian.com/scrf/). This guide supplies layout and handoff rules; a missing scientific model must not be filled by borrowing an unrelated example.
