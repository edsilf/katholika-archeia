#!/usr/bin/env python3
"""Reproducible Bible Code (ELS), Hebrew Gematria, and Greek Isopsephy tool for Καθολικὰ Ἀρχεῖα (KA).

Keeps Koren research files strictly separate from UXLC 2.6.
Never simulates results. Reports exact edition, scope, normalized 22-letter spelling,
1-based start, step, direction, verse mapping, and count of steps/positions tested.
"""
import argparse
from bisect import bisect_right
import importlib.util
import pathlib
import re
import sys
import unicodedata

ROOT = pathlib.Path(__file__).resolve().parent.parent
FINALS = str.maketrans("ךםןףץ", "כמנפצ")
HE_LETTERS = set("אבגדהוזחטיכלמנסעפצקרשת")

HE_GEMATRIA = {
    "א": 1, "ב": 2, "ג": 3, "ד": 4, "ה": 5, "ו": 6, "ז": 7, "ח": 8, "ט": 9,
    "י": 10, "כ": 20, "ך": 20, "ל": 30, "מ": 40, "ם": 40, "נ": 50, "ן": 50,
    "ס": 60, "ע": 70, "פ": 80, "ף": 80, "צ": 90, "ץ": 90,
    "ק": 100, "ר": 200, "ש": 300, "ת": 400,
}

GR_ISOPSEPHY = {
    "α": 1, "β": 2, "γ": 3, "δ": 4, "ε": 5, "ϛ": 6, "ζ": 7, "η": 8, "θ": 9,
    "ι": 10, "κ": 20, "λ": 30, "μ": 40, "ν": 50, "ξ": 60, "ο": 70, "π": 80, "ϟ": 90,
    "ρ": 100, "σ": 200, "ς": 200, "τ": 300, "υ": 400, "φ": 500, "χ": 600, "ψ": 700, "ω": 800, "ϡ": 900,
}

TORAH_UXLC = [
    ("genesis", "Genesis.txt"),
    ("exodus", "Exodus.txt"),
    ("leviticus", "Leviticus.txt"),
    ("numbers", "Numbers.txt"),
    ("deuteronomy", "Deuteronomy.txt"),
]


def normalize_hebrew(term: str) -> str:
    clean = "".join(ch for ch in term.translate(FINALS) if ch in HE_LETTERS)
    if len(clean) < 2:
        raise ValueError("Hebrew search term must contain at least 2 Hebrew letters.")
    return clean


def load_uxlc_torah():
    pieces, starts, refs, bounds = [], [], [], {}
    offset = 0
    uxlc_dir = ROOT / "01-biblical/saved/hebrew-uxlc"
    for book, fname in TORAH_UXLC:
        first = offset
        p = uxlc_dir / fname
        cur_ch = None
        for line in p.read_text(encoding="utf-8").splitlines():
            m = re.search(r"Chapter\s+(\d+)", line)
            if m:
                cur_ch = int(m.group(1))
                continue
            if cur_ch is None:
                continue
            clean = line.replace("\u202b", "").replace("\u202c", "").replace("\u202a", "").replace("\u00a0", " ")
            vm = re.match(r"^\s*(\d+)\s*׃\s*(\d+)\s+(.*)$", clean)
            if not vm:
                continue
            verse_num = int(vm.group(1))
            body = vm.group(3)
            # Remove parashah markers (isolated פ / ס at end) and keep Hebrew consonants folded to 22-letter alphabet
            body = re.sub(r"\s+[פס]\s*$", "", body)
            letters = "".join(ch for ch in body.translate(FINALS) if ch in HE_LETTERS)
            if letters:
                starts.append(offset)
                refs.append(f"{book.title()} {cur_ch}:{verse_num}")
                pieces.append(letters)
                offset += len(letters)
        bounds[book] = (first, offset)
    bounds["torah"] = (0, offset)
    return "".join(pieces), bounds, starts, refs


