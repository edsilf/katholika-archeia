# Indexes — Καθολικὰ Ἀρχεῖα (KA)

Return to [[HOME]] | [[tools/README]].

## Files
- `greek_exact.json` — Exact polytonic Greek aligned passages (preserving accents, breathing marks, and lacunae) + manifest of locally imported polytonic Greek corpora (Swete LXX, SBLGNT).
- `greek_unaccented.json` — Accent-insensitive Greek index covering all aligned Greek entries plus Swete LXX, SBLGNT, Stephanus 1550 TR, and Scrivener 1894 TR.
- `english.json` — English aligned passages, editorial aliases (Bunno Kato's "all laws"/"all existences"; Legge's 萬物 "all things"/"ten thousand things"), and manifest of locally imported English full texts.
- `concepts.json` — 21 core concepts mapped across collections, original-language terms, and local studies.
- `catalog.csv` — Machine-readable flat catalogue of all 67 named works/editions and their verified availability statuses (`imported`, `fragmentary`, `linked-only`, `pending`).

Rebuild JSON indexes at any time with:
```sh
python3 tools/ka_build_indexes.py
```
