---
name: gaussian-predict-electronic-optical-spectra
description: Use Gaussian 16 to calculate vertical electronic transitions, interpret selected transitions with NTOs,
  and predict two-state Franck–Condon absorption or emission structure.
---

# Molecular electronic and vibronic spectra with Gaussian

## Choose the calculation

Use **vertical mode** for excitation energies and oscillator strengths at a supplied geometry. Add [NTO analysis](references/nto.md) when a transition needs orbital interpretation. Use [Franck–Condon analysis](references/franck-condon.md) when vibrational progression matters; this route includes both state optimizations and frequency calculations. A vertical stick list alone does not predict a complete experimental band shape.

## Environment and inputs

Target **Gaussian 16 Rev. C.02 on supported Linux x86_64 AVX2 hardware**, using the licensed UNIX binary installation. Obtain Gaussian through [official ordering](https://gaussian.com/orders/) and follow the [UNIX binary instructions](https://gaussian.com/g16/g16bin_install.pdf). Check the [platform and library list](https://gaussian.com/g16/g16_plat.pdf) against the installed binary. [Technical support](https://gaussian.com/techsupport/) provides installation and maintenance contacts. The commands below use Bash on the calculation host, not Windows PowerShell.

Use the site's Gaussian environment, or initialize an existing installation:

```bash
export g16root=/opt/gaussian
export GAUSS_SCRDIR=/scratch/your-user/optical-job
. "$g16root/g16/bsd/g16.profile"
```

Replace both paths; `g16root` is the parent of `g16`. Scratch must already exist and be writable with adequate space. Work in a dedicated directory; relative checkpoint paths resolve there. Resource directives must fit the site's allocation.

Supply Cartesian coordinates in angstroms, charge, multiplicity, method/basis, solvent model and solvent, number of roots, and transitions of interest. Molecular composition, conformer selection and the choice of electronic-structure model are external scientific preparation. Vertical absorption normally uses an optimized ground-state geometry. Vibronic mode performs the required additional optimization/frequency work rather than inferring it from that geometry.

The examples use neutral singlet formaldehyde, B3LYP/6-31+G(d,p), toluene, six singlet roots, 8 GB and four cores as **replaceable illustrative values**. They are not a validated model for an arbitrary chromophore. For a closed-shell singlet, `Singlets` is the default; use `Triplets` only when those transitions are requested. These switches are ignored for other reference multiplicities. Set the reference charge/multiplicity correctly rather than using a spin switch to change it.

## Vertical transitions

Save as `vertical.com`, preserving blank lines:

```text
%Chk=vertical.chk
%Mem=8GB
%NProcShared=4
# B3LYP/6-31+G(d,p) TD=(Singlets,NStates=6,Root=1,NonEqSolv)
  SCRF=(CPCM,Solvent=Toluene)

Vertical transitions at the supplied geometry

0 1
C  0.000000  0.000000  0.000000
O  0.000000  0.000000  1.210000
H  0.000000  0.940000 -0.580000
H  0.000000 -0.940000 -0.580000

```

Run on the configured host:

```bash
g16 < vertical.com > vertical.log
```

`NStates` controls how many states are solved; `Root` identifies the state of interest for state-specific properties or optimization, and does not restrict the output to one root. Increase the solved-state count if the requested spectral window is not covered. Retain `vertical.chk` for NTO processing.

For ordinary vertical PCM TD calculations, non-equilibrium solvent response is the default; it is made explicit here. Excited-state optimization instead defaults to equilibrium response. Requesting excited-state density can also change the default, so do not casually add `Density=Current` to a vertical job.

For a **corrected-linear-response energy of a selected root**, run a separate calculation with the same geometry/method, the desired `Root`, and `SCRF=(CPCM,Solvent=Toluene,CorrectedLR)`. Keep `TD=NonEqSolv` for vertical absorption. Read the separate `PCM Corrected Linear-Response - Non-equilibrium solvation` block and its `Corrected transition energy` in eV. Do not relabel every `Excited State` line as corrected: those lines describe the ordinary TD roots. Repeat the selected-root calculation if corrected energies are needed for several transitions. Gaussian also documents an external-iteration state-specific solvent method; it is a different calculation, not an alias for `CorrectedLR`.

## Read and deliver results

Check normal termination and SCF/TD convergence before using the results. In `Excitation energies and oscillator strengths`, each `Excited State` line reports the root, spin/symmetry, energy in eV, wavelength in nm, dimensionless `f` and spin expectation. Save a table with those fields and distinguish corrected energies where computed. A printed zero oscillator strength can be a dark transition or rounded small value; it is not by itself a failed job. A missing state because the calculation did not converge is not a dark state.

Report the geometry provenance, method/basis, solvent response, number of computed states and selected root alongside the table. Configuration coefficients are not automatically orbital population percentages. Use NTOs for a compact hole/electron interpretation.

Deliver logs and checkpoints with the table. If producing a broadened plot from the stick list, retain the original energies and strengths and label the kernel, width and energy axis. Any normalization or energy shift must be reported. Such a plot is a chosen visualization; absolute measured absorbance, vibronic structure, solvent ensembles and calibration do not follow from arbitrary broadening. For resolved vibrational structure, follow the linked two-state route and report its own spectrum settings and intensity conventions.

Keyword references: [TD](https://gaussian.com/td/), [SCRF](https://gaussian.com/scrf/).
## ECD, mixed bases and conformer series

For ECD, retain each state's signed rotatory strengths and their printed length/velocity gauge separately, alongside eV, nm, oscillator strength and orbital contributions. Do not infer ECD sign from the nonnegative absorption oscillator strength, average the gauges or convert configuration coefficients into populations. Preserve conformer/root correspondence and use a common justified method across the series.

A finite oligomer's supplied connectivity, end groups and conformation define the model; increasing state count does not account for missing conformers or infinite-chain effects. Choose the method/basis and solvent for that model rather than substituting a different paper's example.

For Gen/GenECP input, read [mixed-basis layout](references/mixed-basis.md). It changes input sections, not the meanings of vertical absorption, selected-root NTOs or the separately linked two-state vibronic calculation. The latter branches need only be read when their outputs are requested.

For a quantitative Gaussian-band UV curve from oscillator strengths, read [UV broadening](references/uv-broadening.md). Its wavenumber width convention and amplitude normalization matter; it is not a calibrated ECD broadening recipe.
