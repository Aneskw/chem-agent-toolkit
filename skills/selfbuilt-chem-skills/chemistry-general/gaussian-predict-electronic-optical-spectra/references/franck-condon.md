# Two-state Franck–Condon spectra

Use this route for harmonic vibronic absorption or emission between a ground state and a selected TD excited state of the same molecule. The default adiabatic-Hessian model uses frequencies at each state's own minimum. Both checkpoints must describe identical atoms in identical order, isotope masses and a consistent method/basis and solvent protocol. Keep atom correspondence through optimization; do not independently reorder the geometries. Gaussian superposes the structures but that does not repair an incorrect atom mapping.

## Generate the two state checkpoints

Starting from the coordinate block used for vertical mode, create `s0.com`: use `%Chk=s0.chk` and the route below, followed by a title, charge/multiplicity, coordinates and terminal blank line. The following is an intentional **route excerpt**, using the main example's replaceable model:

```text
# B3LYP/6-31+G(d,p) Opt Freq=SaveNM SCRF=(CPCM,Solvent=Toluene)
```

Run `g16 < s0.com > s0.log`. Check optimization convergence and the frequency analysis. Frequencies must be calculated at a stationary point of the same method used for optimization; investigate imaginary vibrational modes rather than passing a saddle point into this minimum-based model.

Then save this complete checkpoint-based input as `s1.com`:

```text
%OldChk=s0.chk
%Chk=s1.chk
%Mem=8GB
%NProcShared=4
# B3LYP/6-31+G(d,p) Geom=AllCheck Guess=Read
  TD=(Singlets,NStates=6,Root=1,EqSolv) Opt Freq=SaveNM
  SCRF=(CPCM,Solvent=Toluene)

```

Run `g16 < s1.com > s1.log`. `Geom=AllCheck` supplies the title, charge/multiplicity and geometry from the checkpoint; do not append another molecule section. This makes an independent checkpoint with the optimized excited structure, excited-state force constants and saved normal modes. `SaveNM` means `SaveNormalModes` (also the frequency default); it is explicit to document the handoff.

