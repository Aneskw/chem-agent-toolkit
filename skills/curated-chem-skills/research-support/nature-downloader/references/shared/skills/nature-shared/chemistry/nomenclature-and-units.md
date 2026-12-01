# Chemistry nomenclature and units

## Entity ledger

Maintain one row per chemical entity or system:

```text
local label | preferred name | formula/composition | structure identifier
stereochemistry/state/phase | batch/sample | source anchor | notes
```

Use verified identifiers only. Preserve author labels when renaming would break schemes, spectra,
tables, or raw-data paths.

## Names and structures

- Prefer unambiguous systematic or accepted names; define abbreviations once.
- Preserve stereochemistry, regiochemistry, isotopic labeling, charge, oxidation state, phase,
  polymorph, solvation/hydration, molecular-weight distribution, and composition ranges.
- Do not derive a CAS Registry Number, InChIKey, SMILES, formula, or exact mass from memory when the
  structure is ambiguous; calculate with a verified tool or mark it unresolved.
- Distinguish a molecular structure from a proposed binding mode, surface motif, average structure,
  repeat unit, or schematic.

## Quantities and units

- Use SI units and accepted field conventions consistently; define non-SI units and basis.
- Put a space between number and unit; keep symbols and capitalization exact.
- State concentration basis, standard state, dry/wet basis, temperature/pressure reference, and
  normalization denominator when interpretation depends on them.
- Keep amount fraction, mass fraction, volume fraction, molarity, molality, activity, loading,
  coverage, current density, specific/areal/volumetric capacity, and mass activity distinct.
- Report uncertainty and significant figures consistent with measurement capability.

## Equations

- Define every symbol and unit at first use.
- Check dimensional consistency and log/exponential arguments.
- State fitting range, weighting, constraints, fixed parameters, and goodness-of-fit evidence.
- Preserve editable equations in office or manuscript deliverables when possible.
