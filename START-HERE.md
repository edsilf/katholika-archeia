# Start Here — Καθολικὰ Ἀρχεῖα (Katholika Archeia · KA)

**Καθολικὰ Ἀρχεῖα** (*Katholikà Archeîa*, **KA**) is a reusable, conversational spiritual research wiki and Bible Code data archive built for Grok Bot and Obsidian.

**Read this file first.** Every other file in the repository builds on the framework below. Then read [[RULES]] and navigate from [[HOME]].

---

## 1. Purpose
KA brings together world spiritual literature, ancient philosophy, manuscript fragments, language study, comparative concept indexing, reproducible Bible Code (ELS) verification, and reflective passage draws in one structured Markdown + JSON/CSV + Python workspace.

A reader should be able to:
- Open a passage and inspect its original language alongside English;
- Compare Hebrew, Greek Septuagint (LXX), Greek New Testament, Coptic/fragmentary witnesses, and English translations;
- Trace concepts across traditions without collapsing distinct doctrines into one;
- Reproduce a letter sequence (ELS) on verified Hebrew text with transparent parameters;
- Draw a passage by number or blindly for reflection, kept clearly separate from textual research.

## 2. The 13 Collections
KA is organized strictly into 13 spiritual and philosophical collections:
1. [[01-biblical/README|01 · Biblical]]
2. [[02-gnostic/README|02 · Gnostic and Related Writings]]
3. [[03-hindu/README|03 · Hindu]]
4. [[04-buddhist/README|04 · Buddhist]]
5. [[05-taoist-chinese/README|05 · Taoist and Chinese Classics]]
6. [[06-hermetic/README|06 · Hermetic]]
7. [[07-egyptian/README|07 · Egyptian]]
8. [[08-mesopotamian/README|08 · Mesopotamian]]
9. [[09-jewish-mysticism/README|09 · Jewish Mysticism and Related Texts]]
10. [[10-greek-roman-philosophy/README|10 · Greek and Roman Philosophy]]
11. [[11-esoteric-occult/README|11 · Esoteric and Occult]]
12. [[12-new-thought/README|12 · New Thought]]
13. [[13-modern-metaphysics/README|13 · Modern Metaphysics]]

Each collection contains four standard subfolders:
- `studies/` — topic write-ups (one topic per note)
- `findings/` — conclusions linked to primary evidence
- `sources/` — individual source notes, edition details, and cataloguing
- `saved/` — permitted public-domain/open-license full texts, aligned excerpts, or clearly marked link-only stubs

The public baseline omits the Islamic and Sufi collection (including the Quran, Rumi, Ibn Arabi, and *The Conference of the Birds*), while keeping the template extensible so users can add any tradition or book.

## 3. Core Editorial Rule: Ancient Greek + English
- **Pair every work composed in ancient Greek with its surviving Greek text and an English translation wherever available**, across philosophy, Hermetic texts, biblical literature, apocrypha, and fragments. Cite each side independently.
- Retain original spelling, polytonic accents, breathing marks, translator notes, and textual variants, while maintaining a separate accent-insensitive Greek search index.
- For fragmentary Greek works (e.g., Gospel of Mary, Gospel of Thomas), align surviving Greek fragments beside Coptic/English, mark missing material (`[...]` / lacunae) and uncertain readings, and give manuscript identifiers. Never invent missing Greek or count a modern back-translation as an ancient occurrence.
- **Biblical exception:** Include the ancient Greek Septuagint (LXX) alongside Hebrew/Aramaic and English even for books composed in Hebrew, preserving LXX book order, verse numbering differences, and additions.

## 4. Evidence Discipline
Always separate and label:
1. **Locally verified text** — present in `saved/` and searchable via `indexes/` or `tools/` (status: `imported` or `fragmentary`).
2. **External / live search** — retrieved from online references or linked-only sources (status: `linked-only` or `pending`).
3. **Interpretation** — scholarly proposals, comparative readings, or personal spiritual reflections.

Never imply that a catalogue entry or link-only stub is a locally searchable full text.

## 5. Key Files and Tools
- [[RULES]] — numbered operating rules for KA
- [[HOME]] — full wiki index with links to all 13 collections, starter studies, and concepts
- [[sources/SOURCES]] — master source register with licenses, attribution, and import status
- [[decisions]] — append-only dated decision log (MST / America/Denver)
- [[tools/README]] — Python tools for multi-index search, parallel comparison, Bible Code (ELS), concept lookup, number draws, and verification
- [[docs/Katholika-Archeia-Grok]] — original project specification preserved verbatim