Replace `Root=1` with the intended excited state and compute enough roots. Inspect the transition character during optimization: a root number alone is not proof of tracking the same electronic state after reordering. Compare the final state character with the intended transition; resolve root switching before accepting its Hessian. Check both optimization and frequency completion and the final vibrational modes. The chosen functional must support the required TD gradients/frequencies; the [TD availability section](https://gaussian.com/td/) lists exceptions.

If optimized geometries are supplied instead, still calculate and save the matching ground- and excited-state frequencies. A geometry-only checkpoint or a vertical TD checkpoint does not contain the required two-state vibrational data. Preserve `s0.chk` and `s1.chk` before spectrum analysis. Do not use NTO-overwritten checkpoints as these inputs.

## Compute absorption

Save as `fc-abs.com`. `s0.chk` remains the ground-state source and the separate filename supplies the excited-state data. The blank line between the control block and filename is required.

```text
%OldChk=s0.chk
%Chk=fc-abs.chk
%Mem=8GB
# B3LYP/ChkBasis Geom=AllCheck Freq=(FC,ReadFC,ReadFCHT)

Transition=Absorption
Initial=Source=Calc Final=Source=Chk
Method=AdiabaticHessian
TimeIndependent
Temperature=Value=298.15
Spectrum=(Lower=-1000.,Upper=8000.,Grain=8.,Broadening=Gaussian,HWHM=135.)
Print=(Spectra=All,Matrix=JK)

s1.chk

```

Run `g16 < fc-abs.com > fc-abs.log` from the directory containing both source checkpoints. `ReadFC` reads the ground-state force constants without recomputing them; `ChkBasis` reads its basis. `ReadFCHT` reads the additional vibronic controls. Quote a checkpoint path containing spaces.

Temperature is in K. Spectrum bounds, grain and Gaussian half-width at half-maximum are in cm^-1; the bounds are relative to the 0–0 transition unless `AbsBounds` is requested. The example width and window are configurable plotting choices. HWHM is half of FWHM. Do not substitute an eV width directly into this input.

## Emission in solution

The equilibrium linear-response optimization in `s1.chk` supplies the geometry and harmonic modes, but its energy alone does not describe emission in the solvent reaction field of the excited state. Complete the following state-specific calculations before the solvated FC job. Keep the method, basis, solvent, charge/multiplicity and tracked root consistent with preparation.

**1. Save the excited-state solvent reaction field.** Save as `s1-ss.com`:

```text
%OldChk=s1.chk
%Chk=s1-ss.chk
%Mem=8GB
%NProcShared=4
# B3LYP/6-31+G(d,p) Geom=AllCheck Guess=Read NoSymm
  TD=(Read,Singlets,NStates=6,Root=1,EqSolv)
  SCRF=(CPCM,Solvent=Toluene,CorrectedLR,NonEquilibrium=Save)

```

Run `g16 < s1-ss.com > s1-ss.log`. This copies the optimized-state checkpoint, retaining its saved frequency data, and adds the state-specific correction and the slow/inertial solvent charges for the next job. Do not optimize again in this step. From the `PCM Corrected Linear-Response - Equilibrium solvation` block, record `Total energy after correction` as **E_exc_SS**, in Hartree. The `Corrected transition energy` printed in the same block is not yet the required emission gap.

**2. Compute the final ground state in that solvent field.** Save as `s0-at-s1.com`:

```text
%OldChk=s1-ss.chk
%Chk=s0-at-s1.chk
%Mem=8GB
%NProcShared=4
# B3LYP/6-31+G(d,p) Geom=AllCheck Guess=Read NoSymm
  SCRF=(CPCM,Solvent=Toluene,NonEquilibrium=Read)

```

Run `g16 < s0-at-s1.com > s0-at-s1.log`. There is deliberately no TD or optimization keyword: this evaluates the ground state at the excited-state geometry with the saved slow solvent response. Record its `SCF Done` energy as **E_gnd_NE**, in Hartree. The separate destination protects `s1-ss.chk` and its excited-state vibrational data.

Calculate the positive emitted-photon electronic gap

`EMISSION_GAP_HARTREE = E_exc_SS - E_gnd_NE`.

Both energies refer to the excited-state geometry, using the solvent fields defined by these two jobs. Use the electronic totals, not Gibbs energies, enthalpies, thermally corrected energies or the optimized-ground-state energy from `s0.log`. This is the state-specific vertical emission energy specified by Gaussian's SCRF example; do not substitute the linear-response excitation energy. A nonpositive gap or missing equilibrium/solvent-read output requires resolving the state or calculation failure before producing a spectrum.

**3. Pass the energy and state-specific checkpoint to FC.** Save the following input template as `fc-em.com`, replacing the single token `EMISSION_GAP_HARTREE` with the calculated numerical value in Hartree. This substitution is required; the token is not Gaussian syntax.

```text
%OldChk=s0.chk
%Chk=fc-em.chk
%Mem=8GB
# B3LYP/ChkBasis Geom=AllCheck Freq=(FC,ReadFC,Emission,ReadFCHT)

Initial=Source=Chk Final=Source=Calc
DataAdd=DeltaE=EMISSION_GAP_HARTREE
Method=AdiabaticHessian
TimeIndependent
Temperature=Value=298.15
Spectrum=(Lower=-8000.,Upper=1000.,Grain=8.,Broadening=Gaussian,HWHM=135.)
Print=(Spectra=All,Matrix=JK)

s1-ss.chk

```

Run `g16 < fc-em.com > fc-em.log`. The current checkpoint still supplies the ground-state frequency data; the separate filename now supplies the **state-specific excited checkpoint**, not the unchanged `s1.chk` and not `s0-at-s1.chk`. Explicit initial/final sources make the emitting initial state excited and the final state ground. `DataAdd=DeltaE` overrides the energy difference otherwise obtained from the checkpoint sources. Keep it in Hartree even though spectrum window/width controls use cm^-1. Do not add a separate zero-point or thermal correction to this electronic-energy input; retain Gaussian's reported 0-0 energy and spectral legend as distinct outputs.

Deliver `s1-ss.log/.chk`, `s0-at-s1.log/.chk`, the two recorded energies and subtraction, and `fc-em.com/.log/.chk` with the original frequency artifacts. The harmonic modes remain those of the equilibrium linear-response minima; the extra solvent calculations supply the documented state-specific emission-energy treatment, not a new state-specific Hessian. The result is a solvated harmonic FC emission prediction, not a fluorescence yield or lifetime. See [SCRF fluorescence Steps 4-6 and concluding band-shape instructions](https://gaussian.com/scrf/) and [Freq ReadFCHT: DataAdd](https://gaussian.com/freq/).

## Read the spectrum and its limits

Extract the `Final Spectrum` block to a text table for plotting, retaining its legend and intensity units; Gaussian's documented absorption example reports energy in cm^-1 and molar absorption coefficient in dm^3 mol^-1 cm^-1. Use the actual output legend for the selected calculation, especially emission and finite temperature. Convert Fortran `D` exponents to `E` only if the plotting reader requires it. Record the reported 0–0 energy; bounds relative to it do not imply that the printed energy axis is zero-centered.

`Print=(Spectra=All,Matrix=JK)` requests class spectra, the Duschinsky matrix J and displacement vector K. Retain those, the transition assignments and any reported convergence/coverage information with the final curve. Restricted vibrational-state sampling and prescreening can truncate intensity: check stability against those settings when omitted bands could change the conclusion. Broadening cannot restore missing transitions or repair a wrong state assignment.

FC assumes a coordinate-independent transition dipole and suits dipole-allowed transitions. A dark electronic transition can give vanishing FC intensity. For intensity borrowing in weakly allowed transitions, the documented HT/FCHT methods require additional transition-property treatment; a nonzero-looking curve cannot be manufactured by normalization. This package's normal vibronic path is FC, with both Hessians explicitly computed. It does not claim anharmonic or ensemble completeness.

Interface reference: [Freq: vibronic options, ReadFCHT controls and examples](https://gaussian.com/freq/).