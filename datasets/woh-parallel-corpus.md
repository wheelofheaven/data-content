+++
title = "Wheel of Heaven Parallel Corpus"
description = "13,731 verse-aligned rows across 71 ancient texts, from Hebrew, Greek and Akkadian to Hittite, Sanskrit and Egyptian, beside new English translations. Free."
template = "dataset-page.html"

[extra]
dataset_name = "Wheel of Heaven Parallel Corpus"
dataset_version = "1.30"
license = "CC-BY-SA-4.0"
license_url = "https://creativecommons.org/licenses/by-sa/4.0/"
updated = "2026-12-29"
keywords = ["parallel corpus", "ancient languages dataset", "biblical Hebrew parallel text", "Koine Greek", "Ge'ez", "Coptic", "Akkadian", "cuneiform", "Ugaritic", "Avestan", "Hittite", "Latin", "Classical Chinese", "Japanese", "Prakrit", "Pāli", "Vedic Sanskrit", "Middle Egyptian", "Aramaic", "machine translation", "transliteration", "religious texts dataset", "Hugging Face", "open data"]

stats = [
    { label = "Rows", value = "13,731" },
    { label = "Books", value = "71" },
    { label = "Source languages", value = "19" },
    { label = "License", value = "CC BY-SA 4.0" },
]

downloads = [
    { label = "Hugging Face", url = "https://huggingface.co/datasets/wheelofheaven/woh-parallel-corpus", format = "application/jsonl", note = "One JSONL file per book; load all or one book by config name." },
    { label = "Kaggle", url = "https://www.kaggle.com/datasets/zarazinsfuss/woh-parallel-corpus", format = "application/jsonl", note = "The same files as a single Kaggle download." },
]

citation_text = "Zinsfuss, Zara. Wheel of Heaven Parallel Corpus, version 1.30. Wheel of Heaven, 2026. CC BY-SA 4.0. https://www.wheelofheaven.world/datasets/woh-parallel-corpus/"
citation_bibtex = '''@misc{woh-parallel-corpus,
  title  = {Wheel of Heaven Parallel Corpus},
  author = {Zinsfuss, Zara},
  year   = {2026},
  note   = {Version 1.30; CC BY-SA 4.0, per-row source licences},
  url    = {https://www.wheelofheaven.world/datasets/woh-parallel-corpus/}
}'''
+++

