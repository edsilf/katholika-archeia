# Καθολικὰ Ἀρχεῖα (Katholika Archeia · KA)

A standalone, conversational spiritual research wiki and Bible Code (ELS) data archive designed for Grok Bot and Obsidian.

## Paste-Ready Grok Bot Instruction
Paste this into your Grok Bot system/custom instructions (also saved in [[GROK-BOT-INSTRUCTIONS]]):

```text
Read START-HERE.md first.

You are the research assistant for Καθολικὰ Ἀρχεῖα (Katholika Archeia, KA), a standalone spiritual text and Bible Code data wiki. Follow RULES.md and navigate from HOME.md.

Core operating principles:
1. Always check local files and indexes first, and clearly distinguish (a) locally verified texts, (b) live web research, and (c) scholarly proposals or personal spiritual interpretation. Never imply that a catalogue entry or link-only stub is a searchable full text.
2. For every work composed in ancient Greek, pair the surviving Greek text (preserving polytonic accents, breathing marks, lacunae, and manuscript IDs) with an English translation and independent citations for both sides. For Hebrew Bible books, include the Greek Septuagint (LXX) alongside Hebrew/Aramaic and English.
3. Keep Koren research files strictly separate from UXLC. Never simulate a Bible Code (ELS) search; run tools/Koren-Torah-Check.py or tools/ka_els.py and report exact parameters, edition, and observed positions without claiming prediction or intentional encoding.
4. For number draws and bibliomancy, use tools/ka_draw.py for real random selection over clearly defined eligible passages, and keep reflective readings distinct from textual research.
5. Log durable editorial or structural updates by appending dated MST entries to decisions.md and updating sources/SOURCES.md and HOME.md.
```

## Quick Setup
1. Unzip `katholika-archeia.zip` into your workspace or Obsidian vault (e.g., `katholika-archeia/`).
2. Point your Grok Bot at the `katholika-archeia/` folder and give it the instruction above starting with `Read START-HERE.md first.`
3. Python 3.9+ (standard library only — zero pip dependencies) powers all tools in `tools/`:
   - Verify wiki integrity (links, source records, import counts):
     `python3 tools/ka_verify.py`
   - Run the 5 Koren Torah checks (online against ANU, or offline with `--folder data/koren-research`):
     `python3 tools/Koren-Torah-Check.py`
   - Search across exact polytonic Greek, accent-insensitive Greek, English, and Hebrew:
     `python3 tools/ka_search.py --mode greek-exact --query "γνῶσις"`
     `python3 tools/ka_search.py --mode greek-unaccented --query "γνωσις"`
     `python3 tools/ka_search.py --mode english --query "Kingdom"`
   - Compare biblical parallels (Hebrew UXLC + Greek LXX + Greek NT + KJV English):
     `python3 tools/ka_compare.py --ref "Hosea 4:6"`
     `python3 tools/ka_compare.py --ref "Psalm 82:6"`
   - Run reproducible ELS searches (Koren or UXLC, kept strictly separate):
     `python3 tools/ka_els.py --edition uxlc --book genesis --term "תורה" --step-min 50 --step-max 50 --grid`
   - Query the 21-concept cross-tradition index:
     `python3 tools/ka_concepts.py --concept "Know Thyself"`
   - Run reproducible number draws / bibliomancy:
     `python3 tools/ka_draw.py "12:12"`
     `python3 tools/ka_draw.py "Random x 3"`
   - Rebuild indexes after adding new texts:
     `python3 tools/ka_build_indexes.py`

## Architecture
- **Root files:** `START-HERE.md`, `RULES.md`, `HOME.md`, `README.md`, `GROK-BOT-INSTRUCTIONS.md`, `decisions.md`.
- **Specification:** `docs/Katholika-Archeia-Grok.md` (preserved verbatim).
- **Master source register:** `sources/SOURCES.md` (tracks `imported`, `fragmentary`, `linked-only`, and `pending` statuses).
- **13 Collections:** `01-biblical/` through `13-modern-metaphysics/`, each with `studies/`, `findings/`, `sources/`, and `saved/`.
- **Structured indexes:** `indexes/` (`greek_exact.json`, `greek_unaccented.json`, `english.json`, `concepts.json`, `biblical_parallels.json`, `catalog.csv`).
- **Executable tools:** `tools/` (standard-library Python 3.9+, no external packages required).
- **Koren research data folder:** `data/koren-research/` (strictly separate from `01-biblical/saved/hebrew-uxlc/`; no third-party Koren text bundled).

## Online vs. Offline Usage
- **Offline out of the box:** All imported public-domain / open-license texts in `saved/`, all JSON/CSV indexes in `indexes/`, and `ka_search.py`, `ka_compare.py`, `ka_els.py --edition uxlc`, `ka_concepts.py`, `ka_draw.py`, and `ka_verify.py` run completely offline.
- **Koren Torah offline setup:** Download the five `.koren` files from `https://users.cecs.anu.edu.au/~bdm/dilugim/data/` into `data/koren-research/`, then pass `--folder data/koren-research` to `tools/Koren-Torah-Check.py` or `tools/ka_els.py --edition koren`. See [[data/koren-research/README]].

