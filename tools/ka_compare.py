#!/usr/bin/env python3
"""Parallel passage comparison for Καθολικὰ Ἀρχεῖα (KA).

Compares locally verified Hebrew (UXLC 2.6), Ancient Greek Septuagint (Swete LXX),
Greek New Testament (SBLGNT & Stephanus 1550 TR), and English (KJV), OR displays
aligned Greek + English passages from philosophy, Hermeticism, and Gnostic fragments.
"""
import argparse
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

OT_BOOKS = {
    "genesis": ("Genesis.txt", "Genesis", "The First Book of Moses: Called Genesis"),
    "exodus": ("Exodus.txt", "Exodus", "The Second Book of Moses: Called Exodus"),
    "leviticus": ("Leviticus.txt", "Leviticus", "The Third Book of Moses: Called Leviticus"),
    "numbers": ("Numbers.txt", "Numbers", "The Fourth Book of Moses: Called Numbers"),
    "deuteronomy": ("Deuteronomy.txt", "Deuteronomy", "The Fifth Book of Moses: Called Deuteronomy"),
    "psalm": ("Psalms.txt", "Psalms", "The Book of Psalms"),
    "psalms": ("Psalms.txt", "Psalms", "The Book of Psalms"),
    "hosea": ("Hosea.txt", "Hosea", "Hosea"),
    "isaiah": ("Isaiah.txt", "Isaiah", "The Book of the Prophet Isaiah"),
    "job": ("Job.txt", "Job", "The Book of Job"),
}

NT_BOOKS = {
    "matthew": ("Matt.txt", "Matt", "Matthew", "The Gospel According to Saint Matthew"),
    "mark": ("Mark.txt", "Mark", "Mark", "The Gospel According to Saint Mark"),
    "luke": ("Luke.txt", "Luke", "Luke", "The Gospel According to Saint Luke"),
    "john": ("John.txt", "John", "John", "The Gospel According to Saint John"),
    "romans": ("Rom.txt", "Rom", "Romans", "The Epistle of Paul the Apostle to the Romans"),
    "ephesians": ("Eph.txt", "Eph", "Ephesians", "The Epistle of Paul the Apostle to the Ephesians"),
    "colossians": ("Col.txt", "Col", "Colossians", "The Epistle of Paul the Apostle to the Colossians"),
    "1 timothy": ("1Tim.txt", "1Tim", "1 Timothy", "The First Epistle of Paul the Apostle to Timothy"),
}


def get_uxlc(fname: str, ch: int, v: int) -> str:
    p = ROOT / "01-biblical/saved/hebrew-uxlc" / fname
    cur_ch = None
    for line in p.read_text(encoding="utf-8").splitlines():
        m = re.search(r"Chapter\s+(\d+)", line)
        if m:
            cur_ch = int(m.group(1))
        if cur_ch == ch:
            clean = line.replace("\u202b", "").replace("\u202c", "").replace("\u202a", "").replace("\u00a0", " ")
            vm = re.match(r"^\s*(\d+)\s*׃\s*(\d+)\s+(.*)$", clean)
            if vm and int(vm.group(1)) == v and int(vm.group(2)) == ch:
                return vm.group(3).strip()
    return "(not found in local UXLC)"


def get_lxx(book_marker: str, ch: int, v: int) -> str:
    p = ROOT / "01-biblical/saved/septuagint-swete/swete-lxx-greek.txt"
    in_book = False
    target = f"{ch}:{v} "
    for line in p.read_text(encoding="utf-8").splitlines():
        if line.startswith("===== "):
            in_book = (book_marker in line)
        elif in_book and line.startswith(target):
            return line[len(target):].strip()
    return "(not found in local Swete LXX)"


def get_sbl(fname: str, abbr: str, ch: int, v: int) -> str:
    p = ROOT / "01-biblical/saved/greek-nt-sblgnt" / fname
    prefix = f"{abbr} {ch}:{v}\t"
    for line in p.read_text(encoding="utf-8").splitlines():
        if line.startswith(prefix):
            return line.split("\t", 1)[1].strip()
    return "(not found in local SBLGNT)"


def get_tr(book_title: str, ch: int, v: int) -> str:
    p = ROOT / "01-biblical/saved/greek-nt-tr/stephanus-1550-greek.txt"
    in_book = False
    target = f"{ch}:{v} "
    for line in p.read_text(encoding="utf-8").splitlines():
        if line.startswith("===== "):
            in_book = (book_title in line)
        elif in_book and line.startswith(target):
            return line[len(target):].strip()
    return "(not found in local Stephanus 1550 TR)"


