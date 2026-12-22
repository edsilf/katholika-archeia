#!/usr/bin/env python3
"""Multi-index search for Καθολικὰ Ἀρχεῖα (KA).

Modes:
  greek-exact      Exact polytonic Greek (accents & breathing marks preserved)
  greek-unaccented Accent-insensitive Greek (polytonic + unaccented TR corpora)
  english          English full-text + aligned studies + editorial aliases
  hebrew           Hebrew UXLC 2.6 search (vowel/cantillation-insensitive)
"""
import argparse
import json
import pathlib
import re
import sys
import unicodedata

ROOT = pathlib.Path(__file__).resolve().parent.parent
INDEX_DIR = ROOT / "indexes"


def strip_greek(text: str) -> str:
    nfd = unicodedata.normalize("NFD", text)
    return unicodedata.normalize("NFC", "".join(c for c in nfd if unicodedata.category(c) != "Mn")).lower()


def strip_hebrew(text: str) -> str:
    return "".join(c for c in text if "\u05d0" <= c <= "\u05ea" or c == " ")


def search_greek(query: str, exact: bool, limit: int):
    idx_file = INDEX_DIR / ("greek_exact.json" if exact else "greek_unaccented.json")
    idx = json.loads(idx_file.read_text(encoding="utf-8"))
    q = unicodedata.normalize("NFC", query) if exact else strip_greek(query)
    hits = []
    searched = ["Aligned Greek+English studies/fragments (indexes/)"]

    # 1. Search aligned entries
    for e in idx["aligned_entries"]:
        hay = unicodedata.normalize("NFC", e["greek"]) if exact else e["greek_unaccented"]
        if q in hay:
            txt = e["greek"] if exact else e["greek_exact"]
            hits.append((e["work"] + " " + e["ref"], e["greek_edition"], txt, e["has_lacunae"]))

    # 2. Search Swete LXX
    lxx_path = ROOT / "01-biblical/saved/septuagint-swete/swete-lxx-greek.txt"
    if lxx_path.exists():
        searched.append("Swete Greek Septuagint 1930 (polytonic, imported)")
        book = ""
        for line in lxx_path.read_text(encoding="utf-8").splitlines():
            if line.startswith("===== "):
                book = line.strip("= ").strip()
            elif re.match(r"^\d+:\d+ ", line):
                hay = unicodedata.normalize("NFC", line) if exact else strip_greek(line)
                if q in hay:
                    hits.append((f"LXX {book} {line.split(' ', 1)[0]}", "Swete LXX", line.split(" ", 1)[1], False))

    # 3. Search SBLGNT (polytonic)
    sbl_dir = ROOT / "01-biblical/saved/greek-nt-sblgnt"
    if sbl_dir.exists():
        searched.append("SBLGNT Greek NT (polytonic, CC BY 4.0, imported)")
        for f in sorted(sbl_dir.glob("*.txt")):
            for line in f.read_text(encoding="utf-8").splitlines():
                if "\t" in line:
                    ref, verse = line.split("\t", 1)
                    hay = unicodedata.normalize("NFC", verse) if exact else strip_greek(verse)
                    if q in hay:
                        hits.append((f"SBLGNT {ref}", "SBLGNT", verse.strip(), False))

    # 4. Unaccented mode also searches Stephanus 1550 & Scrivener 1894 TR
    if not exact:
        for fname, label in [
            ("stephanus-1550-greek.txt", "Stephanus 1550 TR"),
            ("scrivener-1894-greek.txt", "Scrivener 1894 TR"),
        ]:
            p = ROOT / "01-biblical/saved/greek-nt-tr" / fname
            if p.exists():
                searched.append(f"{label} (unaccented Greek NT, imported)")
                book = ""
                for line in p.read_text(encoding="utf-8").splitlines():
                    if line.startswith("===== "):
                        book = line.strip("= ").strip()
                    elif re.match(r"^\d+:\d+ ", line):
                        if q in strip_greek(line):
                            hits.append((f"{label} {book} {line.split(' ', 1)[0]}", label, line.split(" ", 1)[1], False))

    print(f"Mode: {'greek-exact (polytonic)' if exact else 'greek-unaccented'} | Query: {query}")
    print(f"Total local matches: {len(hits)} (showing up to {limit})")
    for i, (ref, ed, txt, lac) in enumerate(hits[:limit], 1):
        tag = " [FRAGMENT/LACUNAE]" if lac else ""
        print(f"  {i}. [{ed}] {ref}{tag}: {txt[:180]}")
    print("\n--- Scope & Transparency ---")
    print("Editions searched locally:")
    for s in searched:
        print(f"  - {s}")
    print("Not searched as ancient Greek (non-Greek or not locally imported):")
    print("  - Gospel of Philip, Gospel of Judas, Pistis Sophia, Nag Hammadi Coptic tractates (survive only in Coptic; never back-translated)")
    print("  - Full Plato/Xenophon/Plotinus/Epictetus/Marcus Aurelius/Corpus Hermeticum corpora beyond starter aligned passages (pending Perseus/First1KGreek bulk import)")


