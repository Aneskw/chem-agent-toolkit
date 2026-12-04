---
name: gaussian-compare-excited-state-energies
description: Use Gaussian 16 to compare relaxed S0, S1 and T1 electronic energies and calculate singlet-fission energy descriptors, with a conditional state-tracked T2 estimate.
---

# Compare relaxed singlet and triplet energies

Use prepared molecular coordinates and explicit state assignments to obtain gas-phase adiabatic electronic gaps and `2E(T1)-E(S1)`. Add `2E(T1)-E(T2)` only when a selected TD triplet can defensibly represent T2. The recurring difficulty is keeping each energy attached to its own relaxed geometry, electronic state and common S0 reference.

## Environment and inputs

Target **Gaussian 16 Rev. C.02**, using the Linux shared-memory executable. Obtain a licensed installation through [Gaussian](https://gaussian.com/orders/); follow the official [UNIX binary setup](https://gaussian.com/g16/g16bin_install.pdf). Check the [platform list](https://gaussian.com/g16/g16_plat.pdf) for the exact binary/OS/CPU requirements; the x86_64 C.02 binary requires AVX2. Gaussian provides [technical support and maintenance resources](https://gaussian.com/techsupport/). Installation and license access are external preparation.

Required scientific inputs:

- One molecular composition, charge, atom ordering and prepared Cartesian geometry in angstroms. Conformer selection and decisions about counterions or molecular truncation precede this workflow.
- A closed-shell singlet S0 reference, the intended S1 assignment, and the lowest triplet T1 assignment. An open-shell singlet reference needs a different justified treatment.
- A consistent functional, basis, dispersion convention and environment for every state. The supported research-method path here is **B3LYP-D3(BJ)/def2-TZVP in gas phase**, using TD-DFT for S1 and conditional T2, and unrestricted DFT for T1. Changing that model changes the scientific calculation; do not assume equivalent numbers.
- For T2, evidence identifying the second triplet and its character, including neighboring roots. A root number alone is insufficient.

Keep separate `.gjf`, `.log` and `.chk` files for each state in a writable calculation directory. Preserve the full logs and final coordinates, not only the extracted scalar energies.

## Optimize and record the states

Initialize a licensed installation in a Bourne-compatible shell; replace the example paths with site paths. Scratch must exist and have enough writable space. Use the site's scheduler when required.

```sh
export g16root=/opt/gaussian
. "$g16root/g16/bsd/g16.profile"
export GAUSS_SCRDIR=/scratch/user/adiabatic
cd /work/molecule/adiabatic
g16 < s0.gjf > s0.log
```

Create `s0.gjf` using this **input template**. Replace the bracketed coordinate line with all supplied `Element x y z` lines, without XYZ atom-count/comment lines. Replace `0` by the supplied molecular charge. Memory and core counts are example allocations.

```text
%chk=s0.chk
%mem=8GB
%nprocshared=4
#p B3LYP/Def2TZVP EmpiricalDispersion=GD3BJ Opt=Tight Freq Int=UltraFine

S0 gas-phase optimization

0 1
[prepared Cartesian coordinates in angstroms]

```

Retain Gaussian's blank separators and end the coordinate block with a blank line. `Opt=Tight` and `Int=UltraFine` are explicit numerical controls. `Freq` checks the resulting stationary point at the same model; frequency corrections are not part of the electronic gaps below.

After S0 succeeds, use its **final optimized Cartesian coordinates** as the starting coordinates in new inputs for S1 and T1. Copy the final Cartesian orientation associated with the completed optimization, convert atomic numbers to element symbols if needed, and preserve all coordinate precision and atom order. Do not copy the initial orientation or an intermediate optimization step.

Use the same template with these replacements:

| File/checkpoint | Route after `#p` | Charge/multiplicity line |
|---|---|---|
| `s1.gjf` / `s1.chk` | `B3LYP/Def2TZVP EmpiricalDispersion=GD3BJ TD=(Singlets,NStates=6,Root=1) Opt=Tight Freq Int=UltraFine` | supplied charge, `1` |
| `t1.gjf` / `t1.chk` | `UB3LYP/Def2TZVP EmpiricalDispersion=GD3BJ Opt=Tight Freq Int=UltraFine` | same charge, `3` |
| Conditional `t2.gjf` / `t2.chk` | `B3LYP/Def2TZVP EmpiricalDispersion=GD3BJ TD=(Triplets,NStates=6,Root=2) Opt=Tight Freq Int=UltraFine` | same charge, `1` |

Give each input a matching state title. Run the required jobs from the same directory:

```sh
g16 < s1.gjf > s1.log
g16 < t1.gjf > t1.log
```

Six TD states is a replaceable example window, not a scientific requirement. Compute enough neighboring states to support the assignment. `Root` selects the state whose gradient drives optimization; `NStates` controls how many roots are solved. The first singlet root represents S1 only when the supplied assignment and output support it. Do not substitute TDA without declaring a method change.

The T1 calculation is an unrestricted multiplicity-three optimization, **not** a TD excitation on a triplet reference. Conversely, the conditional T2 calculation uses a **closed-shell singlet reference with triplet TD roots**: keep multiplicity one. Gaussian's `TD=Triplets` selector applies only to closed-shell singlet references.

For T2, start at the optimized S0 geometry and inspect a triplet TD calculation with the same model and root window (omit `Opt` and `Freq` for this initial assignment calculation). Then run the T2 optimization above only if root 2 has the intended assignment:

```sh
g16 < t2.gjf > t2.log
```

During S1 and T2 optimization, compare printed state symmetry, excitation ordering and dominant orbital-transition contributions at successive geometries and at the endpoint. A fixed root number does not guarantee unchanged character through crossings. If the intended state changes root, resolve the assignment before continuing with a revised `Root`, using the last interpretable geometry as a new input. Record the change. If ordering/character cannot be reconciled with the promised S1 or T2 label, withhold that gap rather than relabeling a different surface. No automatic diabatic state-tracking algorithm is supplied here.

## Accept the endpoint and read the correct energy

Require SCF/TD convergence, `Optimization completed`, the final force/displacement convergence information and normal job termination. A normally terminated single point does not establish optimized geometry. Inspect the final frequencies: a meaningful imaginary mode prevents treating that endpoint as a minimum; inspect its displacement and resolve the structure before using a minimum-to-minimum gap. Do not erase imaginary modes or impose an arbitrary numerical cutoff. Frequency verification is part of accepting these endpoints, not a conformer search.

Record spin information for the unrestricted triplet (including before/after annihilation when printed) and TD triplet `<S**2>`. A pure triplet has S(S+1)=2. Significant contamination needs scientific reassessment; no universal tolerance is imposed. A value near two does not validate state identity or establish single-reference adequacy.

Read **total electronic energies in hartree at the accepted final geometry**:

| State | Energy record |
|---|---|
| S0 | Final optimized-state `SCF Done: E(RB3LYP)` value |
| T1 | Final optimized-state `SCF Done: E(UB3LYP)` value |
| S1, conditional T2 | `Total Energy, E(TD-HF/TD-KS)` for the selected root at its final optimized geometry |

Match each TD total to the state marked `This state for optimization and/or second-order correction`. In TD jobs, `SCF Done` is the reference-state energy at that geometry, not the excited-state total. The printed `Excited State ... eV` gap is also evaluated at that geometry; it is not the requested adiabatic gap to optimized S0. Do not add an excitation energy to an already printed TD total.

Use the optimization endpoint even if the following frequency calculation prints additional energies. Retain enough surrounding log text or line references to identify the state, geometry and energy together. Do not select the last numerical energy in a file blindly.

## Calculate and deliver the comparison

Let `U0, US, UT1, UT2` denote the accepted state totals in hartree, each at its own relaxed geometry. With `c = 27.211386` eV/hartree:

```text
E(S1)adiab = (US  - U0) * c
E(T1)adiab = (UT1 - U0) * c
E(T2)adiab = (UT2 - U0) * c              # conditional

Delta_ESF = 2*E(T1)adiab - E(S1)adiab
Delta_ET  = 2*E(T1)adiab - E(T2)adiab    # conditional
```

Do not apply `2*UT1-US` directly to absolute totals: the common reference would be missing. Keep full precision through subtraction and round only the reported result. These are electronic gaps, excluding zero-point and thermal corrections. A vibrationally corrected comparison would require consistent, explicitly identified corrections for every state and must be reported separately.

Deliver a short report with:

- Model, Gaussian revision, molecular composition/charge and state assignments.
- A table of state, input/log/checkpoint paths, final geometry, root or multiplicity, total energy in hartree, gap relative to S0 in eV, convergence/frequency status and spin record.
- `Delta_ESF` and, if justified, `Delta_ET`, in eV; attach the state-character evidence supporting any T2 value. Use “unresolved” with the concrete reason for missing values, never zero.
- Precision and model limitations relevant to the comparison; preserve inputs, logs and checkpoints as artifacts.

Negative `Delta_ESF` means two isolated T1 excitations lie below S1 within this model; positive means an endothermic energetic balance. Positive `Delta_ET` means T2 lies below the two-T1 energy; negative means it lies above. Near-zero signs require care with model error and numerical precision.

Treat T2 as provisional when mixed transition character or possible multireference behavior undermines the TD-DFT assignment. The supporting study specifically questioned some such T2 estimates; clean spin alone does not resolve that limitation. Report `Delta_ET` as unresolved when no defensible T2 estimate exists, while retaining valid S1/T1 results. These isolated-molecule descriptors establish neither rates nor yields nor solid-state singlet-fission performance.

For interface lookup, use Gaussian's [Opt](https://gaussian.com/opt/), [TD](https://gaussian.com/td/), [Freq](https://gaussian.com/freq/), [DFT](https://gaussian.com/dft/) and [running](https://gaussian.com/running/) documentation.
