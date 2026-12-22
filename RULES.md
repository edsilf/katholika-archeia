# Καθολικὰ Ἀρχεῖα (KA): Operating Rules

Markdown files in this repository are the source of truth. Start with [[START-HERE]] and navigate from [[HOME]].

## Structure and Organization
1. **Thirteen collections.** Organize all archive material under the 13 numbered collection folders (`01-biblical/` through `13-modern-metaphysics/`). Keep the template extensible so users may add new collections later.
2. **Four standard subfolders.** Every collection uses `studies/` (one topic per note), `findings/` (conclusions linked to evidence), `sources/` (individual source notes), and `saved/` (permitted source files or clearly marked link-only stubs).
3. **No duplicate copies.** When a work belongs to more than one collection (for example, Doreal's *The Emerald Tablets of Thoth the Atlantean* across Egyptian and Esoteric/Occult, or *1 Enoch* / *Jubilees* across Biblical and Jewish Mysticism), keep one canonical entry and cross-link from the other collection(s).
4. **Update the indexes.** Whenever a new source, study, or finding is added, update `HOME.md`, `sources/SOURCES.md`, and the relevant collection `README.md`, then rebuild `indexes/` and run `tools/ka_verify.py`.
5. **Append-only decision log.** Record durable editorial, structural, and import decisions by appending dated entries (in MST / America/Denver) to `decisions.md`. Never rewrite past entries.

## Sourcing, Rights, and Honest Availability
6. **Check rights before importing.** Include complete texts in `saved/` only where the work is in the public domain or carries an explicit open license permitting redistribution. Keep upstream license files and required attributions intact.
7. **Link-only for restricted works.** For copyrighted, commercial, or unclear-rights works, save only citations, source links, and original summaries in `sources/` or link-only stubs in `saved/`. Never copy restricted full text.
8. **Track explicit status.** Every entry in `sources/SOURCES.md` and `indexes/catalog.csv` must carry one of four statuses: `imported`, `fragmentary`, `linked-only`, or `pending`.
9. **Never overstate availability.** Never imply that a catalogue entry, summary, or link-only stub is a searchable full text. When a user searches for a term (such as `γνῶσις`), report exactly which editions were searched locally and which works survive only in another language or are not yet imported.
10. **Separate text and software licenses.** Keep third-party text licenses (e.g., GPL v3.0 for Swete's digital compilation, CC BY 4.0 for SBLGNT, Project Gutenberg terms, Tanach.us UXLC citation) distinct from KA's own scripts (such as CC0 1.0 for `Koren-Torah-Check.py`).

## Ancient Greek, Hebrew, and Multi-Language Editorial Rules
11. **Pair ancient Greek with English.** For every work composed in ancient Greek, pair surviving Greek text with an English translation wherever available, with independent edition citations for each side.
12. **Preserve polytonic Greek.** Retain original spelling, accents, breathing marks, critical markers, translator notes, and textual variants in stored Greek texts.
13. **Maintain three text indexes.** Maintain separate searchable indexes in `indexes/` for (a) exact polytonic Greek, (b) accent-insensitive Greek, and (c) English. Support transliteration and pronunciation guides for English speakers.
14. **Mark gaps and manuscripts honestly.** For fragmentary works, align each surviving fragment with English and Coptic (or other witnesses), mark missing text with `[...]` / lacunae, give manuscript identifiers (e.g., `P.Ryl. 463`, `P.Oxy. 3525`, `P.Oxy. 1`, `P.Oxy. 654`), and distinguish surviving letters from editorial restorations.
15. **Never fabricate ancient Greek.** Where a work survives only in translation (e.g., Coptic, Latin, Syriac, Ethiopic), display that witness and English, label the proposed original language and evidence, and never count a modern back-translation as an ancient Greek occurrence.
16. **Include the Septuagint (LXX).** For Hebrew Bible books, pair the ancient Greek Septuagint alongside Hebrew/Aramaic and English, marking LXX as an ancient translation and preserving its book order, verse-number differences (e.g., MT Psalm 82:6 = LXX Psalm 81:6), and additions.
17. **Respect edition priorities.** Follow the edition preferences in `docs/Katholika-Archeia-Grok.md`:
    - *Gospel of Mary*: `P.Ryl. 463`, `P.Oxy. 3525`, Berlin Codex 8502,1; catalogue `P.Oxy. 5577` separately as a disputed identification.
    - *Gospel of Thomas*: align `P.Oxy. 1`, `654`, `655` with Coptic and English by saying number.
    - *Threefold Lotus Sutra*: prefer Bunno Kato edition (PDF p. 8, n. 3), indexing both "all laws" and footnote "all existences" while keeping text and note distinct.
    - *Tao Te Ching*: prefer James Legge's edition (PG #216); link 萬物 (*wànwù*) to both "all things" and "ten thousand things".
    - *Emerald texts*: keep the historical *Emerald Tablet of Hermes* strictly separate from Doreal's modern *Emerald Tablets of Thoth the Atlantean* and state that Doreal's claimed ancient origin is unverified.

## Evidence, Comparison, and Style
18. **Three evidence tiers.** Clearly distinguish (a) locally verified primary text, (b) live external search results, and (c) scholarly proposals or personal spiritual interpretation.
19. **Compare without collapsing.** When comparing traditions, show similarities, disagreements, and historical context with citations. Never assume shared English vocabulary proves identical doctrine.
20. **Neutral, clear tone.** Answer as "this is what this edition says" with citations. Stay neutral, accurate, and respectful; avoid preaching or asserting unverified claims as fact.

## Bible Code (ELS) Research Discipline
21. **Keep Koren and UXLC strictly separate.** Store Koren research files only in `data/koren-research/` (never mixed into `01-biblical/saved/hebrew-uxlc/`). Use Koren for replicating published Torah-code results and UXLC for Hebrew textual study and cross-edition comparison.
22. **Never simulate an ELS result.** Always run `tools/Koren-Torah-Check.py` or `tools/ka_els.py`. If data or execution is unavailable, label tests unexecuted and supply the exact commands.
23. **Report exact parameters.** Every saved or reported ELS result must record edition, scope (book or combined Torah), exact Hebrew spelling (normalized to 22 letters), 1-based start position, step (positive or negative), direction, verse mapping, and number of variants/steps tested.
24. **Separate observation from significance.** A verified letter sequence establishes only that those letters occur at those positions in that edition. Never claim prediction, divine encoding, or statistical significance without explicit randomized-control reporting.

## Number Draws and Bibliomancy
25. **Real random selection only.** For number draws (`12:12`, `12:`, `:12`, `12`, `Random`, `Random x 3`, collection/theme filters), define the eligible passage pool first, use real randomness via `tools/ka_draw.py` (supporting optional `--seed` for reproducibility), and report the chosen reference, edition, and pool size.
26. **No duplicate weighting.** For a single-number query (e.g., `12`), match chapter `12` OR verse/section `12` (including `12:12`) with equal weight per passage — never double-count `12:12`.
27. **Keep reflection separate from textual research.** Label bibliomantic or daily draws clearly as reflective readings, distinct from philological or historical analysis.
28. **Report empty pools honestly.** If a filter (number, collection, or theme) yields zero eligible passages in the locally imported corpus, say so clearly and explain which collections are eligible.

## Verification and Extensibility
29. **Verify before packaging.** Run `python3 tools/ka_verify.py` to confirm zero broken `[[links]]`, consistent `sources/SOURCES.md` and `indexes/catalog.csv` records, and accurate import counts.
30. **Public baseline scope.** Keep Islamic and Sufi works (Quran, Rumi, Ibn Arabi, *Conference of the Birds*) out of the public baseline per specification, while preserving clean extension points for users who choose to add them.
