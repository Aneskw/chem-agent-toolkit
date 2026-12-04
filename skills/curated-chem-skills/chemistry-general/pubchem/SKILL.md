---
name: pubchem
description: "Resolve compound identities and retrieve PubChem properties, synonyms, SDF structures, 2D similarity/substructure hits, assay summaries, and source-linked annotations. Use for chemical identity checks, compound dataset enrichment and candidate retrieval by name, CID, SMILES, InChI, InChIKey or formula."
license: See SOURCES.md for source licenses.
---

# PubChem compound retrieval

Requires Python 3.10+ and network access to `pubchem.ncbi.nlm.nih.gov`. The bundled scripts use the standard library, share a throttled/retrying HTTP client, and need no API key. Run paths relative to this package directory. Coordinate concurrent processes to stay within PubChem's service limits.

## Resolve and verify identity

```bash
python scripts/query_pubchem.py --name "aspirin" --output aspirin.json
python scripts/query_pubchem.py --smiles "CC(=O)Oc1ccccc1C(=O)O" --output by-structure.json
python scripts/query_pubchem.py --inchikey BSYNRYMUTXBXSQ-UHFFFAOYSA-N --output by-key.json
python scripts/query_pubchem.py --formula C9H8O4 --max_results 10 --output formula-hits.json
python scripts/query_pubchem.py --cid 2244 --download_sdf --sdf_record_type 3d --outdir aspirin
```

The JSON retains the input query, retrieval time, returned CIDs, raw property field names, synonyms and SDF download status. `--max_results` limits the retained compounds; a formula or name may match several CIDs. Check stereochemistry, charge and salt composition against the requested entity before choosing a match. If searching a parent or component as a fallback, label that change of entity.

For a downloaded SDF, inspect `requested_record_type`, `used_record_type` and `success`. The default permits a 2D fallback when a 3D record is absent. Use `--no_sdf_fallback_2d` when 3D coordinates are required. Retrieved 3D coordinates still need task-specific preparation.

## Search and enrich

```bash
python scripts/pubchem_api.py similarity --smiles "CC(=O)Oc1ccccc1C(=O)O" --threshold 90 --limit 20 --output analogs.json
python scripts/pubchem_api.py substructure --smiles "c1ccccc1" --limit 20 --output benzene-hits.json
python scripts/pubchem_api.py assays --cid 2244 --active-only --output active-assays.json
python scripts/pubchem_api.py safety --cid 2244 --output safety.json
python scripts/pubchem_api.py view --cid 2244 --heading "Crystal Structures" --output crystals.json
python scripts/pubchem_api.py xrefs --cid 2244 --type PubMedID --output publications.json
python scripts/pubchem_api.py image --cid 2244 --output image-link.json
```

Search uses PubChem's 2D fingerprint similarity, with a 0–100 threshold. Pending searches are polled with a finite limit; a timeout produces a failed command. Look up properties for the returned CIDs separately. `image` writes the structure-image URL. `query --path .../JSON` supports additional PUG-REST JSON endpoints.

## Interpret the data

Keep CIDs and returned field names when joining tables. Exact mass and molecular weight have different definitions; descriptor values may also differ from locally configured RDKit calculations. PUG-View annotations include their original sources: retain those references for experimental properties and hazard statements. An active assay row describes that assay's outcome; inspect target, protocol, units and controls before assigning an interaction or potency.

See [query and response guide](references/workflows.md) for response envelopes, multi-CID properties and identity checks. Return the requested compound table or structures with retrieval date, query, unresolved identities and missing values.

[Sources and licenses](SOURCES.md). [PUG-REST documentation](https://pubchem.ncbi.nlm.nih.gov/docs/pug-rest). [Citation guidelines](https://pubchem.ncbi.nlm.nih.gov/docs/citation-guidelines).
