# Ligand preparation

Use a structure with defined bond orders, relevant stereochemistry and a chosen charge/tautomer state. Preserve the input identifier and each enumerated state ID. For an ordinary isolated ligand, remove unrelated counterions according to the docking model; retain metal/cofactor components that belong to the modeled entity.

## Prepared SDF or SMILES

Meeko uses 3D explicit-hydrogen SDF input for PDBQT preparation:

```bash
mk_prepare_ligand.py -i ligand.sdf -o ligand.pdbqt
```

For SMILES libraries, Molscrub can generate 3D structures and enumerate states at a specified pH:

```bash
scrub.py library.smi -o library_3d.sdf --ph 7.4
python scripts/dock_batch.py run --receptor receptor.pdbqt --config box.txt --ligands library_3d.sdf --workers 4 --exhaustiveness 32 --seed 42 --out-dir docking
```

The bundled batch helper splits multi-molecule SDF files before single-output Meeko preparation. It uses source stem plus record number for each ligand. Inspect state enumeration and failures before interpreting a screening table.

## Explicit RDKit conformer recipe

This prepares one specified molecular graph. Select its protonation/tautomer state separately.

```python
from rdkit import Chem
from rdkit.Chem import AllChem

smiles = "CCO"
mol = Chem.MolFromSmiles(smiles)
if mol is None or mol.GetNumAtoms() == 0:
    raise ValueError("Invalid or empty ligand")
mol = Chem.AddHs(mol)
params = AllChem.ETKDGv3()
params.randomSeed = 42
if AllChem.EmbedMolecule(mol, params) != 0:
    raise ValueError("Embedding failed")
if not AllChem.MMFFHasAllMoleculeParams(mol):
    raise ValueError("MMFF parameters unavailable")
if AllChem.MMFFOptimizeMolecule(mol, maxIters=1000) != 0:
    raise ValueError("MMFF did not converge")
with Chem.SDWriter("ligand.sdf") as writer:
    writer.write(mol)
```

Unspecified stereo represents missing stereochemical information; enumerate only the states relevant to the task. Check ring conformations, flexible macrocycles, metal coordination and unusual chemistry against the supported preparation/docking protocol.

## Export docked poses

```bash
mk_export.py ligand_out.pdbqt -s ligand_out.sdf
```

Use Meeko's stored identity/mapping metadata to recover bond orders and formal charges. Check recovered identity, atom count and conformer coordinates. PDB/PDBQT alone lack complete small-molecule bond-order information.

For the original HIV-1 protease/indinavir example, the ligand is PubChem CID 5362440, formula C36H47N5O4, InChIKey `CBVCZFGXHXORBI-PXQQMZJSSA-N`. Retrieve the intended stereoisomer and define the search box from the bound ligand in the receptor coordinate frame. The corrected ligand identity is retained; old recorded docking scores have been omitted.

References: [Meeko](https://meeko.readthedocs.io/en/release/), [Molscrub](https://github.com/forlilab/molscrub), [Vina preparation tutorial](https://autodock-vina.readthedocs.io/en/latest/docking_basic.html).