Every book of the Wheel of Heaven Translation Program in one dataset: the
source text in its own script, a transliteration, and the new English
translation, aligned verse by verse. It covers the Hebrew Bible books the
program has translated, the Greek New Testament books, 1 Enoch 1–36 and 72–82
from a Greek codex and a 15th-century Geʿez manuscript, Jubilees 1–12 from a 15th-century Geʿez manuscript, the Gospel of Thomas in
Coptic, the Vendidad in Avestan, the Theogony, Tobit and the Wisdom of Solomon
in Greek, and the Mesopotamian and Ugaritic texts (Atrahasis, Adapa,
Gilgamesh XI and the Baal Cycle). Since
version 1.1 it also holds texts from beyond the Near East: the Chinese
Manichaean Hymnscroll, Tenrikyō's Ofudesaki, the Kojiki, the Jain Kalpa
Sūtra in Prakrit, the Korean Podeok-mun and Samguk yusa in Classical Chinese,
'Abdu'l-Bahá's Tablet of the Universe in Arabic and the Caodai Thánh Ngôn
Hiệp Tuyển in Vietnamese. Version 1.2 adds the first Buddhist text, the
Aggañña Sutta (Dīgha Nikāya 27) in Pāli. Versions 1.2 and 1.3 add four Rig Veda
hymns and the Śatapatha Brāhmaṇa flood in Vedic Sanskrit, the Enūma eliš
from its oldest tablets (Tablet I in full and the creation of the world in
Tablets IV–VI), the opening of the Zohar's Idra Rabba in Aramaic from the
Friedberg manuscript, and the Egyptian Book of the Heavenly Cow. Version 1.4
adds Hesiod's myth of the five races (Works and Days 109–201) from the oldest
manuscript and the papyri, the first column of the Hittite Song of Emergence,
and the Berossus fragments on the kings before the flood from the oldest
manuscript of Syncellus, with Polyhistor's king list, lost in Greek, in the
Latin of the Armenian Eusebius. Version 1.5 adds the Memphite Theology,
read whole from the first usable copy of the Shabaka Stone (Provisional).
Version 1.6 adds Etana from its oldest tablet, the Old Babylonian Morgan
tablet (Provisional). Version 1.7 adds Etana's other Old Babylonian
tablet, from Susa (Provisional). Version 1.8 completes Etana in all
three versions, adding the Middle Assyrian tablets and the Nineveh
Tablet III with the flight on the eagle (Provisional). Version 1.9 adds column II of the Hittite Song of
Emergence (Provisional). Version 1.10 completes the Song of Emergence with
columns III and IV, the colophon and tablet B (Provisional). Version 1.11
adds the first tablet of the Hittite Song of Ullikummi (Provisional). Version 1.12
adds its second tablet (Provisional). Version 1.13 adds its third tablet
(Provisional). Version 1.14 adds its seven small unplaced fragments
(Provisional). Version 1.15 adds the Hittite Illuyanka tablet, with
both tellings of the myth (Provisional). Version 1.16 restores the
marks for lost text in the three Hittite books; no reading changed.
Version 1.17 adds the first version of the Hittite Telipinu myth, with
its ritual (Provisional). Version 1.18 adds the story pieces of the
Hittite Song of Hedammu (Provisional). Version 1.19 adds the other
versions of the Telipinu myth and two fragment groups (Provisional).
Version 1.20 adds the Hittite Song of Silver (Provisional).
Version 1.21 adds the Hittite Elkunirsha and Ashertu (Provisional).
Version 1.22 adds the Hittite Appu and His Two Sons (Provisional).
Version 1.23 adds the Hittite tale of the Sun-god, the Cow and the
Fisherman (Provisional) and corrects one line of the Song of Ullikummi.
Version 1.24 replaces Jubilees 1–12 with a new transcription and translation
from the manuscript EAP286/1/1/409 (Provisional).
Version 1.25 replaces 1 Enoch 1–36 and 72–82 with a new transcription and
translation from the Codex Panopolitanus and Gunda Gunde 151 (Provisional).
Version 1.26 replaces Gilgamesh XI, Atrahasis (except Tablet III) and Adapa
with new translations made from the oldest tablets that are free to use. No
Assyriologist has checked them yet. Version 1.28 takes out the five Sumerian
books (the Flood Story, the King List, Enki and Ninhursag, Enki and Ninmah and
the Song of the Hoe): part of their English followed the Oxford translation
(ETCSL) too closely, and they will be translated again.
Version 1.29 brings back the Flood Story in a new translation, made from the
Nippur tablet as drawn in 1914; no Sumerologist has checked it yet. It takes
out the Baal Cycle and Tablet III of Atrahasis, which were made from modern
editions under copyright and will be redone. Version 1.30 brings back the
King List in a new translation, made from the Weld-Blundell prism as drawn in
1923; no Sumerologist has checked it yet.

## What each row holds

- **`original`** and **`original_lang`**: the source text and its language, line
  by line where a book mixes witnesses.
- **`original_attestation`**: whether the line comes from a complete manuscript
  tradition, from a Dead Sea Scrolls fragment whose gaps the editor filled, from
  reconstruction, from a composite of several tablets, or, where the original
  is lost, from an early translation of it (`version-in-translation`).
- **`transliteration`**, and for cuneiform texts **`cuneiform`** with a
  confidence flag. The cuneiform is back-rendered from the transliteration with
  the OGSL sign list, a reading aid rather than an attested tablet.
- **`english`**: the Wheel of Heaven translation, with the translator's
  **`commentary`** where the editor annotated a verse, and a public-domain
  **`reference_english`** (ASV 1901, World English Bible, Charles) where one is
  available.
- **`witness_primary`** and **`witness_secondary`**: the manuscripts behind the line.

Load all books together, or one book by its config name (`genesis-woh`,
`book-of-enoch-woh`, …). Each book is also published as its own dataset with
its translation glossary and a book-specific card.

## Licence

The Wheel of Heaven layer (translation, commentary, glossary references and the
transliterations generated for this corpus) is CC0. Some source editions are
not: the SBL Greek New Testament and the Coptic Scriptorium Gospel of Thomas are
CC BY 4.0, and so is the TLHdig transliteration of the Song of Emergence; the papyrus
texts of the Digital Corpus of Literary Papyri are CC BY 3.0; and the Perseus
and First1KGreek texts are CC BY-SA 4.0. Every row
names its source licence in `original_license`, so the collection is offered
under CC BY-SA 4.0 and single rows can be reused under their own terms.

## Read the texts

Each book opens in the [library](/library/) reader, where the interlinear view
shows the same original, transliteration and cuneiform word by word.

## Also available on

- **Hugging Face** — [huggingface.co/datasets/wheelofheaven/woh-parallel-corpus](https://huggingface.co/datasets/wheelofheaven/woh-parallel-corpus)
- **Kaggle** — [kaggle.com/datasets/zarazinsfuss/woh-parallel-corpus](https://www.kaggle.com/datasets/zarazinsfuss/woh-parallel-corpus)
