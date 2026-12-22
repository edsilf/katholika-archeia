# Καθολικὰ Ἀρχεῖα

**Katholikà Archeîa · KA**  
ΚΑΘΟΛΙΚΑ ΑΡΧΕΙΑ  
Suggested repository name `katholika-archeia`

## Brief for Grok

Build a reusable, conversational spiritual research wiki in the style of the [American National Data Wiki](https://github.com/edsilf/ANDW). Combine the spiritual library and the Bible Code Data Wiki in a single template. A reader should be able to open a passage, inspect its original language, compare interpretations, reproduce a letter sequence, or draw a passage for reflection. Start with the bot and downloadable data. A graphical interface can come later.

This is the planned public catalogue. Check each edition before including its full text. The accompanying Python checker already works on the five Koren Torah books. The checker and this brief do not contain the full library.

## Editorial rule for Greek and English

**Pair every work composed in ancient Greek with its surviving Greek text and an English translation wherever available.** Apply this rule across the entire archive, including philosophy, Hermetic texts, biblical literature, apocrypha and individual fragments. For a work written in Greek, offer an English and Greek view of the same passage, with independent edition citations for each side.

- Retain original spelling, accents, breathing marks, translator notes and textual variants. Create a separate accent-insensitive search index. Support transliteration and a pronunciation guide for English speakers.
- If Greek survives only in fragments, display each fragment beside the matching English passage. Mark missing material and uncertain readings. Give manuscript identifiers and distinguish surviving letters, editorial restorations and modern reconstructions.
- Where only a translation survives, show that language and English. Label the proposed original language and the evidence for it. Never invent a missing Greek passage or count a modern back-translation as an ancient occurrence.
- **Biblical exception.** Include the ancient Greek Septuagint alongside the Hebrew or Aramaic and English even where the work was first composed in another language. Mark the Septuagint as an ancient translation where appropriate. Preserve its book order, differing verse numbers and additions. For the New Testament, display Greek and English by default.
- For other languages, include English and the original or earliest surviving text whenever available. Track Sanskrit, Pali, Classical Chinese, Coptic, Latin, Egyptian hieroglyphs and other source scripts as appropriate.

## Public baseline of 13 collections

| # | Collection | Works, authors and editions |
|---|---|---|
| 1 | Biblical | Hebrew Bible or Tanakh, Torah as a separately searchable subset, Koren and UXLC Hebrew texts, Swete’s Septuagint, Greek New Testament including Stephanus 1550 and Scrivener 1894 Textus Receptus editions, SBLGNT for comparison, King James Version and biblical Apocrypha. |
| 2 | Gnostic and related writings | Gospels of Mary, Thomas, Philip and Judas, Pistis Sophia, and the Nag Hammadi Library. Index each tractate and manuscript separately. |
| 3 | Hindu | Bhagavad Gita, Upanishads, Vedas, Yoga Sutras of Patanjali and Ashtavakra Gita. |
| 4 | Buddhist | The Threefold Lotus Sutra, Dhammapada, Heart Sutra, Diamond Sutra and Tibetan Book of the Dead. |
| 5 | Taoist and Chinese classics | Tao Te Ching, Zhuangzi, Liezi, The Secret of the Golden Flower and the Yellow Emperor’s Internal Classic (Huangdi Neijing), including Suwen and Lingshu. |
| 6 | Hermetic | Corpus Hermeticum, Poimandres, The Divine Pymander, surviving Hermetic fragments and excerpts, the Emerald Tablet of Hermes and The Kybalion. Link overlapping texts and their translations. |
| 7 | Egyptian | Egyptian Book of the Dead, including the Papyrus of Ani, Pyramid Texts and Coffin Texts. Cross-reference Doreal’s work under modern esotericism. |
| 8 | Mesopotamian | Epic of Gilgamesh, Enuma Elish and Atrahasis. |
| 9 | Jewish mysticism and related texts | Zohar, Sefer Yetzirah, 1 Enoch and Jubilees. Link surviving ancient Greek witnesses where relevant. |
| 10 | Greek and Roman philosophy | Socrates through Plato and Xenophon, their available Greek corpora, Plotinus’s Enneads, Epictetus’s Discourses, Enchiridion and fragments, Marcus Aurelius’s Meditations, Pythagorean Golden Verses and fragments. Pair Greek with English throughout. |
| 11 | Esoteric and occult | Helena Blavatsky’s The Secret Doctrine, Aleister Crowley’s The Book of the Law and Doreal’s The Emerald Tablets of Thoth the Atlantean. Keep one entry for Doreal linked from both collections. |
| 12 | New Thought | Works and lectures by Neville Goddard, William Walker Atkinson, Joseph Murphy and Wallace D. Wattles. Include Ralph Waldo Emerson as a related philosophical reference. |
| 13 | Modern metaphysics | Seth through Jane Roberts, Abraham through Esther Hicks, Bashar through Darryl Anka, Crimson Circle teachings of Adamus, Tobias and Kuthumi, Kryon through Lee Carroll, and Mooji. Use original summaries and source references where full texts lack permission. |

The public baseline omits the Islamic and Sufi collection, including the Quran, Rumi, Ibn Arabi and The Conference of the Birds. Keep the template extensible so users can add any tradition or book.

## Edition and manuscript priorities

- **Gospel of Mary.** Include P.Ryl. 463 and P.Oxy. 3525 in Greek, Berlin Codex 8502,1 in Coptic, and an English alignment with missing pages marked. Catalogue P.Oxy. 5577 separately as a disputed identification.
- **Gospel of Thomas.** Align the [Greek fragments](https://www.agraphos.com/thomas/greek/) P.Oxy. 1, 654 and 655 with the Coptic and English by saying number. Check the evidence separately for Philip, Judas, Pistis Sophia and each Nag Hammadi tractate.
- **Threefold Lotus Sutra.** Include the Sutra of Innumerable Meanings, the Sutra of the Lotus Flower of the Wonderful Law and the Sutra of Meditation on the Bodhisattva Universal Virtue. Prefer the [Bunno Kato edition, PDF page 8, note 3](https://www.trituetubi.com/wp-content/uploads/2019/09/The-Threefold-Lotus-Su%CC%84tra.pdf#page=8). Index both “all laws” and the footnote’s alternative “all existences.” Keep the distinction between the printed text and the note.
- **Tao Te Ching.** Prefer [James Legge’s edition](https://www.gutenberg.org/ebooks/216). Chapter 1 has “Mother of all things.” Link 萬物 (wànwù) to both “all things” and “ten thousand things.”
- **Additional reading.** List [Tao I — The Way of All Life by Master Zhi Gang Sha](https://www.simonandschuster.com/books/Tao-I/Zhi-Gang-Sha/9781501115264) as a contemporary recommendation.
- **Emerald texts.** Keep the historical Emerald Tablet of Hermes distinct from [Doreal’s modern esoteric work](https://caliaac.org/emerald_tablets.pdf). Explain that the latter’s claimed ancient origin is unverified.

## Bible Code research module

### Working component

`Koren-Torah-Check.py` uses Python 3.9 or later and the standard library. It reads the [five Koren research files at ANU](https://users.cecs.anu.edu.au/~bdm/dilugim/data/) or a local folder containing those files. It validates the source letter sequence and maps positions back to verses. It supports a Hebrew term and one specified positive or negative step for the Torah or one book.

| Test | Scope | Start | Step | Expected result |
|---|---|---:|---:|---|
| Torah | Genesis | 6 | +50 | תורה |
| Torah | Exodus | 8 | +50 | תורה |
| Divine name | Leviticus | 2 | +8 | יהוה |
| Yitzhak Rabin | Combined Torah | 254,246 | +4,772 | יצחק רבין |
| Intersecting phrase | Combined Torah | 259,009 | +1 | רוצח אשר ירצח |

Count from one. The combined stream has 304,805 letters in 5,847 verses. The last two sequences cross at Torah position 259,018 in Deuteronomy 4:42. The step is the distance between selected positions. It is independent of the display width. The successful checks establish that those letters occur at those positions. They do not establish prediction or intentional encoding.

```sh
python3 Koren-Torah-Check.py
python3 Koren-Torah-Check.py --book genesis --term תורה --step 50
python3 Koren-Torah-Check.py --term "יצחק רבין" --step 4772
```

If the environment cannot run code, supply reproducible commands and label results unexecuted. Never simulate a search result. For offline use, add `--folder PATH` after downloading the five ANU files.

### Planned additions

1. Keep **Koren** for replication and **UXLC** for Hebrew study and comparison. Build separate matrices for each book, the Torah and the entire Tanakh. Validate the [Fourmilab Koren-based Tanakh](https://www.fourmilab.ch/etexts/www/hebrew/Bible/) separately beyond the Torah.
2. Preserve the displayed source. In a separate letter stream, remove spacing, punctuation and pointing, normalize final forms, and map each letter to its source verse. Record the handling of written and read variants, edition, book order and boundaries.
3. Search forward and backward over configurable step ranges. Accept Hebrew or English queries, offer alternate Hebrew spellings and meanings, and record the exact spelling selected. Add Hebrew gematria and Greek isopsephy.
4. Render adjustable grids, highlight multiple terms and intersections, and report proximity. Support English explanations of Hebrew matches. Record start, step, width, direction, verse range and source edition for every saved result.
5. Preload published examples with citations and replication status. Start with the checks above and [published research lists](https://users.cecs.anu.edu.au/~bdm/codes/statsci/data.html). Keep reported, reproduced and unconfirmed claims distinct.
6. Compare editions and randomized controls. Report how many words, spelling variants, step sizes and positions were tried. Distinguish the observed match from any interpretation of its significance.

## Search, study and reflection

- **Direct lookup.** Find a book, passage, phrase, author, period, original word, root, Strong’s number, numerical value, topic, code or saved discovery. Display surrounding context and links to parallel passages.
- **Language study.** Show source script, transliteration, pronunciation, lemma, morphology, grammatical case, etymology, possible meanings, literal English gloss and published translation. Mark editorial notes, disputed readings, gaps and dating questions. Distinguish an English word match from an original Greek word match.
- **Comparative research.** Show similarities, disagreements and historical context with citations. Compare traditions without assuming that similar vocabulary proves the same doctrine. Keep quotations, textual evidence, scholarly proposals and personal spiritual interpretations distinct.
- **Starter studies.** Hosea 4:6, Psalm 82:6 and John 10:34, Ephesians 3:6 and 3:11, Greek genitive and dative constructions, θεοσέβεια and εὐσέβεια, Χριστός and anointing, the old and new self, Adam and Christ, Christ within, and γνῶθι σαυτόν. Offer alternate readings with their grammatical evidence.
- **Concept index.** I AM, Know Thyself, gnosis, consciousness, divinity within, self-love, sovereignty, nonduality, creation, desire, allowing, attachment, presence, the observer, emptiness, enlightenment, realization, divine feminine and masculine, As Above So Below, the Kingdom Within and the All.

### Number draws and bibliomancy

Provide two optional one- or two-digit fields separated by a colon. Keep ordinary direct references available for longer chapter and verse numbers. Define eligible passages before drawing, use a real random selection, and show the chosen reference and edition.

| Request | Action |
|---|---|
| `12:12` | Draw an exact chapter and verse match from eligible books. |
| `12:` or `:12` | Constrain only the chapter or only the verse. |
| `12` | Match either side, including a match on both sides, without duplicate weighting. |
| `Random` or `Random × 3` | Draw blindly or choose three different traditions when available. |
| `Random Gnostic` or `Random Self-Love` | Filter by collection or theme. |

Include a daily passage, random book or author, question-based draws, numerical correspondences and optional Arcana Canvas pairings. Use a work’s native saying, chapter, section or aphorism numbers. Explain when a filter has no eligible matches. Keep reflective readings separate from textual research.

## Sources, rights and delivery

1. Inventory reusable material from ANDW first. Index work, edition, author, translator, date, language, manuscript, passage ID, source link, license, required credits and text availability. Record which materials were actually imported.
2. Include complete public-domain or appropriately licensed editions under their individual terms. For free-to-read material with unclear redistribution rights and for commercial works, include citations, source links and original summaries. Verify translations, annotations and digital transcriptions independently. Keep the software license separate.
3. Start Greek sourcing with [Perseus](https://github.com/PerseusDL/canonical-greekLit), [First Thousand Years of Greek](https://github.com/OpenGreekAndLatin/First1KGreek), [Greek Wikisource](https://el.wikisource.org/) and [Papyri.info](https://papyri.info/). Check [Swete](https://github.com/nathans/lxx-swete), [Stephanus](https://github.com/byztxt/greektext-stephens), [Scrivener](https://github.com/byztxt/greektext-scrivener) and [SBLGNT](https://github.com/Faithlife/SBLGNT). Other starting editions include [The Kybalion](https://www.gutenberg.org/ebooks/14209) and [Arnold’s Bhagavad Gita](https://www.gutenberg.org/ebooks/2388).
4. Use modular Markdown for the Grok Bot and Obsidian, JSON and CSV for structured data and indexes, and separate executable research tools. Plan a GitHub repository, Hugging Face dataset and downloadable offline collections. Offer ANDW TTS, a browser interface, MCP and ChatGPT integration as later options.
5. Test the Greek rule with a philosophical passage, a Greek fragment with gaps, and a Hebrew verse with a Septuagint parallel. A user asking where γνῶσις occurs should see which Greek editions were actually searched and which passages survive only in another language.
