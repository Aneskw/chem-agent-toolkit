#!/usr/bin/env python3
# Adapted from Google science-skills (Apache-2.0); see SOURCES.md.
"""Structure search, annotations and assay retrieval using the local HTTP client."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
import sys
import time
import urllib.error
from urllib.parse import quote, urlencode

from query_pubchem import BASE_URL, PubChemClient


def search(client, kind, smiles, *, threshold=90, limit=100, max_polls=20):
    endpoint = "fastsimilarity_2d" if kind == "similarity" else "fastsubstructure"
    params = {"MaxRecords": limit}
    if kind == "similarity":
        params["Threshold"] = threshold
    url = f"{BASE_URL}/compound/{endpoint}/smiles/cids/JSON?{urlencode(params)}"
    payload, _ = client.post_json(url, {"smiles": smiles})
    for _ in range(max_polls):
        if "Waiting" not in payload:
            break
        key = str(payload["Waiting"]["ListKey"])
        time.sleep(1)
        payload, _ = client.get_json(
            f"{BASE_URL}/compound/listkey/{quote(key, safe='')}/cids/JSON"
        )
    if "Waiting" in payload:
        raise TimeoutError("PubChem search is still pending after the polling limit")
    if "Fault" in payload:
        raise ValueError(f"PubChem search error: {payload['Fault']}")
    cids = payload.get("IdentifierList", {}).get("CID")
    if not isinstance(cids, list):
        raise ValueError("Search response contains neither CIDs nor a pending ListKey")
    return {"IdentifierList": {"CID": cids[:limit]}}


def active_assays(payload):
    """Filter on the column named by the server, preserving its response schema."""
    table = payload.get("Table", {})
    columns = table.get("Columns", {}).get("Column", [])
    if "Activity Outcome" not in columns:
        raise ValueError("Assay summary lacks the Activity Outcome column")
    idx = columns.index("Activity Outcome")
    return {
        **payload,
        "Table": {
            **table,
            "Row": [
                row
                for row in table.get("Row", [])
                if len(row.get("Cell", [])) > idx and row["Cell"][idx] == "Active"
            ],
        },
    }


def retrieve(client, command, cid, *, heading=None, xref_type=None, active_only=False):
    if command in {"view", "safety", "pharmacology"}:
        heading = {
            "safety": "Safety and Hazards",
            "pharmacology": "Pharmacology and Biochemistry",
        }.get(command, heading)
        url = f"{BASE_URL.rsplit('/', 1)[0]}/pug_view/data/compound/{cid}/JSON?{urlencode({'heading': heading})}"
    elif command == "xrefs":
        url = f"{BASE_URL}/compound/cid/{cid}/xrefs/{quote(xref_type, safe='')}/JSON"
    else:
        url = f"{BASE_URL}/compound/cid/{cid}/assaysummary/JSON"
    payload, _ = client.get_json(url)
    return active_assays(payload) if active_only else payload


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for cmd in ["similarity", "substructure"]:
        p = sub.add_parser(cmd)
        p.add_argument("--smiles", required=True)
        p.add_argument("--limit", type=int, default=100)
        p.add_argument(
            "--threshold",
            type=int,
            default=90,
            help="PubChem 2D similarity threshold, 0..100",
        )
        p.add_argument("--max-polls", type=int, default=20)
    for cmd in ["view", "safety", "pharmacology", "assays", "xrefs", "image"]:
        p = sub.add_parser(cmd)
        p.add_argument("--cid", type=int, required=True)
        if cmd == "view":
            p.add_argument("--heading", required=True)
        if cmd == "xrefs":
            p.add_argument("--type", dest="xref_type", required=True)
        if cmd == "assays":
            p.add_argument("--active-only", action="store_true")
    p = sub.add_parser("query")
    p.add_argument(
        "--path",
        required=True,
        help="JSON PUG-REST path, e.g. compound/cid/2244/description/JSON",
    )
    for p in sub.choices.values():
        p.add_argument("--output", required=True)
        p.add_argument("--timeout", type=float, default=30)
    args = parser.parse_args(argv)
    if not math.isfinite(args.timeout) or args.timeout <= 0:
        parser.error("timeout must be finite and positive")
    if hasattr(args, "cid") and args.cid <= 0:
        parser.error("CID must be positive")
    client = PubChemClient(timeout_s=args.timeout)
    try:
        if args.command in {"similarity", "substructure"}:
            if (
                not 1 <= args.limit <= 1000
                or not 0 <= args.threshold <= 100
                or not 1 <= args.max_polls <= 60
            ):
                parser.error("limit: 1..1000; threshold: 0..100; max-polls: 1..60")
            data = search(
                client,
                args.command,
                args.smiles,
                threshold=args.threshold,
                limit=args.limit,
                max_polls=args.max_polls,
            )
        elif args.command == "image":
            # A URL reference, not a downloaded image or a generated structure.
            data = {"image_url": f"{BASE_URL}/compound/cid/{args.cid}/PNG"}
        elif args.command == "query":
            path = args.path.lstrip("/")
            if not path.split("?", 1)[0].endswith("/JSON") or any(
                p in path for p in ["://", "..", "#"]
            ):
                parser.error("Supply a relative PUG-REST JSON path")
            data, _ = client.get_json(f"{BASE_URL}/{path}")
        else:
            data = retrieve(
                client,
                args.command,
                args.cid,
                heading=getattr(args, "heading", None),
                xref_type=getattr(args, "xref_type", None),
                active_only=getattr(args, "active_only", False),
            )
        out = Path(args.output)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(
            json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
    except (
        urllib.error.URLError,
        OSError,
        ValueError,
        TimeoutError,
        KeyError,
    ) as error:
        print(f"PubChem request failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
