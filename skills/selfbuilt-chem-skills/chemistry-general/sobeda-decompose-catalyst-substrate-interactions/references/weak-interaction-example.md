# Fragment interaction energies with sobEDA

Use the same decomposition workflow for two or more chemically justified fragments, including open-shell fragments. Choose **decomposition** for vacuum electronic interaction components at the supplied geometry. Choose **activation strain** when matching relaxed-fragment electronic energies are also supplied; follow [activation-strain bookkeeping](activation-strain.md) after the common run. Geometry optimization and reference-state selection are external preparation. A TS must already be identified to interpret the assembled quantity as an electronic activation energy.

## Environment

Use Linux/Bash with sobEDA.sh updated **2026-Aug-26** from the author's [tutorial archive](http://sobereva.com/soft/sobEDA_tutorial.zip) (tutorial updated 2026-Oct-27), **Gaussian 16 C.02**, and **Multiwfn 2026.11.29**. The archive's top-level script is the entrypoint; example directories contain their own settings. Check the downloaded script's header and retain the version with the results.

Obtain licensed Gaussian through [Gaussian](https://gaussian.com/) and use its [UNIX setup instructions](https://gaussian.com/running/) and [platform list](https://gaussian.com/g16/g16_plat.pdf). Initialize the site-provided g16.profile, provide writable GAUSS_SCRDIR, and make g16, formchk and unfchk available in PATH.

Download the Linux noGUI binary from the [official Multiwfn download page](http://sobereva.com/multiwfn/download.html); select the dated 2026.11.29 distribution and its manual. Follow manual section 2.1.2: executable permission, PATH, Multiwfnpath pointing to its distribution/settings.ini, OMP_STACKSIZE=1000M and an unlimited stack. noGUI suffices here. Have dos2unix, bc and normal GNU text utilities available. Software installation and licensed access are prerequisites.

## Prepare one calculation directory

Run from a dedicated directory containing the script and these three files. Generated files use fixed names and overwrite earlier runs.

| File | Required content |
|---|---|
| system.xyz | Standard XYZ: atom count, comment, then element and X Y Z in angstroms. Preserve this order throughout fragment assignment. |
| fragment.txt | Fragment count, then two lines per fragment: net charge and signed multiplicity; comma/range list of 1-based atom indices. |
| template.gjf | Gaussian single-point template with whole-system charge/multiplicity, literal [geometry], supported DFT level and Link 608 control line. |

Each atom belongs to exactly one fragment and their union is the entire system. Fragment charges must sum to the whole-system charge. Assign electronic states on chemical grounds; neither fragment membership nor spin state can be recovered from a decomposition plot.

Negative multiplicity flips that fragment's alpha/beta orbitals when building the promolecule; its absolute value is the isolated fragment's multiplicity. Ensure the summed alpha and beta electron counts match the whole system. For example, opposing doublets use 2 and -2 to construct an overall singlet; do not add signed multiplicities as if they were electron counts. The script makes the combined calculation unrestricted when a fragment is open-shell.

### Complete example

The archive's HOH-NH3/system.xyz supplies the following water/ammonia geometry. These coordinates, basis, charges and resource values are example choices, replaceable together with a justified fragment definition.

```text
7
water-ammonia
O -0.03836200  1.54613400  0.00000000
H  0.06356500  0.57566500  0.00000000
H  0.85354600  1.90026300  0.00000000
N -0.03836200 -1.37627100  0.00000000
H -1.03728700 -1.54652400  0.00000000
H  0.34780000 -1.83229000  0.81779500
H  0.34780000 -1.83229000 -0.81779500
```

Save as system.xyz. Save fragment.txt as:

```text
2
0 1
1-3
0 1
4-7
```

Save template.gjf as below, with **two blank lines after the final control line**:

```text
%nprocshared=8
%mem=8GB
#p b3lyp/6-311+G(2d,p) em=gd3bj int=ultrafine ExtraLinks=L608 nosymm

Water-ammonia fixed geometry

0 1
[geometry]

-5 5


```

Keep #p, ExtraLinks=L608 and nosymm. The last line's first integer identifies the functional: B3LYP uses -5; **M06L uses -53**. The second integer 5 selects UltraFine for Link 608; retain matching UltraFine SCF integration. Do not change only the route functional while retaining the old control line. Range-separated functionals (including CAM-B3LYP, wB97X and HSE06) are unsupported by this Gaussian C.02 decomposition route. Double hybrids are outside this interface.

For M06L without an added empirical dispersion model, replace the route method by m06l/<chosen-basis>, remove em=gd3bj and change the control line to -53 5. E_dc will then be zero; this does not establish an absence of physical dispersion. Keep the same method and grid in all energies being compared. Do not add SCRF, Opt, Freq, SCF=QC or SCF=XQC to this template.

For mixed bases/ECPs, adapt the archive's Cu+H2O/template.gjf or (CO)5CrCH2/template.gjf rather than placing basis text after the Link 608 line. Use element-based blocks with a leading minus on element labels so blocks for elements absent in a fragment are skipped; preserve the example's blank-line separation and keep the functional/grid control last. TPSSh and BHandHLYP D3(BJ) require the explicit parameters provided in the archive's templates for C.02.

Edit the top-level sobEDA.sh settings:

```bash
gau="g16"
mwfn="Multiwfn_noGUI"
iCP=1
sobEDAw=0
irun=1
idetail=0
```

These are assignments **inside sobEDA.sh**, not environment overrides. iCP=1 uses the entire complex basis in each fragment calculation (counterpoise convention), recommended for weak interactions such as this example. For chemical bond fragmentation normally use iCP=0 (fragment's own basis). Record the choice. sobEDAw remains 0: this workflow reports unscaled sobEDA terms without fitted weak-interaction parameters. irun=0 only reprocesses existing calculations and is unsuitable for a fresh or changed input. Set idetail=1 only when explicit frozen-state energy variations are needed.

From the directory holding all four files:

```bash
dos2unix sobEDA.sh
set -o pipefail
bash ./sobEDA.sh 2>&1 | tee result.txt
```

Bash invokes the upstream script directly. It orchestrates fragment single points, combines fragment wavefunctions with Multiwfn, calculates the promolecule and relaxes the final electronic state. It does not optimize nuclear coordinates.

## Read and deliver results

Find **Final results** in result.txt. Report the total interaction energy and these unscaled components in kcal/mol:

| Label | Meaning |
|---|---|
| E_els | Classical electrostatic interaction |
| E_x | Exchange |
| E_rep | Pauli repulsion |
| E_orb | Orbital relaxation, including polarization and charge transfer |
| E_DFTc | DFT correlation |
| E_dc | Explicit dispersion correction |

Their sum equals E_int. E_xrep = E_x + E_rep and E_c = E_DFTc + E_dc are alternative grouped quantities, not extra contributions. Compare the sum allowing for printed two-decimal rounding. The script's underlying energies are in Hartree and its conversion is 627.51 kcal/mol per Hartree. Negative interaction energy means stabilization relative to the selected isolated fragments at the **same deformed geometry and basis convention**.

E_dc alone is not generally the complete physical dispersion interaction, especially for functionals already describing part of it. For more than two fragments the result is a total interaction relative to all isolated fragments, not a pairwise matrix.

Keep result.txt, the three inputs, configured script and fragmentN.gjf/out/fch, promol.gjf/out/chk/fch and final.gjf/out/chk. With idetail=1 also keep frozen files. Deliver a concise table with geometry identity, fragment atoms/charges/signed multiplicities, whole-system state, software versions, DFT/basis/grid, dispersion and iCP choice.

An empty/missing Final results block, missing numeric fields or arithmetic errors are failures. The script exits on Gaussian command errors; inspect the named .out file and preceding stage in result.txt. A printed table alone does not prove the intended electronic states were obtained. Check fragment and final SCF convergence, spin/state plausibility and matching input settings. Promolecule and frozen calculations deliberately suppress SCF relaxation, so ordinary converged-SCF expectations apply to fragment and final calculations. If wavefunctions are questionable, inspect fragment .fch files and convert final.chk using formchk for orbital/spin-density inspection in Multiwfn. Do not repair convergence by adding QC/XQC, which conflicts with this decomposition route.

These are vacuum electronic quantities. Keep distortion energies, thermal corrections and solvent contributions as separately identified terms; do not label E_int a binding free energy or a Gibbs activation barrier.
