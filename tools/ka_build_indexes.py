#!/usr/bin/env python3
"""Build structured JSON indexes for Καθολικὰ Ἀρχεῖα (KA).

Generates:
  - indexes/greek_exact.json      (polytonic Greek aligned entries + corpus manifest)
  - indexes/greek_unaccented.json (accent-insensitive Greek entries + corpus manifest)
  - indexes/english.json          (English aligned entries + corpus manifest)
  - indexes/concepts.json         (21 core concepts mapped across traditions)
  - indexes/biblical_parallels.json (verified starter biblical parallels)
"""
import json
import pathlib
import re
import unicodedata

ROOT = pathlib.Path(__file__).resolve().parent.parent
INDEX_DIR = ROOT / "indexes"


def strip_greek_accents(text: str) -> str:
    nfd = unicodedata.normalize("NFD", text)
    stripped = "".join(ch for ch in nfd if unicodedata.category(ch) != "Mn")
    return unicodedata.normalize("NFC", stripped).lower()


# Curated aligned Greek + English entries extracted from local KA studies
ALIGNED_ENTRIES = [
    {
        "id": "GR-PLATO-ALC1-124B",
        "collection": "10-greek-roman-philosophy",
        "work": "Plato, Alcibiades I",
        "ref": "124b",
        "chapter": 124,
        "verse": 2,
        "manuscript": "Burnet OCT / Stephanus 124b",
        "greek_edition": "Burnet OCT (Public Domain)",
        "english_edition": "W. R. M. Lamb / KA Research Gloss (PD)",
        "greek": "Ἀλλ’ ὦ μακάριε, πειθόμενος ἐμοί τε καὶ τῷ ἐν Δελφοῖς γράμματι, γνῶθι σαυτόν.",
        "english": "Come, my good friend, trust me and the Delphic inscription: Know thyself.",
        "has_lacunae": False,
        "source_file": "10-greek-roman-philosophy/studies/gnothi-sauton-know-thyself.md",
        "themes": ["Know Thyself", "gnosis", "self-love"]
    },
    {
        "id": "GR-PLATO-ALC1-130E",
        "collection": "10-greek-roman-philosophy",
        "work": "Plato, Alcibiades I",
        "ref": "130e",
        "chapter": 130,
        "verse": 5,
        "manuscript": "Burnet OCT / Stephanus 130e",
        "greek_edition": "Burnet OCT (Public Domain)",
        "english_edition": "KA Research Gloss (PD)",
        "greek": "Ὁ ἄρα κελεύων γνῶναι ἑαυτὸν τὴν ψυχὴν κελεύει γνωρίσαι.",
        "english": "Therefore he who bids us know ourselves bids us come to know the soul.",
        "has_lacunae": False,
        "source_file": "10-greek-roman-philosophy/studies/gnothi-sauton-know-thyself.md",
        "themes": ["Know Thyself", "consciousness", "gnosis"]
    },
    {
        "id": "GR-PLATO-APOL-38A",
        "collection": "10-greek-roman-philosophy",
        "work": "Plato, Apology",
        "ref": "38a",
        "chapter": 38,
        "verse": 1,
        "manuscript": "Burnet OCT / Stephanus 38a",
        "greek_edition": "Burnet OCT (Public Domain)",
        "english_edition": "Benjamin Jowett (Public Domain)",
        "greek": "ὁ δὲ ἀνεξέταστος βίος οὐ βιωτὸς ἀνθρώπῳ.",
        "english": "The unexamined life is not worth living for a human being.",
        "has_lacunae": False,
        "source_file": "10-greek-roman-philosophy/studies/gnothi-sauton-know-thyself.md",
        "themes": ["Know Thyself", "presence", "the observer"]
    },
    {
        "id": "GR-EPICT-ENCH-1",
        "collection": "10-greek-roman-philosophy",
        "work": "Epictetus, Enchiridion",
        "ref": "1:1",
        "chapter": 1,
        "verse": 1,
        "manuscript": "Schenkl Teubner (1916)",
        "greek_edition": "H. Schenkl (Teubner 1916, PD)",
        "english_edition": "Elizabeth Carter / George Long (PD)",
        "greek": "Τῶν ὄντων τὰ μέν ἐστιν ἐφ’ ἡμῖν, τὰ δὲ οὐκ ἐφ’ ἡμῖν. ἐφ’ ἡμῖν μὲν ὑπόληψις, ὁρμή, ὄρεξις, ἔκκλισις καὶ ἑνὶ λόγῳ ὅσα ἡμέτερα ἔργα· οὐκ ἐφ’ ἡμῖν δὲ τὸ σῶμα, ἡ κτῆσις, δόξαι, ἀρχαὶ καὶ ἑνὶ λόγῳ ὅσα οὐχ ἡμέτερα ἔργα.",
        "english": "Some things are in our control and others are not. Things in our control are opinion, pursuit, desire, aversion, and, in a word, whatever are our own actions. Things not in our control are body, property, reputation, command, and, in one word, whatever are not our own actions.",
        "has_lacunae": False,
        "source_file": "10-greek-roman-philosophy/studies/epictetus-enchiridion-greek-english.md",
        "themes": ["sovereignty", "desire", "attachment", "allowing"]
    },
    {
        "id": "GR-EPICT-ENCH-5",
        "collection": "10-greek-roman-philosophy",
        "work": "Epictetus, Enchiridion",
        "ref": "5:1",
        "chapter": 5,
        "verse": 1,
        "manuscript": "Schenkl Teubner (1916)",
        "greek_edition": "H. Schenkl (Teubner 1916, PD)",
        "english_edition": "Elizabeth Carter (PD)",
        "greek": "Ταράσσει τοὺς ἀνθρώπους οὐ τὰ πράγματα, ἀλλὰ τὰ περὶ τῶν πραγμάτων δόγματα.",
        "english": "Men are disturbed not by things, but by the views which they take of things.",
        "has_lacunae": False,
        "source_file": "10-greek-roman-philosophy/studies/epictetus-enchiridion-greek-english.md",
        "themes": ["sovereignty", "the observer", "consciousness"]
    },
    {
        "id": "GR-MARCUS-MED-4-3",
        "collection": "10-greek-roman-philosophy",
        "work": "Marcus Aurelius, Meditations",
        "ref": "4:3",
        "chapter": 4,
        "verse": 3,
        "manuscript": "Codex Vaticanus Graecus 1950",
        "greek_edition": "J. H. Leopold (1908, PD)",
        "english_edition": "George Long (1862, PD)",
        "greek": "Ἀναχωρήσεις αὑτοῖς ζητοῦσιν ἀγροικίας καὶ αἰγιαλοὺς καὶ ὄρη [...] οὐδαμοῦ γὰρ οὔτε ἡσυχιώτερον οὔτε ἀπραγμονέστερον ἄνθρωπος ἀναχωρεῖ ἢ εἰς τὴν ἑαυτοῦ ψυχήν.",
        "english": "Men seek retreats for themselves, houses in the country, sea-shores, and mountains […] For nowhere either with more quiet or more freedom from trouble does a man retire than into his own soul.",
        "has_lacunae": False,
        "source_file": "10-greek-roman-philosophy/studies/marcus-aurelius-meditations-greek-english.md",
        "themes": ["presence", "the Kingdom Within", "sovereignty"]
    },
    {
        "id": "GR-MARCUS-MED-7-59",
        "collection": "10-greek-roman-philosophy",
        "work": "Marcus Aurelius, Meditations",
        "ref": "7:59",
        "chapter": 7,
        "verse": 59,
        "manuscript": "Codex Vaticanus Graecus 1950",
        "greek_edition": "J. H. Leopold (1908, PD)",
        "english_edition": "George Long (1862, PD)",
        "greek": "Ἔνδον βλέπε· ἔνδον ἡ πηγὴ τοῦ ἀγαθοῦ καὶ ἀεὶ ἀναβλύειν δυναμένη, ἐὰν ἀεὶ σκάπτῃς.",
        "english": "Look within. Within is the fountain of good, and it will ever bubble up, if thou wilt ever dig.",
        "has_lacunae": False,
        "source_file": "10-greek-roman-philosophy/studies/marcus-aurelius-meditations-greek-english.md",
        "themes": ["the Kingdom Within", "divinity within", "self-love"]
    },
    {
        "id": "GR-PLOTINUS-ENN-1-6-9",
        "collection": "10-greek-roman-philosophy",
        "work": "Plotinus, Enneads",
        "ref": "1:6",
        "chapter": 1,
        "verse": 6,
        "manuscript": "Volkmann Teubner (1883)",
        "greek_edition": "R. Volkmann (PD)",
        "english_edition": "Stephen MacKenna (PD)",
        "greek": "Ἄναγε ἐπὶ σαυτὸν καὶ ἴδε· κἂν μήπω σαυτὸν ἴδῃς καλόν, οἷα ποιητὴς ἀγάλματος, ὃ δεῖ καλὸν γενέσθαι, τὸ μὲν ἀφαιρεῖ, τὸ δὲ ἀπέξεσε [...] οὕτω καὶ σὺ ἀφαίρει ὅσα περιττὰ καὶ ἀπεύθυνε ὅσα σκολιά.",
        "english": "Withdraw into yourself and look. And if you do not find yourself beautiful yet, act as does the creator of a statue that is to be made beautiful: he cuts away here, he smoothes there […] So you too must cut away all that is excessive, straighten all that is crooked.",
        "has_lacunae": False,
        "source_file": "10-greek-roman-philosophy/studies/plotinus-enneads-greek-english.md",
        "themes": ["Know Thyself", "realization", "nonduality"]
    },
    {
        "id": "GR-HERM-CH1-1",
        "collection": "06-hermetic",
        "work": "Corpus Hermeticum I (Poimandres)",
        "ref": "1:1",
        "chapter": 1,
        "verse": 1,
        "manuscript": "Laurentianus 71.33",
        "greek_edition": "Corpus Hermeticum I (PD tradition)",
        "english_edition": "G. R. S. Mead (1906, PD)",
        "greek": "Ἐννοίας μοί ποτε γενομένης περὶ τῶν ὄντων καὶ μετεωρισθείσης μοι τῆς διανοίας σφόδρα [...] Τί βούλει ἀκοῦσαι καὶ θεάσασθαι, καὶ νοήσας μαθεῖν καὶ γνῶναι;",
        "english": "It chanced once on a time my mind was meditating on the things that are, my thought was raised to a great height […] What wouldst thou hear and see, and what hast thou in mind to learn and know?",
        "has_lacunae": False,
        "source_file": "06-hermetic/studies/poimandres-greek-english-alignment.md",
        "themes": ["gnosis", "consciousness", "the All"]
    },
    {
        "id": "GR-HERM-CH1-21",
        "collection": "06-hermetic",
        "work": "Corpus Hermeticum I (Poimandres)",
        "ref": "1:21",
        "chapter": 1,
        "verse": 21,
        "manuscript": "Laurentianus 71.33",
        "greek_edition": "Corpus Hermeticum I (PD tradition)",
        "english_edition": "G. R. S. Mead (1906, PD)",
        "greek": "Ἀναγνωρισάτω ὁ ἔννους ἑαυτὸν ὄντα ἀθάνατον, καὶ τὸν αἴτιον τοῦ θανάτου τὸν ἔρωτα, καὶ πάντα τὰ ὄντα. [...] ὁ ἀναγνωρίσας ἑαυτὸν εἰς τὸ περιούσιον ἀγαθὸν ἐχώρηεν.",
        "english": "Let the man that hath mind in him recognize himself as immortal, and that the cause of death is love [of the body], and let him know all things that are. […] He who hath recognized himself hath entered into the Good that is above all being.",
        "has_lacunae": False,
        "source_file": "06-hermetic/studies/poimandres-greek-english-alignment.md",
        "themes": ["Know Thyself", "gnosis", "divinity within", "realization"]
    },
    {
        "id": "GR-GMARY-PRYL463",
        "collection": "02-gnostic",
        "work": "Gospel of Mary (P.Ryl. 463)",
        "ref": "17:7",
        "chapter": 17,
        "verse": 7,
        "manuscript": "P.Ryl. 463 recto (3rd c. CE; parallel BG 8502,1 pp. 17.7–19)",
        "greek_edition": "C. H. Roberts (1938, PD)",
        "english_edition": "KA Aligned Research Gloss",
        "greek": "[...] τὸ λοιπὸν τοῦ δρόμ[ου ...] καιροῦ χρόνου αἰῶνος ἀνάπαυ[σιν λαμβάνω ἐν σιγῇ.] ταῦτα εἰποῦσα ἡ Μαριάμμη ἐσίγησεν [ὡς τοῦ σωτῆρος μέχρι] ὧδε εἰρηκότος. Ἀνδρέας λέγει· ἀδελ[φοί, τί ὑμῖν δοκεῖ περὶ] τῶν λαληθέντων; ἐγὼ μὲν γὰρ οὐ πισ[τεύω ταῦτα τὸν σωτῆρα] εἰρηκέναι· ἐδόκει γὰρ ἑτερογνωμο[νεῖν τῇ ἐκείνου ἐννοίᾳ ...]",
        "english": "[…] the rest of the cour[se …] of season, time, age [I receive] re[st in silence.] Having said these things, Mariamme fell silent, [since the Savior had spoken up to] this point. Andrew says: 'Broth[ers, what do you think concerning] the things spoken? For I myself do not beli[eve that the Savior] said these things; for it seemed to differ in [mind from his thought …]'",
        "has_lacunae": True,
        "source_file": "02-gnostic/studies/gospel-of-mary-greek-fragments.md",
        "themes": ["gnosis", "divine feminine and masculine", "presence"]
    },
    {
        "id": "GR-GTHOM-POXY654-3",
        "collection": "02-gnostic",
        "work": "Gospel of Thomas (P.Oxy. 654)",
        "ref": "1:3",
        "chapter": 1,
        "verse": 3,
        "manuscript": "P.Oxy. 654 lines 9–21 (3rd c. CE; Saying 3, parallel NHC II,2)",
        "greek_edition": "Grenfell & Hunt (1904, PD)",
        "english_edition": "KA Aligned Research Gloss",
        "greek": "λέγει Ἰησοῦς· ἐὰν οἱ ἕλκοντες ὑμᾶς [εἴπωσιν ὑμῖν· ἰδοὺ] ἡ βασιλεία ἐν οὐρανῷ, ὑμᾶς φθήσετ[αι τὰ πετεινὰ τοῦ οὐρανοῦ·] ἐὰν δ’ εἴπωσιν ὅτι ὑπὸ τὴν γῆν ἐστ[ιν, εἰσελεύσονται οἱ ἰχθύες] τῆς θαλάσσης προφθάνοντες ὑμᾶ[ς· καὶ ἡ βασιλεία τοῦ θεοῦ] ἐντὸς ὑμῶν ἐστιν κἀκτός· [ὃς ἂν ἑαυτὸν] γνῷ, ταύτην εὑρήσει·",
        "english": "Jesus says: 'If those who lead you [say to you, Behold,] the kingdom is in the sky, then [the birds of the sky] will precede you. If they say that it is under the earth, [the fish] of the sea will enter preceding yo[u. And the kingdom of God] is inside you and outside [you. Whoever] knows [himself] will find it.'",
        "has_lacunae": True,
        "source_file": "02-gnostic/studies/gospel-of-thomas-oxy-fragments.md",
        "themes": ["the Kingdom Within", "Know Thyself", "gnosis", "divinity within"]
    },
    {
        "id": "GR-GTHOM-POXY1-77B",
        "collection": "02-gnostic",
        "work": "Gospel of Thomas (P.Oxy. 1)",
        "ref": "1:77",
        "chapter": 1,
        "verse": 77,
        "manuscript": "P.Oxy. 1 verso lines 23–30 (3rd c. CE; Saying 30/77b)",
        "greek_edition": "Grenfell & Hunt (1897, PD)",
        "english_edition": "KA Aligned Research Gloss",
        "greek": "ἔγειρον τὸν λίθο[ν κἀκεῖ] εὑρήσεις με, σχίσον τὸ ξύλον κἀγὼ [ἐκεῖ εἰμι.]",
        "english": "Lift up the ston[e and there] you will find me; split the wood and I [am there.]",
        "has_lacunae": True,
        "source_file": "02-gnostic/studies/gospel-of-thomas-oxy-fragments.md",
        "themes": ["nonduality", "presence", "the All"]
    },
]