def get_kjv(kjv_heading: str, ch: int, v: int) -> str:
    p = ROOT / "01-biblical/saved/kjv-1611/king-james-bible-gutenberg-10.txt"
    lines = p.read_text(encoding="utf-8", errors="ignore").splitlines()
    # Skip Gutenberg TOC (body starts at line 100)
    body = lines[95:]
    in_book = False
    book_lines = []
    for line in body:
        s = line.strip()
        if not in_book:
            if s == kjv_heading:
                in_book = True
            continue
        # Stop if next book heading (title-like line after blank lines with no verse ref)
        if book_lines and s and s in (
            "The First Book of Moses: Called Genesis", "The Second Book of Moses: Called Exodus",
            "The Third Book of Moses: Called Leviticus", "The Fourth Book of Moses: Called Numbers",
            "The Fifth Book of Moses: Called Deuteronomy", "The Book of Psalms", "The Book of Job",
            "The Book of the Prophet Isaiah", "Hosea", "Joel", "The Proverbs", "Ecclesiastes",
            "The Gospel According to Saint Matthew", "The Gospel According to Saint Mark",
            "The Gospel According to Saint Luke", "The Gospel According to Saint John",
            "The Epistle of Paul the Apostle to the Romans", "The Epistle of Paul the Apostle to the Ephesians",
            "The Epistle of Paul the Apostle to the Colossians", "The First Epistle of Paul the Apostle to Timothy",
        ) and s != kjv_heading:
            break
        book_lines.append(line)
    joined = " ".join(l.strip() for l in book_lines)
    m = re.search(rf"(?:^|\s){ch}:{v}\s+(.*?)(?=\s+\d+:\d+\s+|$)", joined)
    return m.group(1).strip() if m else "(not found in local KJV)"


def compare_biblical(ref: str):
    m = re.match(r"^(.+?)\s+(\d+):(\d+)$", ref.strip())
    if not m:
        sys.exit(f"Could not parse biblical reference: {ref}")
    book_key = m.group(1).strip().lower()
    ch, v = int(m.group(2)), int(m.group(3))

    if book_key in OT_BOOKS:
        uxlc_f, lxx_b, kjv_h = OT_BOOKS[book_key]
        lxx_ch = ch - 1 if (book_key in ("psalm", "psalms") and 10 <= ch <= 113) else ch
        print(f"=== Biblical Parallel: {m.group(1).strip()} {ch}:{v} ===")
        print(f"[Hebrew — UXLC 2.6, 01-biblical/saved/hebrew-uxlc/{uxlc_f}]")
        print(f"  {get_uxlc(uxlc_f, ch, v)}")
        lxx_note = f" (LXX numbering: {lxx_ch}:{v})" if lxx_ch != ch else ""
        print(f"[Ancient Greek Septuagint (ancient translation) — Swete LXX{lxx_note}]")
        print(f"  {get_lxx(lxx_b, lxx_ch, v)}")
        print(f"[English — KJV, Project Gutenberg #10]")
        print(f"  {get_kjv(kjv_h, ch, v)}")
    elif book_key in NT_BOOKS:
        sbl_f, abbr, tr_b, kjv_h = NT_BOOKS[book_key]
        print(f"=== Biblical Parallel: {m.group(1).strip()} {ch}:{v} ===")
        print(f"[Ancient Greek — SBLGNT (polytonic, CC BY 4.0)]")
        print(f"  {get_sbl(sbl_f, abbr, ch, v)}")
        print(f"[Ancient Greek — Stephanus 1550 Textus Receptus (PD)]")
        print(f"  {get_tr(tr_b, ch, v)}")
        print(f"[English — KJV, Project Gutenberg #10]")
        print(f"  {get_kjv(kjv_h, ch, v)}")
    else:
        sys.exit(f"Book '{m.group(1)}' not in quick-compare map. Supported OT: {', '.join(sorted(OT_BOOKS))}; NT: {', '.join(sorted(NT_BOOKS))}.")


def compare_work(work_query: str):
    gx = json.loads((ROOT / "indexes/greek_exact.json").read_text(encoding="utf-8"))["aligned_entries"]
    en = {e["id"]: e for e in json.loads((ROOT / "indexes/english.json").read_text(encoding="utf-8"))["aligned_entries"]}
    q = work_query.lower()
    matched = [e for e in gx if q in e["work"].lower() or q in e["id"].lower()]
    if not matched:
        sys.exit(f"No aligned Greek+English entries matched '{work_query}'.")
    for e in matched:
        ee = en[e["id"]]
        lac = " [FRAGMENT WITH LACUNAE MARKED]" if e["has_lacunae"] else ""
        print(f"=== {e['work']} ({e['ref']}){lac} ===")
        print(f"Manuscript / Witness: {e['manuscript']}")
        print(f"[Greek — {e['greek_edition']}]")
        print(f"  {e['greek']}")
        print(f"[English — {ee['english_edition']}]")
        print(f"  {ee['english']}")
        print(f"Study note: {e['source_file']}\n")


def main():
    p = argparse.ArgumentParser(description="Compare parallel passages in Καθολικὰ Ἀρχεῖα.")
    group = p.add_mutually_exclusive_group(required=True)
    group.add_argument("--ref", help="Biblical reference, e.g. 'Hosea 4:6' or 'Psalm 82:6' or 'Ephesians 3:6'")
    group.add_argument("--work", help="Aligned Greek+English work query, e.g. 'Epictetus', 'Gospel of Mary', 'Gospel of Thomas', 'Poimandres'")
    args = p.parse_args()
    if args.ref:
        compare_biblical(args.ref)
    else:
        compare_work(args.work)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
