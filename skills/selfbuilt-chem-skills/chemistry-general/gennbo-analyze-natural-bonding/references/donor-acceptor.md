# GenNBO wavefunction archive analysis

Use this workflow for an existing, valid FILE47 text archive. Both modes analyze the supplied wavefunction; choose population/orbital mode without Fock data, or add perturbative interaction mode when the archive contains a valid `$FOCK` datalist. Geometry alone, an ESS checkpoint, or a printed wavefunction report is insufficient input.

## Environment and supplied inputs

Use licensed **NBO 7.0.10** with its GenNBO launcher. Obtain the platform distribution through [Products and Order on the official NBO7 site](https://nbo7.chem.wisc.edu/). Follow its included setup instructions and [NBO 7.0 manual A.2](https://nbo7.chem.wisc.edu/nboman.pdf): Windows supplies `gennbo.bat`; Linux/macOS supplies `gennbo` and `gennbo.sh`. Configure the supplied launcher to use the matching NBO binary according to that distribution. Resolve the launcher through PATH or its full path. An ESS installation's bundled NBO is not sufficient evidence that NBO7 is installed; check the output banner.

Required supplied preparation:

- An ESS-generated `source.47` describing the intended geometry, basis and electronic state, with `$GENNBO`, `$COORD`, `$BASIS`, `$DENSITY` and, for nonorthogonal AO bases, `$OVERLAP`. An explicitly orthogonal archive uses `ORTHO` instead of overlap data.
- For interaction estimates, consistent Fock/Kohn–Sham matrix information in `$FOCK` from the same wavefunction.
- The archive's provenance: parent calculation/model, charge and spin state, plus the atom indices or chemical sites to investigate. If provenance is missing, report that limitation rather than infer the electronic-structure method from a filename.

Archive export and electronic-structure model selection are external preparation. GenNBO cannot perform deletion-energy calculations or other analyses requiring parent-ESS energy evaluations/two-electron integrals (manual B.7.1).

## Prepare a working archive and choose output

Create a fresh analysis directory and copy `source.47` into it as `job.47`, keeping the original unchanged. `job` is a replaceable filename stem. Preserve all matrix and basis datalists and the `$GENNBO` flags: `BODM`, `UPPER`, `ORTHO`, units and `OPEN` determine how the data are read. A self-contained archive must not depend on `REUSE` and a missing FILE48. Preserve supplied scientific controls such as `$CORE` or `$CHOOSE` and record them.

Edit the existing `$NBO ... $END` keylist, or insert one if absent. Use one of these **keylist excerpts**, not a replacement for the full `.47` file:

Population and orbital mode:

```text
$NBO PRINT=1 $END
```

Population, orbital and perturbative interaction mode, only with valid `$FOCK` data:

```text
$NBO PRINT=1 NBOSUM E2PERT=0.5 $END
```

`PRINT=1` activates NPA and the main NBO table. The second keylist adds the orbital summary and second-order interaction table. `0.5` kcal/mol is the documented default interaction printing threshold; replace it when a different reporting cutoff is needed and record the chosen value. It is a display cutoff, not a criterion for bonding. Default `PRINT=2` also requests BEND and E2PERT; the explicit selections above avoid requesting analyses whose extra archive data may be absent.

Remove conflicting execution/output controls such as `ARCHIVE=ONLY` or `SKIPBO` when using these examples. Do not retain unrelated analysis requests with unmet datalist requirements. Keep each keylist beginning on its own line. Do not reconstruct missing matrices, change spin flags, or substitute data from another calculation to enable a mode. Under `OPEN`, preserve the supplied alpha-then-beta matrices; spin-averaged data must not be relabeled spin-resolved (manual B.7.3, B.7.8).

## Run and read the report

From the directory containing the working `job.47`, invoke the configured distribution launcher with the stem, without `.47`:

```text
gennbo job
```

On Windows the command resolves `gennbo.bat`; use its full path if necessary. On Unix-like systems use the configured supplied launcher. Read the resulting **`job.nbo`** in that working directory. Use a fresh directory or distinct stem for a repeat so a stale report cannot be mistaken for a new result.

Check the version banner, recognized keyword echo and diagnostic messages before extracting results. Unrecognized options are flagged above the banner. Missing/malformed archive data or an aborted NBO search require correction of the input/export or setup; an incomplete report is not a successful empty interaction result.

## Interpret and deliver

Read these sections together:

| Report section | Extract and interpret |
| --- | --- |
| Summary of Natural Population Analysis | Atom element/index, natural charge (elementary-charge units), core/valence/Rydberg and total populations (electrons). Retain the total row and compare its charge/electron count with the supplied state. |
| Natural Bond Orbital Analysis | NBO number, full label, associated atom indices and occupancy (electrons). `CR` is core, `LP` lone pair, `BD` bond, `BD*` antibond and `RY` Rydberg. Inspect Lewis/non-Lewis populations, search acceptance and low-Lewis/high-non-Lewis occupancy diagnostics before interpreting an idealized donor–acceptor picture. |
| Second Order Perturbation Theory Analysis of Fock Matrix in NBO Basis | Donor and acceptor NBO numbers **and full labels**, `E(2)` in kcal/mol, energy difference and Fock coupling in atomic units. Join labels to the NBO table and archive atom numbering; an NBO number alone is not an atom index. Keep alpha/beta results identified for spin-resolved analyses. |

Match chemical sites through the supplied archive geometry rather than assuming that crystallographic labels or numbering in another calculation agree. Orbital numbering can change between analyses; compare atom assignments and orbital character.

`E(2)` estimates second-order delocalization stabilization for the supplied wavefunction and chosen natural Lewis description. It is not a measured binding energy or a deletion energy. With no Fock information, report populations/occupancies and mark interaction estimates unavailable. With Fock information, an absent row may reflect the printing cutoff; inspect the printed threshold and, if needed, rerun the same archive with a lower `E2PERT` value. A weak contact may still yield no useful NBO descriptor. Do not convert missing rows or inconclusive parameters into proof of no interaction, or force a Lewis structure merely to obtain a desired contact.

Deliver the preserved source archive, edited working archive, `job.nbo`, and a concise extraction recording software version, provenance, mode/keylist, atom mapping, relevant populations/occupancies, interaction rows with units and cutoff, and consequential diagnostics. Distinguish unavailable analysis, no printed interaction above the cutoff, and a scientifically inconclusive result. No numerical output is assumed by this template.