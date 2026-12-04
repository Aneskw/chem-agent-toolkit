---
name: tooluniverse-protein-structure-retrieval
description: Retrieves protein structure data from RCSB PDB, PDBe, and AlphaFold with protein disambiguation, quality assessment, and comprehensive structural profiles. Creates detailed structure reports with experimental metadata, ligand information, and download links. Use when users need protein structures, 3D models, crystallography data, or mention PDB IDs (4-character codes like 1ABC) or UniProt accessions.
---

# Protein Structure Retrieval

Retrieve experimental PDB structures and AlphaFold predictions with ToolUniverse.
Requires `tooluniverse` and network access. Start from a PDB ID, UniProt accession,
protein name or amino-acid sequence, and record the selected organism and chain.

```python
from tooluniverse import ToolUniverse
tu = ToolUniverse()
tu.load_tools()
```

## Find a structure

For a known PDB ID, retrieve its entry and summary:

```python
entry = tu.tools.RCSBData_get_entry(pdb_id=pdb_id)
summary = tu.tools.RCSBGraphQL_get_structure_summary(pdb_id=pdb_id)
experiment = tu.tools.pdbe_get_entry_experiment(pdb_id=pdb_id)
resolution = tu.tools.get_refinement_resolution_by_pdb_id(pdb_id=pdb_id)
```

For a name or sequence search, select a matching entry from the returned results:

```python
name_hits = tu.tools.PDB_search_similar_structures(
    query=protein_name, search_type="text", max_results=20
)
sequence_hits = tu.tools.PDB_search_similar_structures(
    query=protein_sequence, search_type="sequence",
    similarity_threshold=0.7, max_results=20
)
```

Search results are paginated. Continue from the returned `next_start` while
`has_more` is true when the task needs all matches.

## Predicted structures

```python
prediction = tu.tools.alphafold_get_prediction(uniprot_id=uniprot_accession)
```

Read model/download URLs and confidence information from the returned prediction
records. Match the accession, sequence length and isoform before downloading.
Use per-residue confidence to identify uncertain regions; experimental resolution
and predicted confidence describe different structure records.

## Ligands, chains and sites

```python
molecules = tu.tools.pdbe_get_entry_molecules(pdb_id=pdb_id)
ligands = tu.tools.PDBe_get_bound_molecules(pdb_id=pdb_id)
mapping = tu.tools.PDBeSIFTS_get_pdb_to_uniprot(pdb_id=pdb_id)
```

Select the UniProt accession for the requested protein chain from the SIFTS
mapping. Then retrieve residue-level ligand-site annotations:

```python
sites = tu.tools.PDBe_KB_get_ligand_sites(uniprot_accession=uniprot_accession)
```

Preserve chain identifiers and author/label residue numbering when matching sites
to a downloaded structure. Inspect missing residues, mutations, alternate
conformations and relevant ligands before selecting a structure for calculations.

## Similar experimental structures

```python
similar = tu.tools.PDB_search_similar_structures(
    query=pdb_id, search_type="structure", max_results=20
)
```

This search uses RCSB strict shape matching. A numerical sequence-identity cutoff
applies to `search_type="sequence"`; it is not an RMSD cutoff for structure search.

## Output

Return selected PDB/UniProt IDs, organism, chain, sequence coverage, experimental
method/resolution or prediction confidence, ligand/site records, and download/source
URLs. Keep predictions and experimental entries identified in the result table.
Report failed retrievals with the source and error so another entry can be selected.

## Source

Adapted from [wu-yc/LabClaw](https://github.com/wu-yc/LabClaw/blob/df378022e8b0764e5ee07df3e3a03e2fa7c7dd65/skills/bio/tooluniverse-protein-structure-retrieval/SKILL.md) at `df378022e8b0764e5ee07df3e3a03e2fa7c7dd65`. Local changes cover package paths, required support files, and the selected workflow scope.

The pinned upstream repository does not include a top-level license file.


Consolidated source record: [SOURCES.md](SOURCES.md).
