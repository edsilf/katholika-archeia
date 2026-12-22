# Master Source Register — Καθολικὰ Ἀρχεῖα (KA)

Return to [[HOME]] | [[START-HERE]] | [[RULES]].

This register tracks every catalogued work, edition, attribution, license, source URL, and local availability status across all 13 collections.

## Status Summary (Verified Count: 67 catalogued entries)
- **`imported`** (32): Full public-domain or open-license text stored locally in `saved/` and locally searchable.
- **`fragmentary`** (10): Surviving ancient Greek/source fragments or starter aligned passages stored locally with gaps/manuscripts marked.
- **`linked-only`** (24): Citations, source links, and original summaries only (copyrighted, restricted, or externally hosted research files). **Not** a locally searchable full text.
- **`pending`** (1): Public-domain or open-license edition identified and queued for future full-text import. **Not** yet locally searchable.

## Reusable Biblical Materials Inventory (from ANDW, read-only audit 2026-12-22)
The following permitted public-domain and open-license biblical editions were inventoried in the American National Data Wiki (ANDW) (read-only) and copied cleanly into KA without altering ANDW and without any ANDW legal/lawful framing:
1. **UXLC 2.6 Hebrew Masoretic Text** (Tanach.us Inc., 43 files, 5.9 MB) → `01-biblical/saved/hebrew-uxlc/` (`imported`)
2. **Swete's Greek Septuagint 1930** (GPL v3.0 digital compilation, 7.4 MB) → `01-biblical/saved/septuagint-swete/` (`imported`)
3. **Stephanus 1550 & Scrivener 1894 Textus Receptus Greek NT** (Public Domain, Dr. Maurice A. Robinson, 3.1 MB) → `01-biblical/saved/greek-nt-tr/` (`imported`)
4. **KJV + Apocrypha / Deuterocanonical Books** (Project Gutenberg #10 & #124, Public Domain, 5.1 MB) → `01-biblical/saved/kjv-1611/` (`imported`)
5. **R. H. Charles 1917 *1 Enoch* (PG #77935) & *Book of Jubilees*** (Public Domain, 708 KB) → `09-jewish-mysticism/saved/charles-1917/` (`imported`, cross-linked from `01-biblical/`)

*(Not copied from ANDW: all legal/lawful studies, statutes, court filings, Black's Law Dictionary, Gibson's Chancery, and personal notes.)*

---

## Complete Catalogue by Collection

### [[01-biblical/README|01-biblical — Biblical]]

| ID | Work | Author / Edition | Language | Status | License | Source |
|---|---|---|---|---|---|---|
| B-001 | Hebrew Bible / Tanakh (Torah searchable separately) | Traditional / Masoretic; Unicode/XML Leningrad Codex, UXLC 2.6 (Build 27.7, Oct 2026) | Hebrew / Aramaic | `imported` | Unrestricted viewing/copying (Tanach.us Inc.; citation appreciated) | [Link](https://tanach.us/) |
| B-002 | Koren Torah Research Files (5 books) | Koren Publishers / Brendan McKay transcription; ANU McKay .koren 22-symbol stream (304,805 letters, 5,847 verses) | Hebrew (22-letter transliteration) | `linked-only` | Research files hosted at ANU; no third-party text bundled | [Link](https://users.cecs.anu.edu.au/~bdm/dilugim/data/) |
| B-003 | Fourmilab Koren-based Tanakh | John Walker / Fourmilab; Fourmilab Hebrew Bible (John Walker), based on the Koren Tanach via Steve Gross transliteration | Hebrew | `linked-only` | No explicit open redistribution license found on Fourmilab; not bundled | [Link](https://www.fourmilab.ch/etexts/www/hebrew/Bible/) |
| B-004 | Septuagint (LXX) — Old Testament in Greek | H. B. Swete (ed.); Swete 1909–1930; digital compilation LXX-Swete-1930 (Amicarelli / Eliran Wong) | Ancient Greek (polytonic) | `imported` | Printed text Public Domain; digital compilation GNU GPL v3.0 | [Link](https://github.com/eliranwong/LXX-Swete-1930) |
| B-005 | Greek New Testament — Stephanus 1550 (Textus Receptus) | Robert Estienne (Stephanus); Stephanus 1550 (Maurice A. Robinson transcription) | Ancient Greek (unaccented textonly) | `imported` | Public Domain | [Link](https://github.com/byztxt/greektext-stephens) |
| B-006 | Greek New Testament — Scrivener 1894 (Textus Receptus) | F. H. A. Scrivener; Scrivener 1894 (Maurice A. Robinson transcription) | Ancient Greek (unaccented textonly) | `imported` | Public Domain | [Link](https://github.com/byztxt/greektext-scrivener) |
| B-007 | Greek New Testament — SBLGNT | Michael W. Holmes (ed.); SBL Greek New Testament (2010) | Ancient Greek (polytonic) | `imported` | CC BY 4.0 (SBL & Logos Bible Software) | [Link](https://github.com/Faithlife/SBLGNT) |
| B-008 | King James Version (KJV) Bible | KJV Translators (1611/1769); Project Gutenberg eBook #10 | English | `imported` | Public Domain (U.S.; Gutenberg header retained) | [Link](https://www.gutenberg.org/ebooks/10) |
| B-009 | Biblical Apocrypha / Deuterocanonical Books | KJV Apocrypha Translators; Project Gutenberg eBook #124 | English | `imported` | Public Domain (U.S.; Gutenberg header retained) | [Link](https://www.gutenberg.org/ebooks/124) |

### [[02-gnostic/README|02-gnostic — Gnostic and Related Writings]]

| ID | Work | Author / Edition | Language | Status | License | Source |
|---|---|---|---|---|---|---|
| G-001 | Gospel of Mary (P.Ryl. 463, P.Oxy. 3525, BG 8502,1) | Anonymous (2nd c. CE); Aligned Greek fragments (P.Ryl. 463, P.Oxy. 3525) + Coptic BG 8502,1 reference + English | Ancient Greek (fragmentary) / Coptic / English | `fragmentary` | Public-domain Greek papyrus transcriptions & original alignment notes | [Link](https://papyri.info/) |
| G-002 | P.Oxy. 5577 (Disputed Gospel of Mary Identification) | Anonymous; Catalogue entry — disputed identification | Ancient Greek (fragmentary) | `linked-only` | Catalogued separately per editorial rule | [Link](https://papyri.info/) |
| G-003 | Gospel of Thomas (P.Oxy. 1, 654, 655 + NHC II,2) | Attributed to Didymos Judas Thomas; Aligned Greek fragments (P.Oxy. 1, 654, 655) with Coptic NHC II,2 & English by saying number | Ancient Greek (fragmentary) / Coptic / English | `fragmentary` | Public-domain Greek papyrus transcriptions & original alignment notes | [Link](https://www.agraphos.com/thomas/greek/) |
| G-004 | Gospel of Philip | Valentinian school (2nd–3rd c. CE); Nag Hammadi Codex II,3 (survives only in Coptic; proposed Greek original) | Coptic / English | `linked-only` | External reference; full public-domain translation not bundled | [Link](https://gnosis.org/naghamm/gop.html) |
| G-005 | Gospel of Judas | Sethian Gnostic circle (2nd c. CE); Codex Tchacos (survives only in Coptic; proposed Greek original) | Coptic / English | `linked-only` | Modern translations copyrighted; summary & citation only | [Link](https://www.nationalgeographic.com/) |
| G-006 | Pistis Sophia | Anonymous (3rd–4th c. CE); G. R. S. Mead translation (1921), sacred-texts bulk plain text | Coptic / English | `imported` | Public Domain (U.S.; published 1921; sacred-texts PD note retained) | [Link](https://archive.sacred-texts.com/chr/ps/ps.txt) |
| G-007 | Nag Hammadi Library (NHC I–XIII) | Various ancient authors; Indexed by tractate and codex (NHC I–XIII) | Coptic / English | `linked-only` | Modern English translations (Robinson/Meyer) copyrighted; catalogued by tractate | [Link](https://gnosis.org/naghamm/nhl.html) |

### [[03-hindu/README|03-hindu — Hindu]]

| ID | Work | Author / Edition | Language | Status | License | Source |
|---|---|---|---|---|---|---|
| H-001 | Bhagavad Gita (The Song Celestial) | Vyasa (traditional); trans. Sir Edwin Arnold; Project Gutenberg eBook #2388 | English (Sanskrit original pending) | `imported` | Public Domain (U.S.; Gutenberg header retained) | [Link](https://www.gutenberg.org/ebooks/2388) |
| H-002 | Principal Upanishads | Vedic sages; F. Max Muller, The Upanishads, Sacred Books of the East vols. 1 (1879) & 15 (1884), sacred-texts bulk plain text | Sanskrit / English | `imported` | Public Domain (U.S.; sacred-texts PD note retained) | [Link](https://archive.sacred-texts.com/hin/sbe01/sbe01.txt) |
| H-003 | The Vedas (Rigveda, Yajurveda, Samaveda, Atharvaveda) | Vedic rishis; R. T. H. Griffith: Rig Veda (2nd ed., 1896), White Yajurveda (1899), Samaveda (1895), Atharva Veda (1895-96); sacred-texts | Vedic Sanskrit / English | `imported` | Public Domain (U.S.; published before 1923) | [Link](https://sacred-texts.com/book/the-rig-veda) |
| H-004 | Yoga Sutras of Patanjali | Patanjali; Charles Johnston translation (1912), Project Gutenberg eBook #2526 | Sanskrit / English | `imported` | Public Domain (U.S.; Gutenberg header and license retained) | [Link](https://www.gutenberg.org/ebooks/2526) |
| H-005 | Ashtavakra Gita | Attributed to Sage Ashtavakra; Public-domain / open-license Sanskrit + English (none cleanly fetched yet) | Sanskrit / English | `pending` | Check translator license before full import | [Link](https://en.wikisource.org/wiki/Ashtavakra_Gita) |

### [[04-buddhist/README|04-buddhist — Buddhist]]

| ID | Work | Author / Edition | Language | Status | License | Source |
|---|---|---|---|---|---|---|
| BU-001 | The Threefold Lotus Sutra | Kumārajīva (Chinese); trans. Bunnō Katō, Yoshirō Tamura, Kōjirō Miyasaka; Bunnō Katō edition (PDF p. 8, note 3 preferred) | Sanskrit / Classical Chinese / English | `linked-only` | Copyrighted translation (Kosei Publishing); citation & original study notes only | [Link](https://www.trituetubi.com/wp-content/uploads/2019/09/The-Threefold-Lotus-Su%CC%84tra.pdf#page=8) |
| BU-002 | Dhammapada | Pali Canon (Khuddaka Nikaya); F. Max Muller translation, Sacred Books of the East vol. 10 (1881), Project Gutenberg eBook #2017 | Pali / English | `imported` | Public Domain (U.S.; Gutenberg header and license retained) | [Link](https://www.gutenberg.org/ebooks/2017) |
| BU-003 | Heart Sutra (Prajñāpāramitāhṛdaya) | Mahayana Prajnaparamita tradition; F. Max Muller translation, Buddhist Mahayana Texts, Sacred Books of the East vol. 49 (1894); larger and smaller versions; sacred-texts | Sanskrit / Classical Chinese / English | `imported` | Public Domain (U.S.; published 1894) | [Link](https://sacred-texts.com/book/buddhist-mahayana-texts/the-smaller-pragna-paramita-hridaya-sutra) |
| BU-004 | Diamond Sutra (Vajracchedikā Prajñāpāramitā) | Mahayana Prajnaparamita tradition; William Gemmell translation (London, 1912), Project Gutenberg eBook #64623 | Sanskrit / Classical Chinese / English | `imported` | Public Domain (U.S.; Gutenberg header and license retained) | [Link](https://www.gutenberg.org/ebooks/64623) |
| BU-005 | Tibetan Book of the Dead (Bardo Thödol) | Attributed to Padmasambhava / Karma Lingpa; Reference catalogue (Evans-Wentz 1927 / modern editions) | Tibetan / English | `linked-only` | Check edition copyright before any import | [Link](https://archive.org/) |

### [[05-taoist-chinese/README|05-taoist-chinese — Taoist and Chinese Classics]]

| ID | Work | Author / Edition | Language | Status | License | Source |
|---|---|---|---|---|---|---|
| T-001 | Tao Te Ching | Laozi; trans. James Legge (1891); Project Gutenberg eBook #216 (preferred edition) | Classical Chinese / English | `imported` | Public Domain (U.S.; Gutenberg header retained) | [Link](https://www.gutenberg.org/ebooks/216) |
| T-002 | Zhuangzi (Chuang Tzu) | Zhuang Zhou; James Legge translation, Sacred Books of the East vols. 39-40 (1891), The Writings of Kwang-dze; sacred-texts | Classical Chinese / English | `imported` | Public Domain (U.S.; published 1891) | [Link](https://archive.sacred-texts.com/tao/sbe39/index.htm) |
| T-003 | Liezi | Attributed to Lie Yukou; Lionel Giles translation, Taoist Teachings from the Book of Lieh Tzu (Wisdom of the East, 1912); sacred-texts | Classical Chinese / English | `imported` | Public Domain (U.S.; published 1912) | [Link](https://sacred-texts.com/book/taoist-teachings-translated-from-the-book-of-lieh-tzu) |
| T-004 | The Secret of the Golden Flower (Taiyi Jinhua Zongzhi) | Attributed to Lü Dongbin; trans. Richard Wilhelm / Thomas Cleary; Reference catalogue | Classical Chinese / English | `linked-only` | Modern English translations copyrighted; summary & citation only | [Link](https://archive.org/) |
| T-005 | Yellow Emperor's Internal Classic (Huangdi Neijing: Suwen & Lingshu) | Han-era medical compilation; Suwen (Basic Questions) & Lingshu (Spiritual Pivot) | Classical Chinese / English | `linked-only` | Modern scholarly translations copyrighted; Chinese text public domain | [Link](https://ctext.org/huangdi-neijing) |
| T-006 | Tao I — The Way of All Life (Contemporary Recommendation) | Master Zhi Gang Sha; Simon & Schuster (ISBN 9781501115264) | English | `linked-only` | Copyrighted; recommendation & link only | [Link](https://www.simonandschuster.com/books/Tao-I/Zhi-Gang-Sha/9781501115264) |

### [[06-hermetic/README|06-hermetic — Hermetic]]

| ID | Work | Author / Edition | Language | Status | License | Source |
|---|---|---|---|---|---|---|
| HE-001 | Corpus Hermeticum & Poimandres (CH I) | Attributed to Hermes Trismegistus; Aligned polytonic Greek starter (CH I.1–6, 12, 21) + G. R. S. Mead (1906) English | Ancient Greek (polytonic) / English | `fragmentary` | Public Domain (Mead 1906 & pre-1928 Greek editions) | [Link](https://github.com/OpenGreekAndLatin/First1KGreek) |
| HE-002 | The Divine Pymander | Attributed to Hermes Trismegistus; John Everard translation (1650), as reprinted in W. W. Westcott's edition (1894); Internet Archive OCR text | English (from Ficino Latin / Greek CH) | `imported` | Public Domain (1650 translation; 1894 reprint) | [Link](https://archive.org/details/WestcottWWTheDivinePymanderOfHermes1894) |
| HE-003 | Surviving Hermetic Fragments and Excerpts (Stobaeus, Nag Hammadi VI) | Attributed to Hermes Trismegistus; G. R. S. Mead, Thrice-Greatest Hermes, vol. III: Excerpts and Fragments (1906); Internet Archive OCR text | Ancient Greek / Coptic / Latin / English | `imported` | Public Domain (U.S.; published 1906) | [Link](https://archive.org/details/MeadGRSThriceGreatestHermesVolIII1906) |
| HE-004 | Emerald Tablet of Hermes (Tabula Smaragdina) | Attributed to Hermes Trismegistus (Arabic/Latin alchemical tradition); Latin Vulgate + Isaac Newton (c. 1680) Public Domain English | Arabic / Latin / English | `fragmentary` | Public Domain | [Link](https://en.wikisource.org/wiki/Emerald_Tablet) |
| HE-005 | The Kybalion | Three Initiates (1908); Project Gutenberg eBook #14209 | English | `imported` | Public Domain (U.S.; Gutenberg header retained) | [Link](https://www.gutenberg.org/ebooks/14209) |

### [[07-egyptian/README|07-egyptian — Egyptian]]

| ID | Work | Author / Edition | Language | Status | License | Source |
|---|---|---|---|---|---|---|
| E-001 | Egyptian Book of the Dead (including Papyrus of Ani) | Ancient Egyptian funerary tradition; E. A. Wallis Budge, The Book of the Dead (Theban Recension), in 'Egyptian Literature' ed. Epiphanius Wilson, Project Gutenberg eBook #28282 | Egyptian Hieroglyphs / English | `imported` | Public Domain (U.S.; Gutenberg header and license retained) | [Link](https://www.gutenberg.org/ebooks/28282) |
| E-002 | Pyramid Texts | Old Kingdom royal funerary inscriptions; Samuel A. B. Mercer translation (1952), Volume 1 (complete translation, Utterances 1-714); sacred-texts | Old Egyptian / English | `imported` | Public Domain in the U.S. per sacred-texts (1952 copyright not renewed; J. B. Hare, 2004) | [Link](https://sacred-texts.com/egy/pyt/) |
| E-003 | Coffin Texts | Middle Kingdom funerary tradition; Adriaan de Buck (Egyptian) / R. O. Faulkner (English) | Middle Egyptian / English | `linked-only` | Modern translations copyrighted; summary & citation only | [Link](https://oi.uchicago.edu/) |

### [[08-mesopotamian/README|08-mesopotamian — Mesopotamian]]

| ID | Work | Author / Edition | Language | Status | License | Source |
|---|---|---|---|---|---|---|
| M-001 | Epic of Gilgamesh | Sîn-lēqi-unninni (Standard Babylonian recension); Morris Jastrow & Albert T. Clay, An Old Babylonian Version of the Gilgamesh Epic (c. 1920), Project Gutenberg eBook #11000 | Akkadian (Cuneiform) / Sumerian / English | `imported` | Public Domain (U.S.; Gutenberg header and license retained) | [Link](https://www.gutenberg.org/ebooks/11000) |
| M-002 | Enuma Elish (Babylonian Creation Epic) | Babylonian tradition; L. W. King, The Seven Tablets of Creation (Luzac, 1902); sacred-texts bulk plain text | Akkadian / English | `imported` | Public Domain (U.S.; sacred-texts PD note retained) | [Link](https://archive.sacred-texts.com/ane/stc.txt) |
| M-003 | Atrahasis | Old Babylonian tradition (Ipiq-Aya / Kasap-Aya); Lambert & Millard (1969) reference | Akkadian / English | `linked-only` | Modern scholarly translations copyrighted; summary & citation only | [Link](https://www.livius.org/sources/content/anet/atrahasis/) |

### [[09-jewish-mysticism/README|09-jewish-mysticism — Jewish Mysticism and Related Texts]]

| ID | Work | Author / Edition | Language | Status | License | Source |
|---|---|---|---|---|---|---|
| JM-001 | Zohar (Sefer ha-Zohar) | Attributed to Shimon bar Yochai / Moses de León (13th c.); Reference catalogue (Pritzker / Soncino) | Aramaic / Hebrew / English | `linked-only` | Modern English translations copyrighted; Aramaic text & summaries only | [Link](https://www.sefaria.org/Zohar) |
| JM-002 | Sefer Yetzirah (Book of Formation) | Early Jewish mystical tradition; W. Wynn Westcott translation, Sepher Yetzirah, 2nd edition (1893); English Wikisource proofread text | Hebrew / English | `imported` | Public Domain (Wikisource public-domain tag) | [Link](https://en.wikisource.org/wiki/Sepher_Yetzirah) |
| JM-003 | 1 Enoch (Ethiopic Book of Enoch) | Second Temple Jewish apocalyptic tradition; trans. R. H. Charles (1917); Project Gutenberg eBook #77935 (Charles 1917) | Ge'ez (Ethiopic) / Greek witnesses / Aramaic DSS / English | `imported` | Public Domain | [Link](https://www.gutenberg.org/ebooks/77935) |
| JM-004 | Book of Jubilees | Second Temple Jewish tradition; trans. R. H. Charles (1917); R. H. Charles (1917, sacred-texts PD) | Ge'ez / Hebrew DSS / Greek & Latin fragments / English | `imported` | Public Domain | [Link](https://sacred-texts.com/bib/jub/) |

### [[10-greek-roman-philosophy/README|10-greek-roman-philosophy — Greek and Roman Philosophy]]

| ID | Work | Author / Edition | Language | Status | License | Source |
|---|---|---|---|---|---|---|
| GR-001 | Plato (Socrates through Plato — Greek Corpus) | Plato (428–348 BCE); Aligned polytonic Greek + PD English starter (Alcibiades I, Apology, Phaedo); full Perseus corpus pending | Ancient Greek (polytonic) / English | `fragmentary` | Public Domain / CC BY-SA (Perseus) | [Link](https://github.com/PerseusDL/canonical-greekLit) |
| GR-002 | Xenophon (Socrates through Xenophon — Memorabilia) | Xenophon (c. 430–354 BCE); Aligned polytonic Greek + PD English starter (Memorabilia 4.2.24); full Perseus corpus pending | Ancient Greek (polytonic) / English | `fragmentary` | Public Domain / CC BY-SA (Perseus) | [Link](https://github.com/PerseusDL/canonical-greekLit) |
| GR-003 | Plotinus — Enneads | Plotinus (204–270 CE); Aligned polytonic Greek + Stephen MacKenna (1917–1930) PD English starter (Enn. I.6.9, VI.9.11) | Ancient Greek (polytonic) / English | `fragmentary` | Public Domain (MacKenna / Volkmann) | [Link](https://github.com/OpenGreekAndLatin/First1KGreek) |
| GR-004 | Epictetus — Discourses, Enchiridion, and Fragments | Epictetus (c. 50–135 CE; recorded by Arrian); Aligned polytonic Greek (Schenkl) + Elizabeth Carter / George Long PD English starter (Enchiridion 1, 5) | Ancient Greek (polytonic) / English | `fragmentary` | Public Domain / CC BY-SA (Perseus) | [Link](https://github.com/PerseusDL/canonical-greekLit) |
| GR-005 | Marcus Aurelius — Meditations (Τὰ εἰς ἑαυτόν) | Marcus Aurelius (121–180 CE); Aligned polytonic Greek (Leopold/Schenkl) + George Long (1862) PD English starter (2.1, 4.3, 7.59) | Ancient Greek (polytonic) / English | `fragmentary` | Public Domain / CC BY-SA (Perseus) | [Link](https://github.com/PerseusDL/canonical-greekLit) |
| GR-006 | Pythagorean Golden Verses (Χρυσᾶ Ἔπη) and Fragments | Pythagorean school; Aligned polytonic Greek + PD English starter (lines 1–4, 40–44) | Ancient Greek (polytonic) / English | `fragmentary` | Public Domain | [Link](https://el.wikisource.org/) |

### [[11-esoteric-occult/README|11-esoteric-occult — Esoteric and Occult]]

| ID | Work | Author / Edition | Language | Status | License | Source |
|---|---|---|---|---|---|---|
| EO-001 | The Secret Doctrine | Helena Petrovna Blavatsky (1888); H. P. Blavatsky, The Secret Doctrine, Third and Revised Edition (1893), vols. 1-2; Project Gutenberg eBooks #54824 and #54488 | English | `imported` | Public Domain (U.S.; Gutenberg header and license retained) | [Link](https://www.gutenberg.org/ebooks/54824) |
| EO-002 | The Book of the Law (Liber AL vel Legis) | Aleister Crowley (1904/1909); Reference catalogue | English | `linked-only` | Rights vary by jurisdiction (O.T.O. claims); linked-only | [Link](https://sacred-texts.com/oto/engccxx.htm) |
| EO-003 | The Emerald Tablets of Thoth the Atlantean | M. Doreal (1930s); Canonical single entry (linked from 07-egyptian and 06-hermetic) | English | `linked-only` | Redistribution rights unclear; link & summary only | [Link](https://caliaac.org/emerald_tablets.pdf) |

### [[12-new-thought/README|12-new-thought — New Thought]]

| ID | Work | Author / Edition | Language | Status | License | Source |
|---|---|---|---|---|---|---|
| NT-001 | Works and Lectures of Neville Goddard | Neville Goddard (1905–1972); At Your Command (1939), Feeling Is the Secret (1944), The Power of Awareness (1952), lectures | English | `linked-only` | Verify U.S. copyright renewal status per title before any import | [Link](https://realneville.com/) |
| NT-002 | Works of William Walker Atkinson | William Walker Atkinson (1862–1932); William Walker Atkinson, 9 public-domain titles, Project Gutenberg | English | `imported` | Public Domain (U.S.; Gutenberg headers and licenses retained) | [Link](https://www.gutenberg.org/ebooks/author/2283) |
| NT-003 | Works of Joseph Murphy | Joseph Murphy (1898–1981); The Power of Your Subconscious Mind (1963) & related works | English | `linked-only` | Copyrighted; original summaries & citations only | [Link](https://archive.org/) |
| NT-004 | Works of Wallace D. Wattles | Wallace D. Wattles (1860–1911); Wallace D. Wattles, Project Gutenberg eBooks #59844, #33917, #76483 | English | `imported` | Public Domain (U.S.; Gutenberg headers and licenses retained) | [Link](https://www.gutenberg.org/ebooks/59844) |
| NT-005 | Essays, Nature, and The Over-Soul (Related Philosophical Reference) | Ralph Waldo Emerson (1803–1882); Ralph Waldo Emerson, Essays: First Series (PG #2944), Essays: Second Series (PG #2945), Nature (PG #29433) | English | `imported` | Public Domain (U.S.; Gutenberg headers and licenses retained) | [Link](https://www.gutenberg.org/ebooks/2944) |

### [[13-modern-metaphysics/README|13-modern-metaphysics — Modern Metaphysics]]

| ID | Work | Author / Edition | Language | Status | License | Source |
|---|---|---|---|---|---|---|
| MM-001 | Seth Material (Seth Speaks, The Nature of Personal Reality, etc.) | Seth through Jane Roberts; Original summaries & source references only | English | `linked-only` | Copyrighted; no full text redistributed | [Link](https://sethcenter.com/) |
| MM-002 | Abraham-Hicks Teachings | Abraham through Esther Hicks; Original summaries & source references only | English | `linked-only` | Copyrighted; no full text redistributed | [Link](https://www.abraham-hicks.com/) |
| MM-003 | Bashar Teachings | Bashar through Darryl Anka; Original summaries & source references only | English | `linked-only` | Copyrighted; no full text redistributed | [Link](https://www.bashar.org/) |
| MM-004 | Crimson Circle Teachings (Adamus, Tobias, Kuthumi) | Adamus Saint-Germain, Tobias, Kuthumi (Geoffrey Hoppe); Original summaries & source references only | English | `linked-only` | Copyrighted; no full text redistributed | [Link](https://www.crimsoncircle.com/) |
| MM-005 | Kryon Teachings | Kryon through Lee Carroll; Original summaries & source references only | English | `linked-only` | Copyrighted; no full text redistributed | [Link](https://www.kryon.com/) |
| MM-006 | Mooji Teachings (Advaita / Self-Inquiry) | Mooji (Anthony Paul Moo-Young); Original summaries & source references only | English | `linked-only` | Copyrighted; no full text redistributed | [Link](https://mooji.org/) |

---

## Exclusions & Cross-Link Policy
- **No duplicate copies:** *1 Enoch* and *Jubilees* live canonically in `09-jewish-mysticism/` and are cross-linked from `01-biblical/`. Doreal's *The Emerald Tablets of Thoth the Atlantean* lives canonically in `11-esoteric-occult/` and is cross-linked from `07-egyptian/` and `06-hermetic/`. *The Kybalion* lives canonically in `06-hermetic/` and is cross-linked from `12-new-thought/`.
- **Public baseline exclusion:** Islamic and Sufi texts (Quran, Rumi, Ibn Arabi, *The Conference of the Birds*) are omitted from the public baseline per specification.
