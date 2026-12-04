---
name: chemical-file-converter
description: Convert molecular files between MOL, SDF, SMILES, XYZ, Gaussian Cartesian input, PDB and Open Babel formats while preserving connectivity and record counts. Use for structure-file conversion and Gaussian input generation.
---

# Chemical File Converter

Convert molecular files while preserving their structures. Requires Python 3.10+
and RDKit (`pip install rdkit`). Open Babel's `obabel` executable is required for
additional formats such as CML/MOPAC and for MOL2 output.

## Formats

| Format | Input | Output |
|---|---|---|
| MOL | RDKit; one molecule | RDKit; one molecule |
| SDF/SD | All records and molecule properties | All records and molecule properties |
| SMILES/SMI | One SMILES and optional name per line | Isomeric SMILES and names |
| XYZ | Single or concatenated Cartesian records | Single or concatenated Cartesian records |
| GJF/COM | One element-symbol Cartesian Gaussian job | Custom Gaussian route, charge and multiplicity |
| PDB | RDKit | RDKit |
| MOL2 | RDKit; Open Babel for unsupported dialects | Open Babel |
| CML/MOPAC | Open Babel | Open Babel |

XYZ/Gaussian Cartesian coordinates carry no complete molecular graph. Converting
them to MOL/SDF/SMILES invokes RDKit bond inference with the requested charge;
conversion stops if a valid graph cannot be obtained. Inspect the inferred bonds
for metals, unusual valence or weakly associated fragments.

## Commands

```bash
python scripts/convert_chemical.py input.mol -o output.sdf
python scripts/convert_chemical.py input.xyz -o output.gjf
python scripts/convert_chemical.py input.xyz --format gjf --method B3LYP --basis 6-31G* \
  --charge 0 --multiplicity 1 -o calculation.gjf
python scripts/convert_chemical.py molecules.smi -o molecules.sdf
python scripts/convert_chemical.py first.xyz second.xyz --output-dir converted --format sdf
python scripts/convert_chemical.py '*.mol' --output-dir converted --format sdf
python scripts/convert_chemical.py input.pdb -o output.xyz --use-openbabel
```

`--input/-i` is an alternative to positional input. `--output/-o` selects one
output file. Multiple input files require `--output-dir/-d`; both shell-expanded
filenames and quoted glob patterns work. `--format/-f` accepts extensions such as
`mol`, `sdf`, `xyz`, `gjf`, `pdb`, `mol2` and aliases `mdl`, `smiles`, `gaussian`.

For Gaussian output, `--charge` and `--multiplicity` override the input values.
Otherwise Gaussian input charge/spin are retained, or derived from the molecular
graph. `--link0 'mem=8GB,nprocshared=8'` sets Link0 lines. Multi-job Gaussian,
Z-matrix, frozen-coordinate and ONIOM inputs need a dedicated parser.

## Check the conversion

Compare molecule/atom counts, connectivity, formal charge and stereochemistry
after a structure-format round trip. SDF retains molecule properties; coordinate
formats and MOL have fewer metadata fields. Use SDF/SMI/XYZ when keeping several
records in one file. A command reports success only after the output is written;
any failed input yields a nonzero exit code.

## Source

Adapted from [InternScience/ChemClaw](https://github.com/InternScience/ChemClaw/blob/58c9efc72886af6ef9356c14387fb36e9432d597/skills/chemical-file-converter/SKILL.md) at `58c9efc72886af6ef9356c14387fb36e9432d597`. Local changes cover package paths, required support files, and the selected workflow scope.

Upstream terms: [LICENSE](LICENSE).
