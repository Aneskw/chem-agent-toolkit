---
name: tooluniverse-chemical-compound-retrieval
description: Retrieves chemical compound information from PubChem and ChEMBL with disambiguation, cross-referencing, and quality assessment. Creates comprehensive compound profiles with identifiers, properties, bioactivity, and drug information. Use when users need chemical data, drug information, or mention PubChem CID, ChEMBL ID, SMILES, InChI, or compound names.
---

# Chemical Compound Retrieval

Resolve compound identities and retrieve properties, bioactivity and structure
records with ToolUniverse. Requires `tooluniverse`; RDKit supports local SMILES
validation. Keep the selected salt, charge, isotope and stereochemical form
consistent across sources.

## Resolve identifiers

```python
from tooluniverse import ToolUniverse
tu = ToolUniverse()
tu.load_tools()

name_result = tu.tools.PubChem_get_CID_by_compound_name(compound_name=compound_name)
chembl_result = tu.tools.ChEMBL_search_molecules(query=compound_name, limit=5)
```

Read the returned candidates and select the exact compound. Record the selected
integer `cid`, `chembl_id` and source names before continuing. Check ambiguous
class/trade names against formula, structure and stereochemistry.

For a supplied structure, validate it and use the structure lookup:

```python
from rdkit import Chem
mol = Chem.MolFromSmiles(reference_smiles)
if mol is None:
    raise ValueError("Invalid SMILES")
cid_result = tu.tools.PubChem_get_CID_by_SMILES(smiles=reference_smiles)
```

## Properties and bioassays

```python
properties = tu.tools.PubChem_get_compound_properties_by_CID(
    cid=cid,
    properties=["MolecularFormula", "MolecularWeight", "InChIKey", "SMILES", "XLogP", "TPSA"]
)
active_assays = tu.tools.PubChem_get_assays_for_compound_active(cid=cid)
image = tu.tools.PubChem_get_compound_2D_image_by_CID(cid=cid)
```

PubChem property records use `SMILES` and `ConnectivitySMILES`. Retain `SMILES`
for stereo/isotope-aware identity. The active-assay lookup returns assay IDs;
retrieve an assay summary with `PubChem_get_assay_summary(aid=aid)` after selecting
an AID from that response.

## ChEMBL activity and targets

```python
molecule = tu.tools.ChEMBL_get_molecule(molecule_chembl_id=chembl_id)
activities = tu.tools.ChEMBL_search_activities(molecule_chembl_id=chembl_id, limit=100)
targets = tu.tools.ChEMBL_get_molecule_targets(molecule_chembl_id=chembl_id, limit=100)
```

Use activity records to identify `target_chembl_id` and `assay_chembl_id`. Retrieve
the selected target or assay with `ChEMBL_get_target(target_chembl_id=target_id)`
or `ChEMBL_get_assay(assay_chembl_id=assay_id)`, following the installed schema.
Keep assay type, activity relation, units, target identity and organism with each
measurement; compare compatible endpoints.

## Similar compounds and labels

```python
similar = tu.tools.PubChem_search_compounds_by_similarity(
    smiles=reference_smiles, threshold=85, max_results=20
)
labels = tu.tools.FDA_get_drug_label_info_by_field_value(
    field="openfda.generic_name", field_value=compound_name.upper(), limit=5
)
```

Resolve each similarity hit independently before attaching a label or activity
record. FDA labels are searched by an identified generic name, rather than CID.
If no label is found, report that result and keep the chemical identity record.

## Output

Return selected identifiers and structure, properties with units, assay-specific
activities/targets, applicable label records and direct source links. Keep
ambiguous candidates and missing fields explicit. For tool errors, inspect the
returned status/error and the installed tool schema before changing the query.

## Source

Adapted from [wu-yc/LabClaw](https://github.com/wu-yc/LabClaw/blob/df378022e8b0764e5ee07df3e3a03e2fa7c7dd65/skills/pharma/tooluniverse-chemical-compound-retrieval/SKILL.md) at `df378022e8b0764e5ee07df3e3a03e2fa7c7dd65`. Local changes cover package paths, required support files, and the selected workflow scope.

The pinned upstream repository does not include a top-level license file.


Consolidated source record: [SOURCES.md](SOURCES.md).