CONCEPTS = [
    {"concept": "I AM", "keywords": ["I AM", "ἐγώ εἰμι", "אֶהְיֶה", "Exodus 3:14", "John 8:58"], "collections": ["01-biblical", "03-hindu", "12-new-thought", "13-modern-metaphysics"], "studies": ["01-biblical/studies/psalm-82-6-and-john-10-34.md"]},
    {"concept": "Know Thyself", "keywords": ["γνῶθι σαυτόν", "Know Thyself", "self-knowledge", "ἑαυτὸν γνῷ"], "collections": ["10-greek-roman-philosophy", "02-gnostic", "06-hermetic"], "studies": ["10-greek-roman-philosophy/studies/gnothi-sauton-know-thyself.md", "02-gnostic/studies/gospel-of-thomas-oxy-fragments.md", "06-hermetic/studies/poimandres-greek-english-alignment.md"]},
    {"concept": "gnosis", "keywords": ["γνῶσις", "γνῶσιν", "ἐπίγνωσις", "דַּעַת", "knowledge", "γνῶναι"], "collections": ["01-biblical", "02-gnostic", "06-hermetic", "10-greek-roman-philosophy"], "studies": ["01-biblical/studies/hosea-4-6-knowledge-parallel.md", "02-gnostic/studies/gospel-of-mary-greek-fragments.md", "06-hermetic/studies/poimandres-greek-english-alignment.md"]},
    {"concept": "consciousness", "keywords": ["consciousness", "νοῦς", "mind", "awareness", "ψυχή"], "collections": ["03-hindu", "04-buddhist", "06-hermetic", "10-greek-roman-philosophy", "12-new-thought", "13-modern-metaphysics"], "studies": ["06-hermetic/studies/poimandres-greek-english-alignment.md", "10-greek-roman-philosophy/studies/gnothi-sauton-know-thyself.md"]},
    {"concept": "divinity within", "keywords": ["Ye are gods", "Θεοί ἐστε", "Χριστὸς ἐν ὑμῖν", "Atman", "divinity within"], "collections": ["01-biblical", "02-gnostic", "03-hindu", "06-hermetic", "10-greek-roman-philosophy"], "studies": ["01-biblical/studies/psalm-82-6-and-john-10-34.md", "01-biblical/studies/old-and-new-self-adam-christ-within.md"]},
    {"concept": "self-love", "keywords": ["self-love", "fountain of good", "ἔνδον βλέπε", "love thy neighbour as thyself"], "collections": ["01-biblical", "10-greek-roman-philosophy", "12-new-thought", "13-modern-metaphysics"], "studies": ["10-greek-roman-philosophy/studies/marcus-aurelius-meditations-greek-english.md"]},
    {"concept": "sovereignty", "keywords": ["ἐφ’ ἡμῖν", "in our control", "sovereignty", "inner freedom"], "collections": ["10-greek-roman-philosophy", "05-taoist-chinese", "12-new-thought"], "studies": ["10-greek-roman-philosophy/studies/epictetus-enchiridion-greek-english.md"]},
    {"concept": "nonduality", "keywords": ["nonduality", "Advaita", "the One", "φυγὴ μόνου πρὸς μόνον", "Tao"], "collections": ["03-hindu", "04-buddhist", "05-taoist-chinese", "10-greek-roman-philosophy", "13-modern-metaphysics"], "studies": ["10-greek-roman-philosophy/studies/plotinus-enneads-greek-english.md", "05-taoist-chinese/studies/tao-te-ching-ch1-wanwu.md"]},
    {"concept": "creation", "keywords": ["creation", "Genesis 1:1", "Mother of all things", "萬物", "Enuma Elish"], "collections": ["01-biblical", "05-taoist-chinese", "06-hermetic", "08-mesopotamian", "09-jewish-mysticism"], "studies": ["05-taoist-chinese/studies/tao-te-ching-ch1-wanwu.md"]},
    {"concept": "desire", "keywords": ["desire", "ὄρεξις", "tanha", "kama"], "collections": ["03-hindu", "04-buddhist", "05-taoist-chinese", "10-greek-roman-philosophy", "12-new-thought"], "studies": ["10-greek-roman-philosophy/studies/epictetus-enchiridion-greek-english.md"]},
    {"concept": "allowing", "keywords": ["allowing", "wu wei", "non-resistance", "letting be"], "collections": ["05-taoist-chinese", "10-greek-roman-philosophy", "13-modern-metaphysics"], "studies": ["05-taoist-chinese/studies/tao-te-ching-ch1-wanwu.md"]},
    {"concept": "attachment", "keywords": ["attachment", "non-attachment", "vairagya", "ἔκκλισις"], "collections": ["03-hindu", "04-buddhist", "10-greek-roman-philosophy"], "studies": ["10-greek-roman-philosophy/studies/epictetus-enchiridion-greek-english.md"]},
    {"concept": "presence", "keywords": ["presence", "stillness", "silence", "ἀνάπαυσις", "retreat into soul"], "collections": ["02-gnostic", "04-buddhist", "05-taoist-chinese", "10-greek-roman-philosophy", "13-modern-metaphysics"], "studies": ["10-greek-roman-philosophy/studies/marcus-aurelius-meditations-greek-english.md", "02-gnostic/studies/gospel-of-mary-greek-fragments.md"]},
    {"concept": "the observer", "keywords": ["the observer", "witness", "sakshi", "δόγματα", "self-examination"], "collections": ["03-hindu", "10-greek-roman-philosophy", "13-modern-metaphysics"], "studies": ["10-greek-roman-philosophy/studies/epictetus-enchiridion-greek-english.md", "10-greek-roman-philosophy/studies/pythagorean-golden-verses-greek-english.md"]},
    {"concept": "emptiness", "keywords": ["emptiness", "śūnyatā", "all laws", "all existences", "Heart Sutra"], "collections": ["04-buddhist", "05-taoist-chinese"], "studies": ["04-buddhist/studies/threefold-lotus-sutra-all-laws-note.md"]},
    {"concept": "enlightenment", "keywords": ["enlightenment", "bodhi", "awakening", "light"], "collections": ["03-hindu", "04-buddhist", "06-hermetic"], "studies": ["04-buddhist/studies/threefold-lotus-sutra-all-laws-note.md", "06-hermetic/studies/poimandres-greek-english-alignment.md"]},
    {"concept": "realization", "keywords": ["realization", "moksha", "self-realization", "ἀναγνωρισάτω"], "collections": ["03-hindu", "06-hermetic", "10-greek-roman-philosophy", "13-modern-metaphysics"], "studies": ["06-hermetic/studies/poimandres-greek-english-alignment.md", "10-greek-roman-philosophy/studies/plotinus-enneads-greek-english.md"]},
    {"concept": "divine feminine and masculine", "keywords": ["divine feminine", "divine masculine", "Mariamme", "Sophia", "Yin Yang", "Gender"], "collections": ["02-gnostic", "05-taoist-chinese", "06-hermetic", "09-jewish-mysticism"], "studies": ["02-gnostic/studies/gospel-of-mary-greek-fragments.md"]},
    {"concept": "As Above So Below", "keywords": ["As Above So Below", "Quod est inferius", "Correspondence", "Kybalion"], "collections": ["06-hermetic", "11-esoteric-occult"], "studies": ["06-hermetic/studies/emerald-tablet-vs-doreal.md"]},
    {"concept": "the Kingdom Within", "keywords": ["Kingdom Within", "ἐντὸς ὑμῶν", "Luke 17:21", "Thomas Saying 3"], "collections": ["01-biblical", "02-gnostic", "10-greek-roman-philosophy", "12-new-thought"], "studies": ["02-gnostic/studies/gospel-of-thomas-oxy-fragments.md", "01-biblical/studies/old-and-new-self-adam-christ-within.md"]},
    {"concept": "the All", "keywords": ["the All", "all things", "ten thousand things", "萬物", "all laws", "all existences", "THE ALL"], "collections": ["04-buddhist", "05-taoist-chinese", "06-hermetic", "10-greek-roman-philosophy"], "studies": ["05-taoist-chinese/studies/tao-te-ching-ch1-wanwu.md", "04-buddhist/studies/threefold-lotus-sutra-all-laws-note.md", "06-hermetic/studies/emerald-tablet-vs-doreal.md"]},
]

