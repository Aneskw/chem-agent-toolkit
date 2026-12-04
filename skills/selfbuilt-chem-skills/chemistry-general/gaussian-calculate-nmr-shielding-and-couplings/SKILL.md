---
name: gaussian-calculate-nmr-shielding-and-couplings
description: Calculate atom-indexed NMR shielding tensors and optional HF/DFT nuclear spin-spin couplings with Gaussian
  16 from optimized coordinates or a compatible checkpoint.
---

# Molecular NMR shielding and coupling with Gaussian

Use this workflow for shielding tensors of a prepared molecular structure. Select coupling mode when isotropic nuclear spin-spin couplings are also needed; read [coupling.md](references/coupling.md) for ordinary SpinSpin, Mixed treatment, isotope input and selected-atom calculations.

## Environment and supplied inputs

Target **Gaussian 16 Rev. C.02 on a compatible Linux x86_64 AVX2 host**, using its licensed UNIX binary. Obtain the software through [Gaussian](https://gaussian.com/orders/) and follow the official [UNIX installation instructions](https://gaussian.com/g16/g16bin_install.pdf) and [support/setup entry](https://gaussian.com/techsupport/). Match the OS/libraries to the [platform table](https://gaussian.com/g16/g16_plat.pdf); listed C.02 Linux systems include RHEL 8.3, openSUSE Leap 42.3/15.x and SLES 12 SP4/15. GPU use requires additional platform-specific drivers; this workflow uses CPUs.

An installed environment needs the installation parent as `g16root`, the vendor shell profile and a writable scratch directory with adequate free space. For an existing installation, adapt these Bash paths:

```bash
export g16root=/opt/gaussian
. "$g16root/g16/bsd/g16.profile"
export GAUSS_SCRDIR=/scratch/myuser/nmr
```

The scratch directory must already exist. This exposes `g16`; follow local scheduler requirements for allocating resources.

Supply:

- Optimized coordinates, charge and electronic multiplicity, **or** a compatible Gaussian checkpoint containing them and the associated optimization record.
- The chosen property method/basis and any nonstandard basis/ECP input. Shielding supports HF, DFT and MP2; coupling supports only HF and DFT.
- Gas-phase versus solution conditions, with solvent model/name for solution, and the intended isotopes for coupling.
- A mapping from Gaussian atom numbers to the original structure identifiers. Retain atom order when transferring coordinates or changing isotope labels.

Geometry optimization and model-chemistry selection are external preparation. Use the supplied optimized structure, rather than assuming that an arbitrary coordinate file or an unfinished optimization checkpoint qualifies. These calculations produce properties for that structure; conformer sampling, ensemble averaging and experimental assignment require additional work and inputs.

## Run shielding

Work in a job directory holding the supplied `optimized.chk`. Preserve it by copying to a new working checkpoint:

```bash
cp optimized.chk nmr.chk
```

Write `nmr.gjf` as follows, including the blank line after the route:

```text
%chk=nmr.chk
%mem=4GB
%nprocshared=4
#p B3LYP/6-31G(d) NMR=GIAO Geom=AllCheck

```

B3LYP/6-31G(d), 4 GB and four cores are replaceable examples, not accuracy recommendations. Use the supplied property method/basis and resources within the allocation. `Geom=AllCheck` retrieves geometry, title, charge and multiplicity from the working checkpoint: **do not append a title, charge/multiplicity or coordinates**. The job updates `nmr.chk`; it does not optimize the geometry.

For coordinate input, omit `Geom=AllCheck` and use a new checkpoint filename. After the route's blank line, put a title, blank line, charge/multiplicity, then every atom as `Element x y z` in the original order, followed by a blank line. Use Cartesian coordinates in angstroms. For example, the following is an **input-format template to fill**, not an executable molecule:

```text
%chk=nmr.chk
%mem=4GB
%nprocshared=4
#p B3LYP/6-31G(d) NMR=GIAO

Shielding of supplied optimized structure

<charge> <multiplicity>
<element> <x> <y> <z>
<remaining optimized atom lines>

```

For solution, add the supplied solvent specification to the route in either input form, e.g. `SCRF=(IEFPCM,Solvent=Chloroform)`. Replace the model/name as required. Omitting SCRF gives gas-phase properties; requesting SCRF without a solvent silently defaults to water. See the official [SCRF solvent list and input rules](https://gaussian.com/scrf/) for supported choices and extra input for custom models.

From this directory, run:

```bash
g16 < nmr.gjf > nmr.log
```

The text result is `nmr.log`; the named checkpoint persists as `nmr.chk`. Require normal termination for the requested calculation and the expected property blocks. A failed SCF, error termination or missing shielding block is an incomplete result, even if an earlier step printed some properties. Resolve the reported failure before presenting a completed prediction.

## Extract and hand off shielding

Under `Magnetic properties (GIAO method)` / `Magnetic shielding (ppm):`, read each atom's number, element, `Isotropic`, `Anisotropy` and all nine labeled components `XX, XY, XZ, YX, YY, YZ, ZX, ZY, ZZ`. Gaussian prints the components in the unusual order:

```text
XX= ... YX= ... ZX= ...
XY= ... YY= ... ZY= ...
XZ= ... YZ= ... ZZ= ...
```

Assign by component label, rather than treating these three printed lines as matrix rows. Preserve the calculation coordinate frame when reporting the tensor. Add `PrintEigenvectors` inside `NMR=(GIAO,PrintEigenvectors)` if tensor directions are requested.

Return the original log plus an atom-indexed table, for example `shielding.csv`, with columns:

`atom_index, structure_atom_id, element, isotropic_ppm, anisotropy_ppm, XX_ppm, XY_ppm, XZ_ppm, YX_ppm, YY_ppm, YZ_ppm, ZX_ppm, ZY_ppm, ZZ_ppm`.

Populate values from the log; do not infer omitted atoms from apparent equivalence. Check the reported atom numbers against the supplied mapping. Include method/basis, geometry source, solvent, revision and any coupling/isotope choices in the handoff.

These ppm values are **shieldings**, not referenced chemical shifts. Do not relabel Isotropic as an experimental shift. Referenced shifts need an explicitly supplied reference/calibration protocol and matching reference data; experimental assignments also need experimental evidence. A single structure's predictions do not establish an ensemble spectrum or a unique assignment.

The official [NMR reference](https://gaussian.com/nmr/) documents the property fields and supported options.