def search_english(query: str, limit: int):
    idx = json.loads((INDEX_DIR / "english.json").read_text(encoding="utf-8"))
    q = query.lower()
    hits = []
    searched = ["Aligned English studies/fragments (indexes/)"]

    for alias in idx.get("special_editorial_aliases", []):
        if q in alias["term"].lower() or q in alias["printed_text"].lower():
            hits.append((alias["source"], f"Editorial Alias ({alias['status']})", f"'{alias['term']}' <-> printed '{alias['printed_text']}' (see {alias['study']})"))

    for e in idx["aligned_entries"]:
        if q in e["english"].lower():
            hits.append((f"{e['work']} {e['ref']}", e["english_edition"], e["english"]))

    for rel in idx["searched_full_corpora"]:
        p = ROOT / rel
        if p.exists():
            searched.append(rel)
            for ln_no, line in enumerate(p.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
                if q in line.lower():
                    hits.append((f"{p.name}:{ln_no}", rel, line.strip()))
                    if len(hits) > 500:
                        break

    print(f"Mode: english | Query: {query}")
    print(f"Total local matches: {len(hits)}{'+' if len(hits) > 500 else ''} (showing up to {limit})")
    for i, (ref, ed, txt) in enumerate(hits[:limit], 1):
        print(f"  {i}. [{ref}]: {txt[:180]}")
    print("\nEditions searched locally:")
    for s in searched:
        print(f"  - {s}")


def search_hebrew(query: str, limit: int):
    q = strip_hebrew(query).strip()
    uxlc_dir = ROOT / "01-biblical/saved/hebrew-uxlc"
    hits = []
    for f in sorted(uxlc_dir.glob("*.txt")):
        cur_ch = "?"
        for line in f.read_text(encoding="utf-8").splitlines():
            m = re.search(r"Chapter\s+(\d+)", line)
            if m:
                cur_ch = m.group(1)
            if q and q in strip_hebrew(line):
                clean = line.replace("\u202b", "").replace("\u202c", "").replace("\u202a", "").replace("\u00a0", " ").strip()
                hits.append((f"{f.stem} ch.{cur_ch}", clean))
    print(f"Mode: hebrew (UXLC 2.6, consonant match) | Query: {query} -> {q}")
    print(f"Total local matches: {len(hits)} (showing up to {limit})")
    for i, (ref, txt) in enumerate(hits[:limit], 1):
        print(f"  {i}. [{ref}]: {txt[:160]}")
    print("\nEdition searched locally: UXLC 2.6 (01-biblical/saved/hebrew-uxlc/). Koren Torah is kept separate (use Koren-Torah-Check.py or ka_els.py).")


def main():
    p = argparse.ArgumentParser(description="Search Καθολικὰ Ἀρχεῖα multi-language indexes.")
    p.add_argument("--mode", choices=["greek-exact", "greek-unaccented", "english", "hebrew"], required=True)
    p.add_argument("--query", required=True)
    p.add_argument("--limit", type=int, default=15)
    args = p.parse_args()
    if args.mode == "greek-exact":
        search_greek(args.query, exact=True, limit=args.limit)
    elif args.mode == "greek-unaccented":
        search_greek(args.query, exact=False, limit=args.limit)
    elif args.mode == "english":
        search_english(args.query, limit=args.limit)
    elif args.mode == "hebrew":
        search_hebrew(args.query, limit=args.limit)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
