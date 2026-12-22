# Καθολικὰ Ἀρχεῖα (KA) — Decision Log

Append-only log of durable editorial, structural, and sourcing decisions. All dates and times in MST (America/Denver, UTC-7).

---

## 2026-12-22 (Tuesday, MST) — Initial Repository Build
- **Repository created** in the `katholika-archeia/` folder from the attached `Katholika-Archeia-Grok.md` specification and `Koren-Torah-Check.py` checker (both recovered verbatim into `docs/Katholika-Archeia-Grok.md` and `tools/Koren-Torah-Check.py`).
- **Structure ruling:** Organized strictly into the 13 numbered spiritual and philosophical collection folders (`01-biblical/` through `13-modern-metaphysics/`), each with `studies/`, `findings/`, `sources/`, and `saved/`. Structural conventions (Markdown, Obsidian `[[links]]`, append-only `decisions.md`, master `sources/SOURCES.md`) mirror ANDW, while keeping zero legal/lawful folders, terminology, or personal material in KA.
- **ANDW biblical inventory & import:** Audited the American National Data Wiki (ANDW) read-only. Reused permitted public-domain and open-license biblical editions (UXLC 2.6 Hebrew, Swete's Greek LXX GPL v3.0, Stephanus 1550 & Scrivener 1894 TR Greek NT, KJV + Apocrypha PG #10/#124, Charles 1917 1 Enoch & Jubilees) with all upstream licenses preserved and without modifying ANDW. Placed 1 Enoch and Jubilees canonically in `09-jewish-mysticism/saved/charles-1917/` and cross-linked from `01-biblical/` to avoid duplicate copies.
- **Additional open-license / public-domain imports:** Added SBLGNT Greek NT (CC BY 4.0, polytonic Greek, 27 books) to `01-biblical/saved/greek-nt-sblgnt/`, Sir Edwin Arnold's *Bhagavad Gita* (PG #2388) to `03-hindu/saved/`, James Legge's *Tao Te Ching* (PG #216) to `05-taoist-chinese/saved/`, and *The Kybalion* (PG #14209) to `06-hermetic/saved/`.
- **Greek + English alignment & fragments:** Created aligned polytonic Greek + English study texts for Greek philosophy (Plato, Epictetus, Marcus Aurelius, Plotinus), Hermeticism (*Poimandres* CH I), and lacunae-marked Greek fragments for *Gospel of Mary* (`P.Ryl. 463`, `P.Oxy. 3525`, Berlin Codex 8502,1; `P.Oxy. 5577` catalogued separately as disputed) and *Gospel of Thomas* (`P.Oxy. 1`, `654`, `655`).
- **Koren Torah live verification:** Executed `tools/Koren-Torah-Check.py` online against ANU (`https://users.cecs.anu.edu.au/~bdm/dilugim/data/`). All 5 checks passed (304,805 letters, 5,847 verses, SHA-256 `5f375dc60f36a31155a25ca345aeb9900eb17c7be414c9858bda5ff12bf4bf1d`, intersection at Torah letter 259,018 in Deuteronomy 4:42). Kept `data/koren-research/` strictly separate from `01-biblical/saved/hebrew-uxlc/` and did not bundle third-party Koren files.
- **Public baseline exclusion:** Omitted Islamic and Sufi texts (Quran, Rumi, Ibn Arabi, *Conference of the Birds*) per specification while keeping the 13-collection layout extensible.

---

## 2026-12-22 (Tuesday, MST) — Pending Public-Domain Import Pass
- **Authorization:** The owner approved importing all cleanly public-domain / open-license works among the 22 catalog entries that were marked pending, rebuilding the indexes, re-verifying, and refreshing the release ZIP. GitHub and Dropbox were not touched. No Firecrawl was used.
- **Result:** 20 of the 22 pending entries are now imported; B-003 moved to linked-only; H-005 stays pending. Catalog totals are now 67 entries: imported 32, fragmentary 10, linked-only 24, pending 1.
- **Imported (canonical saved/ folder only, no duplicates):**
  - G-006 Pistis Sophia, G. R. S. Mead (1921), sacred-texts bulk text, public domain.
  - H-002 Upanishads, F. Max Muller, SBE 1 (1879) and SBE 15 (1884), sacred-texts bulk texts, public domain.
  - H-003 Vedas, R. T. H. Griffith translations of all four Vedas: Rig Veda (all 1,028 hymns, assembled from sacred-texts pages and ordered by the legacy rvBBHHH numbering), White Yajurveda (1899), Samaveda (1895), Atharva Veda (1895-96). Keith's Taittiriya Samhita not included.
  - H-004 Yoga Sutras, Charles Johnston (1912), PG #2526.
  - BU-002 Dhammapada, F. Max Muller, PG #2017.
  - BU-003 Heart Sutra, larger and smaller, F. Max Muller, SBE 49 (1894), sacred-texts pages.
  - BU-004 Diamond Sutra, William Gemmell (1912), PG #64623. The previously cited PG #64072 is an unrelated book and was corrected.
  - T-002 Zhuangzi, James Legge, SBE 39-40 (1891), Books I-XXXIII, assembled from sacred-texts pages; the Tao Teh King portion of SBE 39 and the SBE 40 appendices were left out.
  - T-003 Liezi, Lionel Giles (1912), sacred-texts pages.
  - HE-002 Divine Pymander, John Everard (1650) in W. W. Westcott's 1894 reprint, Internet Archive OCR (all 17 books).
  - HE-003 Hermetic excerpts and fragments, G. R. S. Mead, Thrice-Greatest Hermes vol. III (1906), Internet Archive OCR. Nag Hammadi Codex VI is not included.
  - E-001 Book of the Dead, E. A. Wallis Budge, Theban Recension, extracted from PG #28282 (Egyptian Literature, ed. Epiphanius Wilson) with the Gutenberg header and license kept. The previously cited PG #7145 is Budge's 1920 descriptive volume, not the translation.
  - E-002 Pyramid Texts, Samuel A. B. Mercer (1952), vol. 1 complete translation, sacred-texts pages; sacred-texts reports the U.S. copyright was not renewed.
  - M-001 Gilgamesh, Jastrow & Clay, An Old Babylonian Version of the Gilgamesh Epic (copyright 1920), PG #11000. Scope is the Old Babylonian version, not the Standard Babylonian 12-tablet epic.
  - M-002 Enuma Elish, L. W. King, The Seven Tablets of Creation (1902), sacred-texts bulk text.
  - JM-002 Sefer Yetzirah, W. W. Westcott, 2nd edition (1893), English Wikisource proofread text.
  - EO-001 The Secret Doctrine, vols. 1-2, PG #54824 and #54488. The Gutenberg text is the 1893 third and revised edition, not the 1888 first edition.
  - NT-002 Atkinson, nine Project Gutenberg titles (#1570, #13402, #13656, #13407, #12480, #22739, #41478, #42055, #41838). The Kybalion remains only in 06-hermetic.
  - NT-004 Wattles, PG #59844, #33917, #76483. The Science of Being Great was not found on Project Gutenberg.
  - NT-005 Emerson, Essays First Series PG #2944, Essays Second Series PG #2945, Nature PG #29433.
- **Not imported:** B-003 Fourmilab Koren-based Tanakh is now linked-only, because Fourmilab publishes no explicit open redistribution license; it stays separate from UXLC, and the stub records attribution and retrieval notes. H-005 Ashtavakra Gita stays pending, because no clean public-domain English text was found: Gutenberg has none, Wikisource has no English translation, and the 1904 Baijnath OCR on Internet Archive is heavily garbled.
- **Indexes:** tools/ka_build_indexes.py now lists all 37 newly imported text files in the English searched_full_corpora list (44 files total), and greek_exact.json, greek_unaccented.json, english.json, concepts.json, and catalog.csv were rebuilt.
- **Boundaries:** No legal/ or lawful/ folders. the ANDW files, the crypto brain files, and STAGE2-OPTC-7CAND were left untouched.

---

## 2026-12-22 (Tuesday, MST) — Pre-Publication Cleanup
- **Name:** Per the owner's clarification, the project is called Katholikà Archeîa in English on purpose. The parenthetical English gloss that translated the Greek name was removed from the title and intro lines in README.md, START-HERE.md, HOME.md, GROK-BOT-INSTRUCTIONS.md, and docs/Katholika-Archeia-Grok.md.
- **Empty folders restored:** Eight empty collection folders (studies/ in 03-hindu, 07-egyptian, 08-mesopotamian, 09-jewish-mysticism, 11-esoteric-occult, 12-new-thought, 13-modern-metaphysics, and saved/ in 10-greek-roman-philosophy) were missing after 12:09 MST, which made tools/ka_verify.py fail. They were recreated with a `.keep` placeholder (the same convention ANDW uses) so they survive git and zip packaging.
- **Release files:** Added `.gitignore` (`__pycache__/`, `*.pyc`, `.DS_Store`) and an MIT `LICENSE` matching the other public brain templates, with a note that imported historical texts remain in the public domain or under their stated upstream licenses. Removed `tools/__pycache__/`.
- **Public scrub:** Replaced local box paths (`/workspace/...`) in README.md, decisions.md, and sources/SOURCES.md with neutral folder or project names, and replaced the owner's first name in the import-pass authorization line with "The owner".
- **Verification:** tools/ka_verify.py passes (0 broken links, catalog 67: imported 32, fragmentary 10, linked-only 24, pending 1).
