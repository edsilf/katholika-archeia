#!/usr/bin/env python3
"""Number-draw and bibliomancy tool for Καθολικὰ Ἀρχεῖα (KA).

Supports:
  12:12              Exact chapter and verse/section match
  12:                Chapter-only constraint
  :12                Verse/section-only constraint
  12                 Match chapter 12 OR verse 12 (including 12:12) without duplicate weighting
  Random             Blind draw across all eligible imported passages
  Random x 3         Draw 3 passages from 3 different collections/traditions when available
  Random <Filter>    Filter by collection or theme (e.g. 'Random Gnostic', 'Random Self-Love')
  Daily              Deterministic daily reflective passage for today's date
"""
import argparse
import datetime
import json
import pathlib
import random
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def load_pool():
    pool = []

    # 1. Aligned Greek + English passages from indexes/english.json
    en_idx = json.loads((ROOT / "indexes/english.json").read_text(encoding="utf-8"))
    gx_idx = {e["id"]: e for e in json.loads((ROOT / "indexes/greek_exact.json").read_text(encoding="utf-8"))["aligned_entries"]}
    for e in en_idx["aligned_entries"]:
        g = gx_idx.get(e["id"], {})
        pool.append({
            "collection": e["collection"],
            "tradition": e["collection"].split("-", 1)[1],
            "work": e["work"],
            "chapter": e["chapter"],
            "verse": e["verse"],
            "ref": f"{e['work']} {e['ref']}",
            "edition": f"{e['english_edition']} / {g.get('greek_edition', '')}".strip(" /"),
            "text": e["english"],
            "original": g.get("greek", ""),
            "themes": [t.lower() for t in e.get("themes", [])],
        })

    # 2. Tao Te Ching (Legge PG #216) chapters 1-81 (chapter N, section 1)
    tao_path = ROOT / "05-taoist-chinese/saved/tao-te-ching-legge-pg216.txt"
    if tao_path.exists():
        raw = tao_path.read_text(encoding="utf-8", errors="ignore")
        parts = re.split(r"\n(?=Ch\.\s+\d+\.)", raw)
        for part in parts:
            m = re.match(r"^Ch\.\s+(\d+)\.\s*(.*)", part, re.S)
            if m:
                ch = int(m.group(1))
                body = " ".join(m.group(2).strip().split())
                if body:
                    pool.append({
                        "collection": "05-taoist-chinese",
                        "tradition": "taoist-chinese",
                        "work": "Tao Te Ching",
                        "chapter": ch,
                        "verse": 1,
                        "ref": f"Tao Te Ching {ch}:1",
                        "edition": "James Legge (PG #216, Public Domain)",
                        "text": body[:420] + ("..." if len(body) > 420 else ""),
                        "original": "",
                        "themes": ["creation", "allowing", "nonduality", "the all"],
                    })

    # 3. KJV books (using exact Gutenberg #10 TOC headings so book boundaries are 100% exact)
    kjv_path = ROOT / "01-biblical/saved/kjv-1611/king-james-bible-gutenberg-10.txt"
    if kjv_path.exists():
        lines = kjv_path.read_text(encoding="utf-8", errors="ignore").splitlines()
        # Collect all 66 book headings from Gutenberg #10 TOC (lines 25..95)
        all_headings = set()
        for l in lines[20:96]:
            st = l.strip()
            if st and not st.startswith("***") and st not in ("The Old Testament of the King James Version of the Bible", "The New Testament of the King James Bible"):
                all_headings.add(st)
        short_names = {
            "The Book of Psalms": "Psalms",
            "The Proverbs": "Proverbs",
            "Ecclesiastes": "Ecclesiastes",
            "The Gospel According to Saint John": "John",
            "The Epistle of Paul the Apostle to the Romans": "Romans",
            "The Epistle of Paul the Apostle to the Ephesians": "Ephesians",
        }
        cur_book = None
        buf = []
        def flush_book(bname, blines):
            if not bname or not blines:
                return
            joined = " ".join(x.strip() for x in blines)
            for m in re.finditer(r"(?:^|\s)(\d+):(\d+)\s+(.*?)(?=\s+\d+:\d+\s+|$)", joined):
                ch, v, txt = int(m.group(1)), int(m.group(2)), m.group(3).strip()
                if txt:
                    pool.append({
                        "collection": "01-biblical",
                        "tradition": "biblical",
                        "work": bname,
                        "chapter": ch,
                        "verse": v,
                        "ref": f"{bname} {ch}:{v}",
                        "edition": "King James Version (PG #10, Public Domain)",
                        "text": txt,
                        "original": "",
                        "themes": ["biblical", "divinity within", "self-love", "the kingdom within"],
                    })
        for line in lines[95:]:
            s = line.strip()
            if s.startswith("*** END OF"):
                break
            if s in all_headings:
                flush_book(cur_book, buf)
                cur_book = short_names.get(s)
                buf = []
            elif cur_book:
                buf.append(line)
        flush_book(cur_book, buf)
    return pool


