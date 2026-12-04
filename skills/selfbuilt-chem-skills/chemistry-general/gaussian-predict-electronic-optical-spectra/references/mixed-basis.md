# Mixed basis and ECP input for optical calculations

Use the selected TD functional, state count, spin/reference and solvent-response controls from [the main workflow](../SKILL.md). Ground-state optimization and the excited-state single point can use different bases only when the scientific protocol explicitly requires that combination.

With `GenECP`, put supplied orbital-basis blocks after the coordinate blank line, followed by a blank-separated ECP section. For example, a declared H/C/N/Rh model can supply:

```text
H C N 0
6-311+G(2d,p)
****
Rh 0
SDD
****

Rh 0
SDD

```

These are illustrative section assignments, not a model prescription. Replace elements and both basis/potential assignments; omit absent elements and supply every actual center. `Gen` alone is for a general basis without ECPs. Preserve the selected pure/Cartesian angular convention: `Gen` defaults to 5D/7F and does not necessarily reproduce a built-in Pople basis's Cartesian d functions.

For a copied checkpoint with `Geom=AllCheck`, omit title, charge and coordinates but retain **new** basis/ECP blocks if changing the basis. With `ChkBasis`, reuse the saved basis instead. Verify the echoed assignments and final electronic state, and do not impose an incompatible checkpoint guess across a basis change.

Official formats: [Gen](https://gaussian.com/gen/) and [ECP](https://gaussian.com/pseudo/).
