#!/usr/bin/env python3
"""Verify internal Obsidian [[links]], source records, import counts, and structural rules for KA."""
import csv
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def main():
    errors = []
    md_files = sorted(ROOT.rglob("*.md"))

    # 1. Verify all Obsidian [[links]]
    link_count = 0
    broken_links = []
    link_re = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]+)?(?:\|[^\]]+)?\]\]")
    for md in md_files:
        text = md.read_text(encoding="utf-8", errors="ignore")
        # Ignore links inside fenced code blocks
        cleaned = re.sub(r"```.*?```", "", text, flags=re.S)
        cleaned = re.sub(r"`[^`]+`", "", cleaned)
        for m in link_re.finditer(cleaned):
            target = m.group(1).strip()
            link_count += 1
            # Resolve relative to root or current folder
            candidates = [
                ROOT / (target if target.endswith(".md") else target + ".md"),
                md.parent / (target if target.endswith(".md") else target + ".md"),
                ROOT / target,
            ]
            if not any(c.exists() for c in candidates):
                broken_links.append((str(md.relative_to(ROOT)), target))

    if broken_links:
        for src, tgt in broken_links:
            errors.append(f"Broken [[link]] in {src}: [[{tgt}]]")

    # 2. Verify indexes/catalog.csv paths and counts
    cat_path = ROOT / "indexes/catalog.csv"
    counts = {"imported": 0, "fragmentary": 0, "linked-only": 0, "pending": 0}
    total_rows = 0
    with cat_path.open(encoding="utf-8") as f:
        for row in csv.DictReader(f):
            total_rows += 1
            st = row["status"]
            if st not in counts:
                errors.append(f"Invalid status '{st}' for {row['id']}")
            else:
                counts[st] += 1
            lp = ROOT / row["local_path"]
            if not lp.exists():
                errors.append(f"Missing local_path for {row['id']}: {row['local_path']}")

    # 3. Verify sources/SOURCES.md status counts match catalog.csv
    sources_txt = (ROOT / "sources/SOURCES.md").read_text(encoding="utf-8")
    for st, cnt in counts.items():
        expected = f"`{st}`** ({cnt})"
        if expected not in sources_txt:
            errors.append(f"SOURCES.md count mismatch for {st}: expected '{expected}'")

    # 4. Verify all 13 collections have studies/, findings/, sources/, saved/
    expected_cols = [
        "01-biblical", "02-gnostic", "03-hindu", "04-buddhist", "05-taoist-chinese",
        "06-hermetic", "07-egyptian", "08-mesopotamian", "09-jewish-mysticism",
        "10-greek-roman-philosophy", "11-esoteric-occult", "12-new-thought", "13-modern-metaphysics",
    ]
    for col in expected_cols:
        for sub in ("studies", "findings", "sources", "saved"):
            if not (ROOT / col / sub).is_dir():
                errors.append(f"Missing folder: {col}/{sub}")

    # 5. Verify zero legal/ or lawful/ folders exist
    for p in ROOT.rglob("*"):
        if p.is_dir() and any(w in p.name.lower() for w in ("legal", "lawful")):
            errors.append(f"Forbidden legal/lawful folder found: {p.relative_to(ROOT)}")

    # 6. Verify Koren and UXLC are strictly separate
    uxlc_dir = ROOT / "01-biblical/saved/hebrew-uxlc"
    if list(uxlc_dir.glob("*.koren")):
        errors.append("Koren .koren files found inside UXLC folder!")

    print(f"Markdown files checked: {len(md_files)}")
    print(f"Internal [[links]] checked: {link_count} (broken: {len(broken_links)})")
    print(f"Catalog entries verified: {total_rows} -> {counts}")
    if errors:
        print("\nVERIFICATION FAILED:")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print("VERIFICATION PASSED: 0 broken links, all catalog paths exist, all status counts match, all 13 collections intact, Koren/UXLC strictly separated.")


if __name__ == "__main__":
    main()
