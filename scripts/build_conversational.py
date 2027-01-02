#!/usr/bin/env python3
"""Build Conversational_Words.apkg:
- 60 high-frequency everyday spoken words & short phrases across 4 practical subdecks
- Card 1 (Read & Listen): Hanzi + single audio clip right on the front
- Card 2 (Speak): English meaning + quick usage cue -> say the Mandarin aloud -> check Hanzi + audio
- Short, simple HSK 1-2 level example sentences on the back
"""
import json
import sys
from pathlib import Path
import genanki
from sentence_model import sentence_model

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "data"))
from conversational_data import GROUPS  # noqa: E402

MEDIA_DIR = ROOT / "media" / "conversational"
MANIFEST = ROOT / "data" / "manifests" / "conversational-audio-manifest.json"
OUT = ROOT / "dist" / "Conversational_Words.apkg"

PHRASE_MODEL_ID = 1607393211
DECK_BASE = 2059400550

CSS = """
.card { font-family: system-ui, -apple-system, sans-serif; text-align: center;
        background: #fdfdfc; color: #1a1a1a; padding: 24px 16px; }
.nightMode.card { background: #1e1e20; color: #eee; }
.hanzi   { font-size: 54px; line-height: 1.25; margin: 10px 0; }
.sent    { font-size: 26px; line-height: 1.45; margin: 10px 0; }
.pinyin  { font-size: 24px; color: #b4453c; margin: 6px 0; }
.nightMode .pinyin { color: #ff8a7a; }
.meaning { font-size: 21px; color: #333; margin: 8px 0; font-weight: 500; }
.nightMode .meaning { color: #ddd; }
.note    { font-size: 15px; color: #666; max-width: 500px; margin: 8px auto; line-height: 1.45; }
.nightMode .note { color: #aaa; }
.ex      { margin-top: 20px; padding-top: 16px; border-top: 1px dashed #ccc; }
.nightMode .ex { border-top-color: #444; }
.ex .sent { font-size: 24px; }
.ex .pinyin { font-size: 17px; }
.ex .meaning { font-size: 16px; font-weight: 400; color: #555; }
.nightMode .ex .meaning { color: #aaa; }
.role    { font-size: 12px; letter-spacing: .14em; color: #999; text-transform: uppercase; margin-bottom: 10px; }
.lesson  { font-size: 13px; letter-spacing: .08em; color: #999; margin-top: 18px; }
hr#answer { border: none; border-top: 1px solid #ddd; margin: 22px 0; }
.nightMode hr#answer { border-top-color: #444; }
"""

EX_BLOCK = """<div class="note">{{UsageNote}}</div>
<div class="ex"><div class="sent">{{Sentence}}</div>
<div class="pinyin">{{SentencePinyin}}</div>
<div class="meaning">{{SentenceEnglish}}</div>{{SentenceAudio}}</div>
<div class="lesson">{{Group}}</div>"""

phrase_model = genanki.Model(
    PHRASE_MODEL_ID,
    "Mandarin Everyday Phrase",
    fields=[
        {"name": n}
        for n in (
            "Hanzi",
            "Pinyin",
            "Meaning",
            "UsageNote",
            "Audio",
            "Sentence",
            "SentencePinyin",
            "SentenceEnglish",
            "SentenceAudio",
            "Group",
        )
    ],
    templates=[
        {
            "name": "Read & Listen",
            "qfmt": '<div class="hanzi">{{Hanzi}}</div>',
            "afmt": (
                '<div class="hanzi">{{Hanzi}}</div><hr id="answer">{{Audio}}'
                '<div class="pinyin">{{Pinyin}}</div>'
                '<div class="meaning">{{Meaning}}</div>' + EX_BLOCK
            ),
        },
        {
            "name": "Speak",
            "qfmt": (
                '<div class="role">say in natural mandarin</div>'
                '<div class="meaning">{{Meaning}}</div>'
                '<div class="note">{{UsageNote}}</div>'
            ),
            "afmt": (
                '<div class="hanzi">{{Hanzi}}</div>{{Audio}}<hr id="answer">'
                '<div class="pinyin">{{Pinyin}}</div>'
                '<div class="meaning">{{Meaning}}</div>' + EX_BLOCK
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

    for num, zh_title, en_title, items in GROUPS:
        deck = genanki.Deck(DECK_BASE + num, f"Chinese::Spoken Words::{num:02} {zh_title} ({en_title})")
        label = f"Spoken Words · {num:02} {en_title}"
        tags = ["spoken-words", f"group-{num:02}"]

        for i, (hz, py, meaning, usage, sent, spy, sen) in enumerate(items, 1):
            fp = audio_m[f"phrase:{num}:{i}"]
            fs = audio_m[f"sent:{num}:{i}"]
            media.add(str(MEDIA_DIR / fp))
            media.add(str(MEDIA_DIR / fs))
            n = genanki.Note(
                model=phrase_model,
                tags=tags,
                fields=[hz, py, meaning, usage, snd(fp), sent, spy, sen, snd(fs), label],
            )
            n.guid = genanki.guid_for("spoken-word-v2", num, hz)
            deck.add_note(n)

            ns = genanki.Note(
                model=sentence_model,
                tags=["spoken-words", f"group-{num:02}", "sentence"],
                fields=[sent, spy, sen, snd(fs), hz, label],
            )
            ns.guid = genanki.guid_for("spoken-sent-v1", num, hz)
            deck.add_note(ns)

        decks.append(deck)

    missing = [m for m in media if not Path(m).exists()]
    if missing:
        raise SystemExit(f"Missing conversational media ({len(missing)}): {missing[:5]}")

    genanki.Package(decks, media_files=sorted(media)).write_to_file(str(OUT))
    nt = sum(len(items) for _, _, _, items in GROUPS)
    print(f"Conversational_Words: {len(decks)} groups | phrases {nt} (x2) + sentences {nt} = {nt*3} cards | media {len(media)} -> {OUT.name} ({OUT.stat().st_size/1e6:.1f} MB)")
    return decks, media


if __name__ == "__main__":
    build()
