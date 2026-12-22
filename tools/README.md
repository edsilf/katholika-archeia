# Tools — Καθολικὰ Ἀρχεῖα (KA)

Return to [[HOME]] | [[README]].

All tools require **Python 3.9+** and use the **Python standard library only** (zero external dependencies).

## Implemented Tools
1. **`tools/Koren-Torah-Check.py`** (verbatim recovered reference, CC0 1.0):
   - Validates the five ANU McKay Koren Torah `.koren` files (304,805 letters, 5,847 verses, SHA-256 verified) and runs the 5 reference ELS checks.
   - Online: `python3 tools/Koren-Torah-Check.py`
   - Offline: `python3 tools/Koren-Torah-Check.py --folder data/koren-research`
2. **`tools/ka_build_indexes.py`**:
   - Builds `indexes/greek_exact.json`, `indexes/greek_unaccented.json`, `indexes/english.json`, and `indexes/concepts.json`.
3. **`tools/ka_search.py`**:
   - Multi-index search across `greek-exact`, `greek-unaccented`, `english`, and `hebrew`, always reporting which editions were searched locally and which works survive only in another language or are not yet imported.
4. **`tools/ka_compare.py`**:
   - Side-by-side comparison for biblical parallels (`--ref "Hosea 4:6"`, `--ref "Psalm 82:6"`, `--ref "Ephesians 3:6"`) and aligned Greek+English philosophy, Hermetic, and Gnostic fragment passages (`--work "Epictetus"`, `--work "Gospel of Mary"`, `--work "Gospel of Thomas"`).
5. **`tools/ka_els.py`**:
   - Reproducible ELS search keeping `--edition koren` strictly separate from `--edition uxlc`, with configurable step ranges, matrix `--grid` rendering, Hebrew `--gematria`, and Greek `--isopsephy`.
6. **`tools/ka_concepts.py`**:
   - Queries the 21-concept cross-tradition index (`--list` or `--concept "Know Thyself"`).
7. **`tools/ka_draw.py`**:
   - Reproducible number-draw and bibliomancy tool (`12:12`, `12:`, `:12`, `12`, `Random`, `Random x 3`, `Random <Filter>`, `Daily`).
8. **`tools/ka_verify.py`**:
   - Verifies all internal Obsidian `[[links]]`, `indexes/catalog.csv` paths, `sources/SOURCES.md` import counts, 13-collection folder integrity, and Koren/UXLC separation.

## Planned Additions (Not Yet Implemented)
- Fourmilab Koren-based full Tanakh validation beyond the five Torah books
- Automated randomized-control ELS statistical testing suite
- Bulk Perseus / First1KGreek TEI-XML importer for complete ancient Greek corpora
- Optional browser GUI, TTS integration, and MCP server wrapper
