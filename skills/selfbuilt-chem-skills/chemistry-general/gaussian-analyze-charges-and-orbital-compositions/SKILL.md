---
name: gaussian-analyze-charges-and-orbital-compositions
description: Obtain Hirshfeld/CM5 atomic charges or frontier molecular-orbital compositions with Gaussian 16 from prepared coordinates or a compatible electronic-structure checkpoint.
---

# Atomic charges and frontier-orbital composition with Gaussian 16

Use the built-in population analyses for a defined molecular electronic structure. Choose charges, frontier orbitals, or both as separate steps. Geometry optimization, electronic-method selection and spin-state selection are supplied preparation. Excited-state NTO analysis, external NBO programs and force-field parameterization require other workflows.

## Environment and inputs

Target **Gaussian 16 Rev. C.02, Linux x86_64 AVX2 binary**, on a vendor-listed OS (for example RHEL 8.3). Obtain licensed software through [Gaussian](https://gaussian.com/orders/) or the site's licensed installation. Follow the official [UNIX binary setup](https://gaussian.com/g16/g16bin_install.pdf); check the [platform matrix](https://gaussian.com/g16/g16_plat.pdf) and [support resources](https://gaussian.com/techsupport/). CPU execution is sufficient for these examples.

Use a configured Bash session, with `g16root` pointing to the parent of the installed `g16` directory, the Gaussian profile loaded, and `GAUSS_SCRDIR` pointing to a writable scratch directory with sufficient space. For example, after replacing these site paths:

```bash
export g16root=/opt/gaussian
export GAUSS_SCRDIR=/scratch/user/gaussian
. "$g16root/g16/bsd/g16.profile"
```

Work in a directory holding the inputs and retained outputs; relative checkpoint paths below resolve there.

Required information:

- Prepared atom-ordered geometry, charge, multiplicity, method, basis/ECP and any solvent settings; or a compatible Gaussian checkpoint plus its originating log and model/density provenance.
- Requested charge partitioning and/or number of frontier orbitals per occupied/virtual spin space.
- Explicit density choice. `Density=SCF` means HF density for HF or post-SCF jobs and DFT density for DFT jobs. For a supported correlated method's generalized density, explicitly request `Density=Current` during its calculation. Omitting Density generally uses the SCF density, even for a post-SCF method. Consult [Density](https://gaussian.com/density/) for method-specific availability.
- For checkpoint reuse, evidence that the stored density is the intended one and that the stored MOs are the desired canonical orbitals. A checkpoint whose orbitals were replaced by NTOs, natural, localized or biorthogonal orbitals is not interchangeable with the canonical-MO input here.

Only one density/charge-fitting choice is used in a step. Run separate steps to compare choices; Hirshfeld and CM5 are obtained together by one option.

## Calculate from coordinates

This complete illustrative `charges.gjf` uses neutral singlet water, B3LYP/6-31G(d), and the SCF density. Replace the molecule and scientific settings with the supplied choices; memory is a resource setting, not a scientific requirement. Cartesian distances below are in angstroms.

```text
%Mem=2GB
%Chk=structure.chk
# B3LYP/6-31G(d) Density=SCF Pop=Hirshfeld

Water population analysis

0 1
O  0.000000  0.000000  0.000000
H  0.000000  0.757000  0.586000
H  0.000000 -0.757000  0.586000

```

Retain the blank lines separating route, title and molecule sections and the blank line ending the geometry. Include supplied solvent and custom basis/ECP input when required by the model. Run from the working directory:

```bash
g16 < charges.gjf > charges.log
```

`Pop=Hirshfeld` computes both Hirshfeld and CM5 atomic charges; `Pop=CM5` is a synonym. Save `charges.log` and `structure.chk`. Explicit `%Chk` preserves the checkpoint at completion.

For **frontier orbitals only**, use the same complete coordinate-input structure with `Pop=Orbitals=3` in place of `Pop=Hirshfeld`, a distinct checkpoint name, and run it as `orbitals.gjf` to `orbitals.log`. This requests the highest three occupied and lowest three virtual orbitals available, with both alpha and beta spaces for open shells. Change 3 to the desired count; omitting it defaults to 10. Use the supplied unrestricted method and multiplicity for an unrestricted system; do not carry the water singlet settings into it.

## Reuse a compatible checkpoint

For both analyses of the same result, run the charge calculation above, then save this as `orbitals.gjf`:

```text
%OldChk=structure.chk
%Chk=orbitals.chk
# B3LYP/ChkBasis Geom=AllCheck Guess=(Read,Only) Density=Check Pop=Orbitals=3

```

Then run `g16 < orbitals.gjf > orbitals.log`. Replace B3LYP with the originating method. `%OldChk` copies the source into the new checkpoint, preserving the source. `Geom=AllCheck` retrieves title, geometry, charge and multiplicity: **do not append a title or molecule block**. `ChkBasis` retrieves the original basis, ECPs and pure/Cartesian choices; do not also specify a new basis.

`Guess=(Read,Only)` reads stored orbitals for analysis. `Density=Check` retrieves the stored density without recomputing integrals or SCF (and itself implies Guess=Only and ChkBasis). This is analysis of stored data, not a new calculation at a changed method, geometry, solvent or basis. Keep originating model settings and density identity with the results.

To obtain **charges from an existing checkpoint**, use the same reuse input with `Pop=Hirshfeld`, a distinct output checkpoint such as `charges.chk`, and `charges.gjf/charges.log` filenames. To obtain both from an external checkpoint, run two such files, each copying the same original checkpoint. If its density identity or orbital provenance cannot be established, calculate the intended electronic structure from coordinates instead of relabeling the stored result.

## Read and hand off the results

Confirm normal termination for every requested step and inspect any convergence/error messages. A failed calculation or an initial guess is not evidence of a converged electronic structure. Guess-only analysis itself has no new SCF convergence result; use the originating log to establish convergence. Missing requested tables or truncated output is an incomplete analysis.

**Charges:** locate the Hirshfeld/CM5 results and read the actual column headings. Keep atom index and element with separate Hirshfeld and CM5 charge columns (units of elementary charge); do not mistake spin populations or the ordinary Mulliken charge table for these charges. Compare the charge sum with the supplied molecular charge within print rounding as a transcription/completeness check. Preserve explicit hydrogens and atom mapping when exporting.

**Orbitals:** locate `Atomic contributions to ... molecular orbitals`. Preserve spin label, occupied/virtual label, orbital number, `OE`, and atom/angular-momentum terms. For example, the documented output pattern `Alpha occ 18 OE=-0.690 is O2-p=0.68 Fe1-s=0.21` means orbital energy in atomic units and fractional contributions from the indicated atom's basis functions of that angular momentum. This is an output-format illustration, not a result for the water input.

Identify HOMO and LUMO separately within each printed spin space from the highest occupied and lowest virtual entries. Keep alpha/beta records separate; do not merge them by orbital number. These are MO population contributions, not charge-partitioning values or probabilities. The documented output even includes contributions exceeding one; do not clamp values.

The default `ThreshOrbitals` is **10 percent**: absent terms are not established zeros, and printed contributions need not sum to one. If smaller components matter, rerun the checkpoint analysis with, for example, `Pop=(Orbitals=3,ThreshOrbitals=1)` (a 1-percent print cutoff). Record the cutoff and preserve the printed fractions without renormalizing them.

Deliver the input/log/checkpoint paths, atom mapping, model chemistry, solvent, charge/multiplicity and analyzed-density provenance alongside charge or orbital tables. Record orbital count and cutoff for orbital results. Charge comparisons require the same declared partitioning and density conditions; MO energies/compositions describe the chosen electronic model and do not alone establish excitation energies or reactivity.

For option lookup use the official [Population reference](https://gaussian.com/population/).
