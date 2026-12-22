#!/usr/bin/env python3
"""Καθολικὰ Ἀρχεῖα | Koren Torah letter and verse checker. Python 3.9+, no dependencies.

Run python3 Koren-Torah-Check.py to retrieve the five McKay research files from
Australian National University into memory and verify the examples. For offline
use, save all five .koren files in one folder and run with --folder PATH.
No third-party text is bundled. Original script released under CC0 1.0.
Sources and method:
  https://users.cecs.anu.edu.au/~bdm/dilugim/data/
  https://users.cecs.anu.edu.au/~bdm/dilugim/MC.html
  https://torahcodex.com/guides/skips
  https://ccat.sas.upenn.edu/~jtigay/codetext.html

Examples:
  python3 Koren-Torah-Check.py --book genesis --term תורה --step 50
  python3 Koren-Torah-Check.py --term "יצחק רבין" --step 4772
  python3 Koren-Torah-Check.py --term "ןיבר קחצי" --step -4772
All positions are 1-based. A step is the difference between positions.
Final forms are folded into the 22-letter alphabet. Use the edition's spelling.
A match is a sequence of letters. This tool does not test statistical significance.
"""
import argparse
from bisect import bisect_right
from hashlib import sha256
from pathlib import Path
import re
import sys
from urllib.request import urlopen

BASE = "https://users.cecs.anu.edu.au/~bdm/dilugim/data/"
BOOKS = dict(genesis=78064, exodus=63529, leviticus=44790, numbers=63530, deuteronomy=54892)
# Fingerprint of the five concatenated 22-symbol transliterations, no whitespace.
DIGEST = "5f375dc60f36a31155a25ca345aeb9900eb17c7be414c9858bda5ff12bf4bf1d"
MC = ")BGDHWZX+YKLMNS(PCQR$T"
HE = "אבגדהוזחטיכלמנסעפצקרשת"
DECODE = str.maketrans(MC, HE)
FINALS = str.maketrans("ךםןףץ", "כמנפצ")


def load(folder):
    pieces, starts, refs, bounds = [], [], [], {}
    offset = 0
    for number, (book, size) in enumerate(BOOKS.items(), 1):
        name = book + ".koren"
        if folder:
            raw = (folder / name).read_bytes()
        else:
            with urlopen(BASE + name, timeout=25) as response:
                raw = response.read(500000)
        first = offset
        previous = (1, 0)
        for line in raw.decode("ascii").splitlines():
            if not line.strip():
                continue
            b, c, v, words = line.split(None, 3)
            # Multi-digit references have their digits in reverse order.
            ch, verse = int(c[::-1]), int(v[::-1])
            pc, pv = previous
            if int(b) != number or (ch, verse) not in ((pc, pv), (pc, pv+1), (pc+1, 1)):
                raise ValueError(f"Unexpected verse numbering in {name} at {ch}:{verse}")
            if (ch, verse) != previous:
                starts.append(offset)
                refs.append(f"{book.title()} {ch}:{verse}")
            previous = ch, verse
            # Symbols ) ( + $ are real Hebrew letters in this dataset.
            letters = "".join(words.split())
            if not letters or set(letters).difference(MC):
                raise ValueError(f"Unexpected character in {name} at {ch}:{verse}")
            pieces.append(letters)
            offset += len(letters)
        if offset - first != size:
            raise ValueError(f"{name} has {offset-first:,} letters, expected {size:,}")
        bounds[book] = first, offset
    stream = "".join(pieces)
    if sha256(stream.encode("ascii")).hexdigest() != DIGEST:
        raise ValueError("Source letter sequence differs from the checked ANU transcription.")
    bounds["torah"] = 0, offset
    return stream.translate(DECODE), bounds, starts, refs


def normalize(term):
    term = re.sub(r"[\s\u0591-\u05bf\u05c1-\u05c2\u05c4-\u05c5\u05c7]", "", term)
    term = term.translate(FINALS)
    if not term or set(term).difference(HE):
        raise ValueError("Use Hebrew letters for --term. Spaces and vowel marks are optional.")
    return term


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--folder", type=Path, help="Read the five downloaded .koren files locally.")
    p.add_argument("--book", choices=["torah", *BOOKS], default="torah")
    p.add_argument("--term", help="Optional Hebrew text to find at the specified step.")
    p.add_argument("--step", type=int, help="Signed distance between letters. Can be negative.")
    args = p.parse_args()
    if (args.term is None) != (args.step is None) or args.step == 0:
        p.error("Use --term and a nonzero --step together.")
    text, bounds, starts, refs = load(args.folder)
    def ref(i):
        return refs[bisect_right(starts, i)-1]
    print(f"Verified all five books, {len(text):,} letters, {len(refs):,} verses.")
    for scope, start, step, term in [
        ("genesis", 6, 50, "תורה"),
        ("exodus", 8, 50, "תורה"),
        ("leviticus", 2, 8, "יהוה"),
        ("torah", 254246, 4772, "יצחק רבין"),
        ("torah", 259009, 1, "רוצח אשר ירצח"),
    ]:
        target = normalize(term)
        pos = [bounds[scope][0] + start - 1 + j*step for j in range(len(target))]
        if "".join(text[i] for i in pos) != target:
            raise ValueError(f"Check failed for {term}")
        print(f"PASS  {scope.title()}  {term}  start {start:,}  step {step:+,}")
        print("      " + "  ".join(f"{i+1} ({ref(i)})" for i in pos))
    if ref(259018 - 1) != "Deuteronomy 4:42":
        raise ValueError("Verse map mismatch.")
    print("The last two sequences intersect in Deuteronomy 4:42 at Torah letter 259,018.")
    if args.term is None:
        return
    target = normalize(args.term)
    left, right = bounds[args.book]
    step = args.step
    span = step * (len(target)-1)
    first, stop = left - min(0, span), right - max(0, span)
    total = 0
    for start in range(first, stop):
        if text[start] == target[0] and all(text[start+j*step] == char for j, char in enumerate(target)):
            total += 1
            if total <= 30:
                print(f"Match {total}, {args.book} position {start-left+1}, Torah positions and verses")
                print("  ".join(f"{i+1} ({ref(i)})" for i in (start+j*step for j in range(len(target)))))
    print(f"Total matches at step {step:+,} in {args.book}: {total} (showing up to 30).")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        main()
    except (OSError, ValueError) as error:
        sys.exit(f"Cannot verify data: {error}\nCheck the five files at {BASE} and use --folder PATH for offline use.")
