# Apply supplied residue exclusions

Use this only when a curated receptor specification identifies residues to omit during Meeko 0.8.0 preparation. Add `--delete_residues "A:5,7,BB:12C"` to the receptor command, replacing the example with the supplied selection. This selects residues 5 and 7 of chain A and residue 12C of chain BB (including its insertion code).

The syntax is `CHAIN:RESIDUE[,RESIDUE...][,CHAIN:RESIDUE...]`; each number uses the most recent chain ID. For an empty chain ID use a bare colon, as in `"A:19,:17"`, selecting A19 and residue 17 of the empty chain. Quote the whole argument.

Use exact chain/residue identifiers from the input, not residue names. Retain required cofactors, ions and waters according to the supplied model. A preparation failure for a required component calls for resolving its representation or parameters; deletion would change the docking system.