def load_koren_torah(folder):
    spec = importlib.util.spec_from_file_location("koren_checker", ROOT / "tools/Koren-Torah-Check.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.load(pathlib.Path(folder) if folder else None)


def render_grid(text: str, positions, width: int):
    pos_set = set(positions)
    lo = max(0, min(positions) - width)
    hi = min(len(text), max(positions) + width + 1)
    # Align grid start to row boundary relative to first hit
    row_start = max(0, min(positions) - (width // 2))
    print(f"\n--- ELS Matrix Grid (width={width}, highlighted in [brackets]) ---")
    idx = row_start
    rows_printed = 0
    while idx < hi and rows_printed < 12:
        row_end = min(len(text), idx + width)
        cells = []
        for i in range(idx, row_end):
            cells.append(f"[{text[i]}]" if i in pos_set else f" {text[i]} ")
        print(f"{idx+1:7d}: " + "".join(cells))
        idx = row_end
        rows_printed += 1


def compute_gematria(text: str):
    total = sum(HE_GEMATRIA.get(c, 0) for c in text)
    breakdown = [(c, HE_GEMATRIA[c]) for c in text if c in HE_GEMATRIA]
    print(f"Hebrew Gematria for '{text}': {total}")
    print("  Letters: " + " + ".join(f"{c}({v})" for c, v in breakdown))


def compute_isopsephy(text: str):
    nfd = unicodedata.normalize("NFD", text)
    stripped = "".join(c for c in nfd if unicodedata.category(c) != "Mn").lower()
    total = sum(GR_ISOPSEPHY.get(c, 0) for c in stripped)
    breakdown = [(c, GR_ISOPSEPHY[c]) for c in stripped if c in GR_ISOPSEPHY]
    print(f"Greek Isopsephy for '{text}': {total}")
    print("  Letters: " + " + ".join(f"{c}({v})" for c, v in breakdown))


def main():
    p = argparse.ArgumentParser(description="Reproducible ELS, Gematria, and Isopsephy tool (KA).")
    p.add_argument("--edition", choices=["koren", "uxlc"], default="uxlc", help="Edition (strictly separate: koren vs uxlc)")
    p.add_argument("--koren-folder", help="Local folder with the 5 .koren files (only for --edition koren)")
    p.add_argument("--book", choices=["genesis", "exodus", "leviticus", "numbers", "deuteronomy", "torah"], default="genesis")
    p.add_argument("--term", help="Hebrew term to search")
    p.add_argument("--step-min", type=int, default=50)
    p.add_argument("--step-max", type=int, default=50)
    p.add_argument("--limit", type=int, default=10)
    p.add_argument("--grid", action="store_true", help="Render an ELS matrix grid for the first match")
    p.add_argument("--width", type=int, default=25, help="Display width for --grid (independent of step)")
    p.add_argument("--gematria", help="Compute standard Hebrew gematria for a Hebrew string")
    p.add_argument("--isopsephy", help="Compute standard Greek isopsephy for a Greek string")
    args = p.parse_args()

    if args.gematria:
        compute_gematria(args.gematria)
    if args.isopsephy:
        compute_isopsephy(args.isopsephy)
    if not args.term:
        if not args.gematria and not args.isopsephy:
            p.error("Provide --term, --gematria, or --isopsephy.")
        return

    target = normalize_hebrew(args.term)
    if args.edition == "koren":
        text, bounds, starts, refs = load_koren_torah(args.koren_folder)
        ed_label = "Koren Torah (ANU McKay 5-book stream, strictly separate from UXLC)"
    else:
        text, bounds, starts, refs = load_uxlc_torah()
        ed_label = "UXLC 2.6 Torah (01-biblical/saved/hebrew-uxlc/, strictly separate from Koren)"

    ref_of = lambda i: refs[bisect_right(starts, i) - 1]
    left, right = bounds[args.book]
    steps = [s for s in range(args.step_min, args.step_max + 1) if s != 0]
    if not steps:
        sys.exit("Step range must contain at least one non-zero integer.")

    matches = []
    positions_tested = 0
    for step in steps:
        span = step * (len(target) - 1)
        first = left - min(0, span)
        stop = right - max(0, span)
        if stop <= first:
            continue
        positions_tested += (stop - first)
        for start in range(first, stop):
            if text[start] == target[0] and all(text[start + j * step] == ch for j, ch in enumerate(target)):
                pos = [start + j * step for j in range(len(target))]
                matches.append((step, start - left + 1, pos))

    print(f"Edition: {ed_label}")
    print(f"Scope: {args.book.title()} ({right - left:,} letters; full Torah stream {len(text):,} letters)")
    print(f"Query: '{args.term}' -> normalized 22-letter '{target}' (len={len(target)})")
    print(f"Steps tested: {len(steps)} ({args.step_min:+,} to {args.step_max:+,}) | Start positions tested: {positions_tested:,}")
    print(f"Total matches found: {len(matches)} (showing up to {args.limit})")

    for idx, (step, book_pos, pos) in enumerate(matches[:args.limit], 1):
        direction = "forward" if step > 0 else "backward"
        print(f"  Match {idx}: {args.book} start={book_pos:,} | Torah start={pos[0]+1:,} | step={step:+,} ({direction})")
        print("    " + "  ".join(f"{i+1} ({ref_of(i)})" for i in pos))

    if args.grid and matches:
        render_grid(text, matches[0][2], args.width)

    print("\nNote: An observed letter sequence establishes only that those letters occur at those positions in this edition; it does not establish prediction or intentional encoding.")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
