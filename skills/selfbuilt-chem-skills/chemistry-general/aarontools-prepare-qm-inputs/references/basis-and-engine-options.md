# Basis assignments and conditional CLI options

Read this when a uniform basis is insufficient, constraints are supplied, or additional engine keywords are needed. The syntax here targets AaronTools 1.1.

## Basis and ECP coverage

Repeat `-b` for separate basis assignments and `-ecp` for ECP assignments. Put element symbols before the basis name. This illustrative Pt carbonyl request assigns 6-31G(d) to C/O and LANL2DZ basis plus ECP to Pt:

```sh
makeInput.py Pt-carbonyl.xyz -of gaussian -m B3LYP -q 0 -mult 1 -e -b C O "6-31G(d)" -b Pt LANL2DZ -ecp Pt LANL2DZ -o Pt-carbonyl.com
```

Replace the geometry, state and electronic model with supplied choices. This assignment covers only C, O and Pt: if H or another element is present, assign it too. An ECP does not remove the need for the appropriate valence basis on that element. Check the resulting general-basis/ECP sections and the engine's supported combination.

A plain `-b def2-SVP` applies to all elements. `tm` selects d-block elements; prefixes such as `!Pt` exclude elements. Prefer explicit nonoverlapping element groups when that makes coverage clearer. Each `-b` is a variable-length argument: put the coordinate filename first, and separate assignments with another option. Do not pack several assignments into one `-b`: the CLI takes only the first parsed basis object from each occurrence.

Auxiliary basis syntax is `-b aux JK cc-pVDZ`, with the auxiliary type appropriate to the engine and method. This supplements, rather than replaces, the orbital basis. In SEQCROW auxiliary assignments are available for ORCA, Psi4 and Q-Chem; built-in names select the auxiliary variant (for example ORCA cc-pVTZ with type C becomes cc-pVTZ/C). Use the requested fitting basis and inspect the output; choosing an auxiliary basis does not by itself request every fitting approximation.

For a custom definition, append its file path after its label, for example `-b Pt CustomPt ./basis/pt.gbs`. Supply an actual definition in the selected engine's format; a label alone does not define a new basis. In the 1.1 basis-string parser custom-definition paths cannot contain spaces: stage the definition at a space-free path before invoking the writer. [Basis Set Exchange](https://www.basissetexchange.org/) is an optional acquisition source; select the engine-specific export format. Keep any required custom ECP definition consistent with the valence basis.

In SEQCROW assign different orbital bases by element in the basis panel; multiple orbital bases for the same element are not supported by this workflow. ECPs can be selected separately for Gaussian, ORCA and Q-Chem; for Psi4 include the ECP in the basis definition. SQM's semiempirical methods do not take separate orbital bases.

## Constraints and engine additions

These are **argument excerpts**, to be added to a complete command containing the coordinate file first, explicit settings, engine and fresh output path:

| Requested setting | Argument excerpt |
|---|---|
| Freeze atoms in optimization | `-opt -ca 1,2,3` or `-opt -ca 1-3` |
| Freeze current bond distance | `-opt -cb 1,2` |
| Freeze current angle | `-opt -cang 1,2,3` |
| Freeze current torsion | `-opt -ct 1,2,3,4` |
| Gaussian route keyword/options | `--route SCF XQC` |
| Gaussian checkpoint Link 0 | `--link0 chk molecule.chk` (no leading `%`) |
| ORCA simple input keyword | `--simple TightSCF` |
| ORCA block option | `--block scf maxiter 500` |
| Psi4 global setting | `--setting reference uhf` |
| Q-Chem REM setting | `--rem MAX_SCF_CYCLES 300` |

Constraint indices are **1-based atom order in the coordinate file**; repeat the corresponding option for additional constraints. These options freeze existing coordinates/distances/angles, not arbitrary new target values. Constraints and `-ts` modify optimization only, so include `-opt`. SQM does not support these optimization modes.

Use only the additions supplied for the scientific job or needed to express it in the selected engine. Keep Gaussian route/Link 0, ORCA blocks, Psi4 settings and Q-Chem REM syntax separate. Check keyword semantics in the selected engine manual: the writer can format user-defined text without establishing that the engine accepts it. The CLI's `--help` lists further supported insertion points; avoid reconstructing a whole engine template.
