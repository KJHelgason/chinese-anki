#!/usr/bin/env python3
"""Build HSK2_Words.apkg:
- 150 official HSK 2 word flashcards across 15 lessons (10 words/lesson)
- Card 1 (Read & Listen): Hanzi + single audio clip right on the front so you lock
  character recognition and pronunciation together
- Card 2 (Speak): English meaning on front -> say the Mandarin word aloud -> check Hanzi + audio
- Short, natural example sentences using strictly HSK 1 + HSK 2 vocabulary
"""
import json
import sys
from pathlib import Path
import genanki
from sentence_model import sentence_model

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "data"))
from hsk2_data import LESSONS  # noqa: E402

MEDIA_DIR = ROOT / "media" / "hsk2"
MANIFEST = ROOT / "data" / "manifests" / "hsk2-audio-manifest.json"
OUT = ROOT / "dist" / "HSK2_Words.apkg"

WORD_MODEL_ID = 1607393111
DECK_BASE = 2059400450

CSS = """
.card { font-family: system-ui, -apple-system, sans-serif; text-align: center;
        background: #fdfdfc; color: #1a1a1a; padding: 24px 16px; }
.nightMode.card { background: #1e1e20; color: #eee; }
.hanzi   { font-size: 62px; line-height: 1.25; margin: 10px 0; }
.sent    { font-size: 28px; line-height: 1.45; margin: 10px 0; }
.pinyin  { font-size: 25px; color: #b4453c; margin: 6px 0; }
.nightMode .pinyin { color: #ff8a7a; }
.meaning { font-size: 21px; color: #333; margin: 8px 0; }
.nightMode .meaning { color: #ddd; }
.ex      { margin-top: 22px; padding-top: 16px; border-top: 1px dashed #ccc; }
.nightMode .ex { border-top-color: #444; }
.ex .sent { font-size: 25px; }
.ex .pinyin { font-size: 18px; }
.ex .meaning { font-size: 16px; color: #555; }
.nightMode .ex .meaning { color: #aaa; }
.role    { font-size: 12px; letter-spacing: .14em; color: #999; text-transform: uppercase; margin-bottom: 10px; }
.lesson  { font-size: 13px; letter-spacing: .08em; color: #999; margin-top: 18px; }
hr#answer { border: none; border-top: 1px solid #ddd; margin: 22px 0; }
.nightMode hr#answer { border-top-color: #444; }
"""

WORD_EX = """<div class="ex"><div class="sent">{{Sentence}}</div>
<div class="pinyin">{{SentencePinyin}}</div>
<div class="meaning">{{SentenceEnglish}}</div>{{SentenceAudio}}</div>
<div class="lesson">{{Lesson}}</div>"""

word_model = genanki.Model(
    WORD_MODEL_ID,
    "HSK 2 Word",
    fields=[
        {"name": n}
        for n in (
            "Hanzi",
            "Pinyin",
            "Meaning",
            "Audio",
            "Sentence",
            "SentencePinyin",
            "SentenceEnglish",
            "SentenceAudio",
            "Lesson",
        )
    ],
    templates=[
        {
            "name": "Read & Listen",
            "qfmt": '<div class="hanzi">{{Hanzi}}</div>',
            "afmt": (
                '<div class="hanzi">{{Hanzi}}</div><hr id="answer">{{Audio}}'
                '<div class="pinyin">{{Pinyin}}</div>'
                '<div class="meaning">{{Meaning}}</div>' + WORD_EX
            ),
        },
        {
            "name": "Speak",
            "qfmt": '<div class="role">say in mandarin</div><div class="meaning">{{Meaning}}</div>',
            "afmt": (
                '<div class="hanzi">{{Hanzi}}</div>{{Audio}}<hr id="answer">'
                '<div class="pinyin">{{Pinyin}}</div>'
                '<div class="meaning">{{Meaning}}</div>' + WORD_EX
            ),
        },
    ],
    css=CSS,
)


def snd(fn: str) -> str:
    return f"[sound:{fn}]" if fn else ""


def build():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    audio_m = json.loads(MANIFEST.read_text(encoding="utf-8"))
    decks, media = [], set()

    for num, zh_title, en_title, ws in LESSONS:
        deck = genanki.Deck(DECK_BASE + num, f"Chinese::HSK 2::L{num:02} {zh_title} ({en_title})")
        label = f"HSK 2 · Lesson {num} ({en_title})"
        tags = ["hsk2", f"lesson-{num:02}", "word"]

        for i, (hz, py, meaning, sent, spy, sen) in enumerate(ws, 1):
            fw = audio_m[f"word:{num}:{i}"]
            fs = audio_m[f"sent:{num}:{i}"]
            media.add(str(MEDIA_DIR / fw))
            media.add(str(MEDIA_DIR / fs))
            n = genanki.Note(
                model=word_model,
                tags=tags,
                fields=[hz, py, meaning, snd(fw), sent, spy, sen, snd(fs), label],
            )
            n.guid = genanki.guid_for("hsk2-word-v2", num, hz)
            deck.add_note(n)

            ns = genanki.Note(
                model=sentence_model,
                tags=["hsk2", f"lesson-{num:02}", "sentence"],
                fields=[sent, spy, sen, snd(fs), hz, label],
            )
            ns.guid = genanki.guid_for("hsk2-sent-v1", num, hz)
            deck.add_note(ns)

        decks.append(deck)

    missing = [m for m in media if not Path(m).exists()]
    if missing:
        raise SystemExit(f"Missing HSK2 media ({len(missing)}): {missing[:5]}")

    genanki.Package(decks, media_files=sorted(media)).write_to_file(str(OUT))
    nw = sum(len(ws) for _, _, _, ws in LESSONS)
    print(f"HSK2_Words: {len(decks)} lessons | words {nw} (x2) + sentences {nw} = {nw*3} cards | media {len(media)} -> {OUT.name} ({OUT.stat().st_size/1e6:.1f} MB)")
    return decks, media


if __name__ == "__main__":
    build()
