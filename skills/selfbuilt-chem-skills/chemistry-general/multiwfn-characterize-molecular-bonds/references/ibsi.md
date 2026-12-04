# Intrinsic bond strength index (IBSI)

Use main function `9`, subfunction `10`. Read manual §3.11.9, pp. 133–134, and §4.9.6, pp. 614–616, for the available formulations. IBSI divides the distance-scaled pair-gradient integral by a corresponding H2 reference:

`IBSI(A,B) = [Int(dg_pair(A,B)) / d(A,B)^2] / reference`.

The reported normalized index is dimensionless. It is a formulation-dependent descriptor with empirical relationships to strength, not a bond dissociation energy.

## Choose and calculate explicitly

1. Load the original wavefunction and enter `9`, `10`.
2. Use option `2`, **Set type of IGM**, to choose the desired formulation by its displayed name. For a molecular-density analysis, choose **IGMH**. For promolecular analysis choose **IGMpro** (called IGM in the tutorial), or choose **mIGM** when that formulation is requested. Wavefunction input defaults to IGMH; geometry-only input defaults to IGMpro. Explicit selection prevents input-format changes from silently changing the descriptor. Geometry-only IGMpro/mIGM are possible, but they do not use the supplied molecular electron distribution.
3. If restricting calculation to a local region via option `3`, include **both endpoints** of every requested pair. Only pairs within the selected fragment are evaluated. Leave the whole-system selection when there is no need to restrict it.
4. Inspect/record the formulation-specific reference under option `4`. Normally retain the matching built-in reference. Do not transfer a reference number between formulations. Use the calibration route below when a same-level IGMH reference is required.
5. Check option `5`, the distance printing threshold. The default prints only pairs separated by less than **3.5 Å**. Increase it when the requested pair falls outside that range; filtering does not imply zero interaction.
6. Choose the action displayed as **Start calculation**. The matching manual gives `0` in §3.11.9 but `1` in §4.9.6; inspect the actual menu and do not feed a fixed unattended sequence based on either passage.
7. Choose integration quality by its displayed label: medium is documented as generally quantitative for IGMpro; use at least **high quality** for accurate IGMH or mIGM. Record the choice. If a comparison depends on small differences, refine to a higher offered quality and report sensitivity.
8. Save the printed atom-pair rows containing indices/elements, `Dist`, `Int(dg_pair)`, and `IBSI`. Distances are in Å in the documented output. Extract the requested pairs; preserve the formulation, normalization, region selection, grid and distance filter with these rows.

A normal reusable example is: original `molecule.fchk` → `9` → `10` → explicitly select IGMH → retain its built-in H2 reference → include the target pair in the calculation region → check the distance filter → displayed Start action → high-quality grid → save the requested pair row. Replace the filename and pair identities; formulation and numerical choices follow the question, not the example molecule.

## Same-level IGMH normalization when needed

The built-in references use H2 at experimental distance **0.74144 Å**; the built-in IGMH reference uses a `B3LYP/6-311G**` wavefunction. It is an explicit normalization choice, not automatic same-level calibration for every input.

For stricter same-level normalization, obtain an H2 wavefunction at the intended electronic-structure level and reference geometry as external wavefunction preparation. Keep it separate from the molecular input. Load H2, choose `9` / `10`, explicitly select IGMH, set the reference to `1.0`, and calculate with the intended integration quality. The resulting H–H IBSI is the reference value to enter under option `4` in a **new session loaded with the original molecular wavefunction**. This is the distance-scaled integral; do not substitute the unscaled `Int(dg_pair)`. Record the H2 method, basis, distance, grid and obtained reference. Use that same normalization for the series being compared.

## Meaning and missing output

IGMpro, IGMH and mIGM construct atomic-density gradients differently and can give very different indices. The original IBSI paper's gradient-based-partition IGM (**IGMGBP**) is not implemented by this Multiwfn interface. Do not label a Multiwfn result as IGMGBP or use a calibration from that formulation unchanged.

For missing requested rows, check the selected region, distance threshold, and completion of the integration before interpreting absence. An incomplete run provides no index. Compare IBSI only with its formulation and reference attached. A numerical grid refinement does not establish an energy calibration or make values from different formulations interchangeable.