def main():
    INDEX_DIR.mkdir(parents=True, exist_ok=True)
    greek_exact = {
        "index_type": "greek_exact_polytonic",
        "searched_full_corpora": [
            "01-biblical/saved/septuagint-swete/swete-lxx-greek.txt",
            "01-biblical/saved/greek-nt-sblgnt/*.txt"
        ],
        "aligned_entries": [
            {k: e[k] for k in ("id", "collection", "work", "ref", "manuscript", "greek_edition", "greek", "has_lacunae", "source_file")}
            for e in ALIGNED_ENTRIES
        ]
    }
    greek_unaccented = {
        "index_type": "greek_accent_insensitive",
        "searched_full_corpora": [
            "01-biblical/saved/septuagint-swete/swete-lxx-greek.txt",
            "01-biblical/saved/greek-nt-sblgnt/*.txt",
            "01-biblical/saved/greek-nt-tr/stephanus-1550-greek.txt",
            "01-biblical/saved/greek-nt-tr/scrivener-1894-greek.txt"
        ],
        "aligned_entries": [
            {
                "id": e["id"],
                "collection": e["collection"],
                "work": e["work"],
                "ref": e["ref"],
                "manuscript": e["manuscript"],
                "greek_edition": e["greek_edition"],
                "greek_unaccented": strip_greek_accents(e["greek"]),
                "greek_exact": e["greek"],
                "has_lacunae": e["has_lacunae"],
                "source_file": e["source_file"],
            }
            for e in ALIGNED_ENTRIES
        ]
    }
    english = {
        "index_type": "english",
        "searched_full_corpora": [
            "01-biblical/saved/kjv-1611/king-james-bible-gutenberg-10.txt",
            "01-biblical/saved/kjv-1611/deuterocanonical-books-gutenberg-124.txt",
            "03-hindu/saved/bhagavad-gita-arnold-pg2388.txt",
            "05-taoist-chinese/saved/tao-te-ching-legge-pg216.txt",
            "06-hermetic/saved/the-kybalion-pg14209.txt",
            "09-jewish-mysticism/saved/charles-1917/enoch-charles-1917-pg77935.txt",
            "09-jewish-mysticism/saved/charles-1917/jubilees-charles-1917-sacred-texts.txt",
            "02-gnostic/saved/pistis-sophia-mead-1921-sacred-texts.txt",
            "03-hindu/saved/upanishads-muller-sbe01-sacred-texts.txt",
            "03-hindu/saved/upanishads-muller-sbe15-sacred-texts.txt",
            "03-hindu/saved/vedas-griffith/rigveda-griffith-sacred-texts.txt",
            "03-hindu/saved/vedas-griffith/white-yajurveda-griffith-1899-sacred-texts.txt",
            "03-hindu/saved/vedas-griffith/samaveda-griffith-1895-sacred-texts.txt",
            "03-hindu/saved/vedas-griffith/atharvaveda-griffith-1895-sacred-texts.txt",
            "03-hindu/saved/yoga-sutras-johnston-1912-pg2526.txt",
            "04-buddhist/saved/dhammapada-muller-pg2017.txt",
            "04-buddhist/saved/heart-sutra-muller-sbe49-sacred-texts.txt",
            "04-buddhist/saved/diamond-sutra-gemmell-pg64623.txt",
            "05-taoist-chinese/saved/zhuangzi-legge-sbe39-40-sacred-texts.txt",
            "05-taoist-chinese/saved/liezi-lionel-giles-1912-sacred-texts.txt",
            "06-hermetic/saved/divine-pymander-everard-1650-westcott-1894-ia-ocr.txt",
            "06-hermetic/saved/thrice-greatest-hermes-vol3-mead-1906-ia-ocr.txt",
            "07-egyptian/saved/book-of-the-dead-budge-theban-recension-pg28282.txt",
            "07-egyptian/saved/pyramid-texts-mercer-1952-vol1-sacred-texts.txt",
            "08-mesopotamian/saved/gilgamesh-old-babylonian-jastrow-clay-pg11000.txt",
            "08-mesopotamian/saved/seven-tablets-of-creation-king-1902-sacred-texts.txt",
            "09-jewish-mysticism/saved/sefer-yetzirah-westcott-1893-wikisource.txt",
            "11-esoteric-occult/saved/secret-doctrine-vol1-pg54824.txt",
            "11-esoteric-occult/saved/secret-doctrine-vol2-pg54488.txt",
            "12-new-thought/saved/atkinson/art-of-logical-thinking-pg41838.txt",
            "12-new-thought/saved/atkinson/clairvoyance-and-occult-powers-pg12480.txt",
            "12-new-thought/saved/atkinson/gnani-yoga-pg13407.txt",
            "12-new-thought/saved/atkinson/hindu-yogi-science-of-breath-pg13402.txt",
            "12-new-thought/saved/atkinson/human-aura-pg22739.txt",
            "12-new-thought/saved/atkinson/memory-pg41478.txt",
            "12-new-thought/saved/atkinson/power-of-concentration-pg1570.txt",
            "12-new-thought/saved/atkinson/raja-yoga-pg13656.txt",
            "12-new-thought/saved/atkinson/your-mind-and-how-to-use-it-pg42055.txt",
            "12-new-thought/saved/wattles/science-of-being-well-pg33917.txt",
            "12-new-thought/saved/wattles/science-of-getting-rich-pg59844.txt",
            "12-new-thought/saved/wattles/what-is-truth-pg76483.txt",
            "12-new-thought/saved/emerson/essays-first-series-pg2944.txt",
            "12-new-thought/saved/emerson/essays-second-series-pg2945.txt",
            "12-new-thought/saved/emerson/nature-pg29433.txt"
        ],
        "special_editorial_aliases": [
            {"term": "all existences", "printed_text": "all laws", "source": "Threefold Lotus Sutra (Bunno Kato ed., PDF p. 8, note 3)", "status": "linked-only", "study": "04-buddhist/studies/threefold-lotus-sutra-all-laws-note.md"},
            {"term": "ten thousand things", "printed_text": "all things", "original": "萬物 (wànwù)", "source": "Tao Te Ching Ch. 1 (James Legge PG #216)", "status": "imported", "study": "05-taoist-chinese/studies/tao-te-ching-ch1-wanwu.md"}
        ],
        "aligned_entries": [
            {k: e[k] for k in ("id", "collection", "work", "ref", "chapter", "verse", "english_edition", "english", "has_lacunae", "source_file", "themes")}
            for e in ALIGNED_ENTRIES
        ]
    }
    (INDEX_DIR / "greek_exact.json").write_text(json.dumps(greek_exact, ensure_ascii=False, indent=2), encoding="utf-8")
    (INDEX_DIR / "greek_unaccented.json").write_text(json.dumps(greek_unaccented, ensure_ascii=False, indent=2), encoding="utf-8")
    (INDEX_DIR / "english.json").write_text(json.dumps(english, ensure_ascii=False, indent=2), encoding="utf-8")
    (INDEX_DIR / "concepts.json").write_text(json.dumps({"count": len(CONCEPTS), "concepts": CONCEPTS}, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Built indexes in {INDEX_DIR}: {len(ALIGNED_ENTRIES)} aligned entries, {len(CONCEPTS)} concepts.")


if __name__ == "__main__":
    main()
