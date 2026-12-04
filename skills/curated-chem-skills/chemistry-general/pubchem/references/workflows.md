# PubChem workflows and response shapes

## Query progression

1. Resolve the exact identifier or structure first. Keep all returned CIDs until identity is checked.
2. Inspect formula, InChIKey, stereo and charge, along with the original input. Name matches and a matching formula alone can identify several structures.
3. Retrieve scalar properties and synonyms. Keep missing values as missing and use CID as the join key.
4. Retrieve SDF records or annotations only for the selected compounds. Preserve the source and retrieval date.

`query_pubchem.py` accepts name, CID, SMILES, InChI, InChIKey and formula. SMILES/InChI use form-encoded POST bodies so `/`, `+` and stereochemical syntax do not corrupt the URL. Names and other path components are fully URL-encoded. Its standard output artifact is:

```json
{"query": {"type": "cid", "value": 2244, "timestamp_utc": "..."},
 "cids": [2244],
 "results": [{"CID": 2244, "properties": {"CID": 2244}, "synonyms": []}]}
```

The actual `properties` object contains the requested server fields. PubChem can return `SMILES`/`ConnectivitySMILES` for legacy `IsomericSMILES`/`CanonicalSMILES` requests; inspect returned keys rather than hardcoding a legacy output column. Molecular weight may be a numeric string.

## Native response envelopes

| Operation | Result |
| --- | --- |
| Identifier or structure search | `IdentifierList.CID` |
| Properties | `PropertyTable.Properties`: list keyed by CID |
| Synonyms / descriptions / xrefs | `InformationList.Information`: list keyed by CID |
| Assay summary | `Table.Columns.Column` gives names; each `Table.Row[].Cell` uses that order |
| PUG-View | `Record.Section` with nested annotations and a reference list |
| Deferred search | `Waiting.ListKey`; poll `compound/listkey/{key}/cids/JSON` |
| Failed request | HTTP error and often a JSON `Fault` object |

For a batch of CIDs, use `PubChemClient.get_properties(cids, properties)` in bounded chunks; the CLI resolves a query then retrieves its retained hits in one property request. Multiple active assay rows can refer to the same assay/target. The active-only filter locates **Activity Outcome** by its column name.

## Analog search

Use a documented similarity threshold or explicit substructure. Keep the query structure, threshold, returned CID list and truncation limit. For each hit, verify identity and retrieve the properties needed by the downstream task. PubChem fingerprint similarity and local Morgan Tanimoto are separate configurations; record which one was used.

## Errors and service limits

An identifier lookup with HTTP 404 produces an empty hit list. Transient HTTP 429/500/502/503/504 and network errors receive bounded retries; `Retry-After` is respected. Other failures propagate. Annotation retrieval errors are reported as failed commands. A 3D SDF falls back to 2D only on an absent record, and the output records that fallback.

The default process-local limit is 5 requests/s and 400/min; parallel processes need a shared request budget. See the [official service policy](https://pubchem.ncbi.nlm.nih.gov/docs/programmatic-access).
