#!/usr/bin/env python3
"""Concept index lookup for Καθολικὰ Ἀρχεῖα (KA)."""
import argparse
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def main():
    p = argparse.ArgumentParser(description="Query the 21-concept index in Καθολικὰ Ἀρχεῖα.")
    p.add_argument("--list", action="store_true", help="List all 21 indexed concepts")
    p.add_argument("--concept", help="Filter by concept name or keyword")
    args = p.parse_args()
    data = json.loads((ROOT / "indexes/concepts.json").read_text(encoding="utf-8"))
    if args.list or not args.concept:
        print(f"Καθολικὰ Ἀρχεῖα Concept Index ({data['count']} core concepts):")
        for i, c in enumerate(data["concepts"], 1):
            print(f"  {i:2d}. {c['concept']}  (collections: {', '.join(c['collections'])})")
        return
    q = args.concept.lower()
    hits = [c for c in data["concepts"] if q in c["concept"].lower() or any(q in k.lower() for k in c["keywords"])]
    if not hits:
        print(f"No concept matched '{args.concept}'. Use --list to see all 21 concepts.")
        return
    for c in hits:
        print(f"=== Concept: {c['concept']} ===")
        print(f"  Keywords / Original Terms: {', '.join(c['keywords'])}")
        print(f"  Collections: {', '.join(c['collections'])}")
        print(f"  Local Studies: {', '.join(c['studies'])}")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