def print_draw(item, header: str, pool_size: int):
    print(f"=== Reflective Reading (Distinct from Textual Research) — {header} ===")
    print(f"Eligible pool size: {pool_size:,}")
    print(f"Chosen Reference:   {item['ref']}  [{item['collection']}]")
    print(f"Edition:            {item['edition']}")
    if item["original"]:
        print(f"Original Greek:     {item['original']}")
    print(f"Passage:            {item['text']}\n")


def main():
    p = argparse.ArgumentParser(description="Number draws and bibliomancy for Καθολικὰ Ἀρχεῖα.")
    p.add_argument("request", help="e.g. '12:12', '12:', ':12', '12', 'Random', 'Random x 3', 'Random Gnostic', 'Daily'")
    p.add_argument("--seed", type=int, default=None, help="Optional RNG seed for reproducible output")
    args = p.parse_args()

    rng = random.Random(args.seed) if args.seed is not None else random.SystemRandom()
    pool = load_pool()
    req = args.request.strip()

    # Exact ch:v, ch:, :v, or single number N (without duplicate weighting)
    m_exact = re.match(r"^(\d{1,2}):(\d{1,2})$", req)
    m_ch = re.match(r"^(\d{1,2}):$", req)
    m_v = re.match(r"^:(\d{1,2})$", req)
    m_one = re.match(r"^(\d{1,2})$", req)

    if m_exact:
        ch, v = int(m_exact.group(1)), int(m_exact.group(2))
        elig = [x for x in pool if x["chapter"] == ch and x["verse"] == v]
        if not elig:
            sys.exit(f"No eligible passages found for exact reference {ch}:{v}.")
        print_draw(rng.choice(elig), f"Exact {ch}:{v}", len(elig))
    elif m_ch:
        ch = int(m_ch.group(1))
        elig = [x for x in pool if x["chapter"] == ch]
        if not elig:
            sys.exit(f"No eligible passages found for chapter {ch}:.")
        print_draw(rng.choice(elig), f"Chapter {ch}:", len(elig))
    elif m_v:
        v = int(m_v.group(1))
        elig = [x for x in pool if x["verse"] == v]
        if not elig:
            sys.exit(f"No eligible passages found for verse :{v}.")
        print_draw(rng.choice(elig), f"Verse :{v}", len(elig))
    elif m_one:
        n = int(m_one.group(1))
        # Match either side (including both) without duplicate weighting
        elig = [x for x in pool if x["chapter"] == n or x["verse"] == n]
        if not elig:
            sys.exit(f"No eligible passages found matching {n} on chapter or verse.")
        print_draw(rng.choice(elig), f"Either Side {n} (no duplicate weighting)", len(elig))
    elif req.lower() == "daily":
        today = datetime.date.today().isoformat()
        drng = random.Random(f"KA-DAILY-{today}")
        print_draw(drng.choice(pool), f"Daily Passage ({today})", len(pool))
    elif req.lower() in ("random x 3", "random × 3", "random x3"):
        by_col = {}
        for x in pool:
            by_col.setdefault(x["collection"], []).append(x)
        cols = list(by_col.keys())
        chosen_cols = rng.sample(cols, min(3, len(cols)))
        print(f"=== Reflective Reading — Random x 3 across {len(chosen_cols)} different traditions ===")
        for idx, col in enumerate(chosen_cols, 1):
            item = rng.choice(by_col[col])
            print_draw(item, f"Draw {idx} ({col})", len(by_col[col]))
    elif req.lower() == "random":
        print_draw(rng.choice(pool), "Blind Random Draw", len(pool))
    elif req.lower().startswith("random "):
        flt = req[7:].strip().lower()
        elig = [
            x for x in pool
            if flt in x["collection"].lower()
            or flt in x["tradition"].lower()
            or flt in x["work"].lower()
            or any(flt in t for t in x["themes"])
        ]
        if not elig:
            sys.exit(f"No locally imported eligible passages matched filter '{req[7:].strip()}'. Check sources/SOURCES.md for imported vs linked-only collections.")
        print_draw(rng.choice(elig), f"Filtered Random ({req[7:].strip()})", len(elig))
    else:
        sys.exit(f"Unrecognized draw request: '{req}'. Try '12:12', '12:', ':12', '12', 'Random', 'Random x 3', 'Random Gnostic', or 'Daily'.")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