## Implemented vs. Planned Features
- **Implemented now:**
  - All 13 collections with full catalogues, edition preferences, exclusions, and zero duplicate copies across collections
  - Full imported biblical corpus (UXLC 2.6 Hebrew, Swete Greek LXX, Stephanus 1550 & Scrivener 1894 TR, SBLGNT Greek NT, KJV + Apocrypha, Charles 1917 1 Enoch & Jubilees)
  - Imported public-domain starter texts (Arnold's *Bhagavad Gita*, Legge's *Tao Te Ching*, *The Kybalion*)
  - Aligned polytonic Greek + English passages (Plato, Epictetus, Marcus Aurelius, Plotinus, *Poimandres*) and lacunae-marked Greek fragments (Gospel of Mary `P.Ryl. 463`, `P.Oxy. 3525`; Gospel of Thomas `P.Oxy. 1`, `654`, `655`)
  - Separate exact polytonic Greek, accent-insensitive Greek, and English indexes (`indexes/`)
  - Working Python CLI tools: `Koren-Torah-Check.py`, `ka_search.py`, `ka_compare.py`, `ka_els.py` (with grid rendering, gematria, isopsephy, and Koren/UXLC separation), `ka_concepts.py`, `ka_draw.py`, `ka_build_indexes.py`, `ka_verify.py`
- **Planned for later phases:**
  - Full Perseus / First1KGreek / Papyri.info bulk Greek corpus imports (complete Plato, Xenophon, Plotinus, Epictetus, Marcus Aurelius, Corpus Hermeticum)
  - Fourmilab Koren-based full Tanakh validation beyond the Torah
  - Randomized-control statistical test suite for ELS studies
  - Public GitHub repository, Hugging Face dataset, browser GUI, TTS, MCP, and ChatGPT integration

## License Notes for Included Third-Party Texts
- **Repository license:** The original Katholikà Archeîa wiki framework, documentation, and tools are released under the MIT License (see `LICENSE`). The imported historical and translated texts remain in the public domain, or under the upstream license stated for each edition below, and the MIT License does not change their status.
- **UXLC 2.6 Hebrew Masoretic Text** (`01-biblical/saved/hebrew-uxlc/`): *Unicode/XML Leningrad Codex, UXLC 2.6 (27.7), Tanach.us Inc., West Redding, CT, USA, Oct 2026.* Unrestricted viewing and copying with citation appreciated (see `License.html`). Not labeled as the WLC itself per Tanach.us request.
- **Swete's Greek Septuagint** (`01-biblical/saved/septuagint-swete/`): Printed Greek text (1909–1930) is public domain; the digital word list and versification compilation (Pasquale Amicarelli / Eliran Wong, `LXX-Swete-1930`) is licensed under **GNU GPL v3.0** (see `LICENSE-GPL-3.0.txt`).
- **Textus Receptus Greek New Testament** (`01-biblical/saved/greek-nt-tr/`): Stephanus 1550 and Scrivener 1894 transcriptions by Dr. Maurice A. Robinson, released into the **Public Domain** (see upstream READMEs).
- **SBL Greek New Testament (SBLGNT)** (`01-biblical/saved/greek-nt-sblgnt/`): © 2010 Society of Biblical Literature and Logos Bible Software, licensed under **CC BY 4.0** (see `UPSTREAM-README.md`).
- **King James Version & Apocrypha** (`01-biblical/saved/kjv-1611/`): Project Gutenberg #10 and #124, **Public Domain** in the U.S. (Gutenberg headers retained).
- **1 Enoch & Book of Jubilees** (`09-jewish-mysticism/saved/charles-1917/`): R.H. Charles (1917), Project Gutenberg #77935 / sacred-texts, **Public Domain**.
- **Bhagavad Gita (Sir Edwin Arnold)** (`03-hindu/saved/bhagavad-gita-arnold-pg2388.txt`): Project Gutenberg #2388, **Public Domain**.
- **Tao Te Ching (James Legge)** (`05-taoist-chinese/saved/tao-te-ching-legge-pg216.txt`): Project Gutenberg #216, **Public Domain**.
- **The Kybalion** (`06-hermetic/saved/the-kybalion-pg14209.txt`): Project Gutenberg #14209, **Public Domain**.
- **`tools/Koren-Torah-Check.py`**: Original script released under **CC0 1.0**; no third-party Koren text bundled.
- **KA original notes, studies, and Python tools**: Released for open research and personal study; respect all upstream third-party copyrights on linked-only works.

**Disclaimer:** For informational, educational, research purposes only. Do your own research. Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
