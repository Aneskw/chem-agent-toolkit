---
name: gennbo-analyze-natural-bonding
description: Analyze existing FILE47 archives with GenNBO for natural populations, bond/orbital character and Wiberg
  indices, adding donor-acceptor estimates only when matching Fock data are available.
---

# Bonding analysis from wavefunction archives

Use GenNBO to analyze a fixed electronic density. For one structure, characterize the atoms and interactions of interest; for related structures, repeat the same analysis and compare chemically matched atoms. The geometry, electronic state and density must already be supplied through a completed electronic-structure calculation. This archive workflow cannot perform energetic deletions that require the parent electronic-structure program.

## Software and supplied inputs

Use licensed **NBO 7.0.10**, including its standalone GenNBO executable and supplied launcher. Obtain the platform-appropriate binary distribution through the [official NBO site and Order link](https://nbo7.chem.wisc.edu/). Follow the installation instructions included with that distribution: Windows provides `gennbo.bat`; Linux/macOS distributions provide `gennbo` and `gennbo.sh`. Configure the supplied launcher to locate its installed executables as instructed there. The commands below use the installed `gennbo` launcher, available on the command path.

Required preparation:

| Input | Material requirement |
| --- | --- |
| Wavefunction archive | A complete text FILE47 file, conventionally ending `.47`, exported by a compatible electronic-structure program. Coordinates alone, an XYZ file or a Gaussian checkpoint file are insufficient. |
| Atom mapping | Chemical labels mapped to the atom sequence in the archive's `$COORD` list. Establish this independently for each structure. |
| Calculation provenance | Geometry/species definition, charge, multiplicity, electronic-structure method, basis/ECP and density used for the export. These are supplied facts, not choices to infer from an expected bonding picture. |

The archive normally contains `$GENNBO`, `$COORD`, `$BASIS`, `$DENSITY` and `$OVERLAP` lists; preserve its exported format flags and all wavefunction data, including optional lists. An orthogonal-basis archive can declare `ORTHO` and omit overlap data. Use a full archive rather than a `REUSE` job requiring an old FILE48: `REUSE` ignores the archive matrices.

For archive-format questions, consult [NBO Manual B.7](https://nbo7.chem.wisc.edu/nboman.pdf). Producing or correcting an electronic density is external preparation.

## Prepare and run an analysis

For example, let `complex_a.47` be the supplied archive. In a new working directory, copy it to `job.47`, leaving the original intact. The stem `job` is replaceable.

Edit the copy's existing `$NBO ... $END` keylist to:

```text
$NBO PRINT=1 BNDIDX $END
```

Insert that keylist if absent. It requests the standard NBO analysis plus bond-index output. This is an analysis-control excerpt, not a complete input file: retain the supplied archive lists. Retain and record any supplied `$CORE` or `$CHOOSE` keylists; a directed Lewis search must not be reported as an unconstrained default search. Do not carry a `$DEL` request into this archive-only analysis.

From the directory containing `job.47`, run:

```sh
gennbo job
```

Pass the stem without `.47`. Read the resulting **`job.nbo`**, the launcher's analysis output, and retain the edited `job.47` alongside it. Verify that the output identifies the intended calculation and contains the requested sections; file existence alone does not establish successful analysis.

For another structure, use its own working directory and repeat the same preparation. No wavefunction recalculation is needed merely to change NBO analysis options.

## Read the result

Locate these blocks in `job.nbo`:

| Output block | Extract and interpret |
| --- | --- |
| Natural Population / Natural Population Analysis | Atomic populations and natural charges in elementary-charge units. NPA charges describe the supplied density; they are not formal oxidation numbers. |
| NATURAL BOND ORBITAL ANALYSIS | Search outcome and Lewis/non-Lewis populations. Record the printed Total non-Lewis percentage as a measure of the limitations of a single Lewis description. |
| (Occupancy) Bond orbital / Coefficients / Hybrids | Orbital occupancy in electrons, label, attached atoms, atomic contributions and hybrid composition. `LP` denotes a one-center lone pair, `BD` a two-center bond and `BD*` an antibond. Record all relevant orbitals rather than assuming a fixed orbital number or a single bond component. |
| Wiberg bond index matrix in the NAO basis | The dimensionless off-diagonal matrix entry for each requested atom pair. Read the correct row and column across any printed column blocks; do not substitute the separate Totals by atom table. |

For a two-center NBO, distinguish the percentage contributed by each atom from the s/p/d percentages within that atom's hybrid. A label such as `sp3.63` expresses a composition ratio, not 3.63 percent p-character; use the printed percentages when reporting composition.

For archives exported with separate open-shell spin matrices (`OPEN`), read alpha and beta listings separately and keep spin labels in extracted results. Occupied spin NBOs have occupancies near one electron, whereas closed-shell pair NBOs can approach two. Here `LP` can denote a lone particle rather than a paired lone pair. Do not add `OPEN` to an archive containing only spin-averaged matrices or change its spin flags to obtain a preferred result.

A missing `BD` entry for a chemically interesting pair does not by itself establish absence of interaction: report the actual LP/BD description together with the corresponding Wiberg index. Wiberg indices are nonnegative and do not distinguish net bonding from antibonding contributions. They are electronic descriptors, not bond dissociation energies.

## Compare and report

For a single structure, report the requested atoms/pairs, charges, relevant NBO labels and occupancies, hybrid compositions, Wiberg indices and non-Lewis percentage, with paths to the input and output.

For a series, build the same table with one row per structure and atom pair, adding the atom indices used in that structure. Match chemical roles rather than orbital numbers. Keep method, basis/ECP, density treatment and analysis controls consistent where possible; identify differences before attributing changes to ligand chemistry. Preserve spin labels for spin-resolved results. Axis-resolved NAO populations can differ with molecular orientation even when atomic NPA charges agree.

Use the non-Lewis percentage to qualify confidence in an LP/BD picture, especially for delocalized or metallic systems; do not invent a universal acceptance threshold or force a preferred Lewis structure. An incomplete output, unreadable archive or stopped analysis with nonphysical-occupancy errors is an unresolved analysis, not a zero bond index. Return the diagnostic and the missing preparation needed. Suppressing density checks with `FIXDM` cannot repair an intrinsically unreliable perturbative density.

The [official FAQ](https://nbo7.chem.wisc.edu/faq_css.htm) covers archive invocation (Q3), density problems (Q8), Lewis-description limitations (Q22) and charge interpretation (Q24).

## Select the archive-supported analysis

For charges/populations only, use `$NBO NPA=ONLY $END`. For population/orbital/bond-index analysis without `$FOCK`, use the explicit `PRINT=1 BNDIDX` keylist above; the default full print level can request perturbative analyses requiring extra data.

For eligible donor-acceptor estimates, read [Fock-dependent interaction analysis](references/donor-acceptor.md). It requires a matching `$FOCK` datalist and a suitable HF/Kohn-Sham Hamiltonian. An absent interaction row at a print threshold differs from an unavailable whole analysis; neither is a zero interaction energy.
