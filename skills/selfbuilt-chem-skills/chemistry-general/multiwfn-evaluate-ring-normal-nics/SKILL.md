---
name: multiwfn-evaluate-ring-normal-nics
description: Generate Gaussian NICS scans normal to selected molecular rings with Multiwfn, export isotropic and
  ring-normal profiles, and compare symmetric above/below-ring values.
---

# Ring-normal NICS profiles

Use Multiwfn's fitted-plane scan generator to place Bq probes, run Gaussian NMR shielding calculations, and export NICS along the same line. Fitted normals handle nonplanar rings without assuming that global Cartesian Z is perpendicular to each ring.

## Environment and inputs

Use **Multiwfn 2026.11.29** and licensed **Gaussian 16 Rev. C.02** on a supported Linux platform. Obtain Multiwfn binaries and the matching manual from the [official download page](http://sobereva.com/multiwfn/download.html). Unpack and follow manual section 2.1 for executable permissions, `Multiwfnpath`, PATH and stack settings. The full Linux binary requires its documented graphics libraries; the noGUI binary supports text export without plotting.

Obtain Gaussian through [Gaussian orders](https://gaussian.com/orders/). Use its [support/installation entrypoint](https://gaussian.com/techsupport/), [UNIX binary installation instructions](https://gaussian.com/g16/g16bin_install.pdf), [platform requirements](https://gaussian.com/g16/g16_plat.pdf) and [runtime setup](https://gaussian.com/running/). Configure `g16root`, writable `GAUSS_SCRDIR`, and source the vendor `g16.profile` before running `g16`.

| Input | Contract |
|---|---|
| Optimized structure | XYZ coordinates in Angstrom, or another Multiwfn-supported structure file; preserve atom order. Optimization and molecular composition selection are external preparation. |
| Ring selection | 1-based indices in that file, specifying the atoms intended to define the plane and geometric center. Use at least three noncollinear atoms. |
| Electronic model | Charge, multiplicity, functional, basis and any solvent settings selected for the scientific question. |
| Gaussian NMR template | Ordinary single-point NMR input with the coordinate section replaced by the literal line `[geometry]`. Retain charge/multiplicity and required basis sections. |

Use one working directory per ring: generation overwrites `NICS_1D.gjf` in the current directory. Results comprise that input, its Gaussian log, and separate text profiles for the requested components.

## Prepare the template

Adapt the distributed `examples/NICS_scan/template_NMR.gjf`, or save this complete illustrative neutral-singlet template as `template_NMR.gjf` for elements covered by the displayed basis:

```text
%mem=4GB
%nprocshared=4
#p B3LYP/6-31G(d) NMR=GIAO nosymm

Ring NICS scan

0 1
[geometry]

```

Resources, charge, multiplicity and basis are replaceable example values. Keep `NMR=GIAO` for this workflow and `nosymm` to prevent automatic reorientation relative to the fitted normal. Use a single route line as shown. Do not add optimization keywords: this task evaluates fixed-geometry shielding.

For the study's B3LYP/pcSseg-2 model, use `B3LYP/Gen` and append supplied, verified Gaussian-format pcSseg-2 definitions after the blank line following `[geometry]`. Include every real element, with element selectors ending in `0`, each block ending in `****`, and a blank line terminating the basis section. Bq probes are shielding sites, not extra chemical atoms to assign an orbital basis. Follow Gaussian's [Gen specification](https://gaussian.com/gen/) and the supplied basis's pure/Cartesian shell conventions. Acquiring and verifying these basis data is necessary external preparation; this package supplies no coefficients.

## Generate and calculate one ring

Example: atoms `1-6`, endpoints at -2 and +2 Angstrom, and 41 points. Replace the indices with the actual ring selection. This gives 0.1 Angstrom spacing and includes exactly +/-1 Angstrom; the default point count need not do so.

Start from the ring directory:

```bash
Multiwfn molecule.xyz
```

Respond interactively:

| Prompt/action | Response |
|---|---|
| Main function | `25` |
| NICS-1D scan | `13` |
| Define endpoints by fitted plane | `2` |
| Plane atom indices | `1-6` |
| Ring center | Enter for the selected atoms' geometric center |
| Distance below plane | `2` |
| Distance above plane | `2` |
| Number of points | `41` |
| Generate Gaussian input | `1` |
| Template | Absolute path to `template_NMR.gjf` |

Follow the displayed prompts: the 2026.11.29 implementation asks **below, then above**. Both distances are positive magnitudes in Angstrom. Record the printed center and unit normal. That normal defines which side is positive; its sign is not a chemically unique "up" direction.

The generated input contains the original real atoms followed by 41 Bq sites. The generator also adds connectivity input; retain this section, including when a custom basis follows it. Inspect the generated file for unchanged real geometry, intended electronic state/basis, and probes on the expected normal through the ring center.

Keep Multiwfn open at its generate/load menu. In another initialized Bash shell in the same directory:

```bash
g16 < NICS_1D.gjf > NICS_1D.log
```

If computing elsewhere, transfer the input and any required basis files there, then return the full log. Require normal Gaussian termination and shielding tensors for all probes before loading; a partial log is not a completed profile.

In the waiting Multiwfn session choose `2` and supply the log's absolute path. After a restart, reload the same original structure and repeat the identical ring, center, endpoint and point-count choices before choosing `2`. The log does not restore this scan state.

## Export both result modes

In the post-processing menu:

1. Choose `-1`, then `4` ("Along the scanning line") for the normal component, also the default.
2. Choose `3` and export to `ring-normal.txt`.
3. Choose `-1`, then `0` ("Isotropy"), then `3` and export to `ring-isotropic.txt`.
4. With the full GUI build, option `1` plots the selected component and option `2` saves `NICS_1D.pdf`. Rename the PDF before saving another component.

Exports contain six whitespace-separated columns, without a header:

```text
point_index  x_A  y_A  z_A  signed_distance_A  NICS_ppm
```

For the fitted-plane route, column 5 is signed distance from the chosen center (-2 through +2 here), despite the export's generic screen description calling it distance from the starting point. Direct Cartesian-endpoint mode measures from the first endpoint instead. Use the fitted-plane route for these centered comparisons. Avoid post-processing `-2` (scaling) and `-3` (axis inversion) for these exports.

Multiwfn already negates Gaussian shielding: **do not negate exports again**. Isotropic NICS is minus one-third of the shielding tensor trace; normal NICS is minus its projection onto the unit ring normal. Cartesian `ZZ` (component `3`) differs unless global Z is the ring normal. Label results `NICS_normal`, or define the local-Z convention explicitly when calling them `NICSzz`.

## Paired values and interpretation

For each component independently, extract rows at signed distances -1 and +1 Angstrom:

```text
paired_NICS(1) = [NICS(+1 Angstrom) + NICS(-1 Angstrom)] / 2
```

In the unmodified example these are rows 11 and 31; identify values by column 5 for other grids. Preserve both individual values alongside their mean, which conceals above/below asymmetry. For another distance, choose endpoints and point count to sample it exactly; do not silently substitute a nearby point.

Deliver profiles and a per-ring table with component, distances, individual values, paired mean (ppm), atom indices, center/normal, structure identity, method/basis and Gaussian revision. Retain input/log as calculation provenance. The study averages isotropic and normal +/-1 Angstrom values separately at GIAO-B3LYP/pcSseg-2 on its optimized structures. Record the fitted-plane definition as an adaptation; without the study's explicit ring-plane definitions and verified basis data, do not claim exact numerical reproduction.

Negative NICS indicates shielding compatible with an aromatic magnetic response. Interpret it in molecular context: isotropic and normal components are distinct, and local NICS alone is not a complete aromaticity assignment. If Multiwfn reports no shielding tensor, inspect Gaussian completion and the NMR route. If probe count/order or geometry differs from the defined scan, correct the handoff before interpreting values.

For an explicitly supplied shielding tensor and a tilted or nonplanar ring normal, read [tensor projection](references/tensor-projection.md). Keep tensor axes and the ring-normal vector in the same coordinate frame; the laboratory zz component is not automatically the ring-normal component.

For numerical menu paths in a conditional reference, confirm its documented Multiwfn build or select the named analysis in the installed interface. A menu number alone is not a stable analysis identifier across development builds.
