#!/usr/bin/env python3
"""Build 3 separate Topic decks:
  - dist/Topics_Fruits_Veggies.apkg  (Chinese::Topics::01 Fruits & Vegetables — 36 notes x 2)
  - dist/Topics_Colors.apkg          (Chinese::Topics::02 Colors & Related Words — 26 notes x 2)
  - dist/Topics_Beijing_Slang.apkg   (Chinese::Topics::03 Beijing Slang — 15 notes x 2)

Every note has:
  - Card 1 (Read & Listen): Hanzi + single audio clip right on the front
  - Card 2 (Speak): English meaning + context cue -> say Mandarin aloud -> check Hanzi + audio
"""
import json
import sys
from pathlib import Path
import genanki
from sentence_model import sentence_model

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "data"))
from topics_data import FRUITS_VEGGIES, COLORS, BEIJING_SLANG  # noqa: E402

MEDIA_DIR = ROOT / "media" / "topics"
MANIFEST = ROOT / "data" / "manifests" / "topics-audio-manifest.json"
DIST = ROOT / "dist"

TOPIC_MODEL_ID = 1607393301
TOPICS = [
    ("fv", 2059400801, "Chinese::Topics::01 Fruits & Vegetables", "Fruits & Vegetables", "Topics_Fruits_Veggies.apkg", FRUITS_VEGGIES),
    ("col", 2059400802, "Chinese::Topics::02 Colors & Related Words", "Colors & Related Words", "Topics_Colors.apkg", COLORS),
    ("bj", 2059400803, "Chinese::Topics::03 Beijing Slang", "Beijing Slang", "Topics_Beijing_Slang.apkg", BEIJING_SLANG),
]

CSS = """
.card { font-family: system-ui, -apple-system, sans-serif; text-align: center;
        background: #fdfdfc; color: #1a1a1a; padding: 24px 16px; }
.nightMode.card { background: #1e1e20; color: #eee; }
.hanzi   { font-size: 56px; line-height: 1.25; margin: 10px 0; }
.sent    { font-size: 26px; line-height: 1.45; margin: 10px 0; }
.pinyin  { font-size: 24px; color: #b4453c; margin: 6px 0; }
.nightMode .pinyin { color: #ff8a7a; }
.meaning { font-size: 21px; color: #333; margin: 8px 0; font-weight: 500; }
.nightMode .meaning { color: #ddd; }
.note    { font-size: 15px; color: #666; max-width: 520px; margin: 8px auto; line-height: 1.45; }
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

EX_BLOCK = """<div class="note">{{Note}}</div>
<div class="ex"><div class="sent">{{Sentence}}</div>
<div class="pinyin">{{SentencePinyin}}</div>
<div class="meaning">{{SentenceEnglish}}</div>{{SentenceAudio}}</div>
<div class="lesson">{{Topic}}</div>"""

topic_model = genanki.Model(
    TOPIC_MODEL_ID,
    "Mandarin Topic Word",
    fields=[
        {"name": n}
        for n in (
            "Hanzi",
            "Pinyin",
            "Meaning",
            "Note",
            "Audio",
            "Sentence",
            "SentencePinyin",
            "SentenceEnglish",
            "SentenceAudio",
            "Topic",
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
                '<div class="role">{{Topic}} · say in mandarin</div>'
                '<div class="meaning">{{Meaning}}</div>'
                '<div class="note">{{Note}}</div>'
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
    DIST.mkdir(parents=True, exist_ok=True)
    audio_m = json.loads(MANIFEST.read_text(encoding="utf-8"))
    all_decks, all_media = [], set()

    for key, deck_id, deck_name, label, out_name, items in TOPICS:
        deck = genanki.Deck(deck_id, deck_name)
        deck_media = set()

        for i, (hz, py, meaning, note_txt, sent, spy, sen, _tts) in enumerate(items, 1):
            fw = audio_m[f"{key}:{i}:word"]
            fs = audio_m[f"{key}:{i}:sent"]
            pw, ps = str(MEDIA_DIR / fw), str(MEDIA_DIR / fs)
            deck_media.add(pw)
            deck_media.add(ps)
            all_media.add(pw)
            all_media.add(ps)
            n = genanki.Note(
                model=topic_model,
                tags=["topic", f"topic-{key}"],
                fields=[hz, py, meaning, note_txt, snd(fw), sent, spy, sen, snd(fs), label],
            )
            n.guid = genanki.guid_for("topic-v1", key, hz)
            deck.add_note(n)

            ns = genanki.Note(
                model=sentence_model,
                tags=["topic", f"topic-{key}", "sentence"],
                fields=[sent, spy, sen, snd(fs), hz, label],
            )
            ns.guid = genanki.guid_for("topic-sent-v1", key, hz)
            deck.add_note(ns)

        missing = [m for m in deck_media if not Path(m).exists()]
        if missing:
            raise SystemExit(f"Missing topic media ({key}): {missing[:5]}")

        out_path = DIST / out_name
        genanki.Package(deck, media_files=sorted(deck_media)).write_to_file(str(out_path))
        print(
            f"{out_name:28} | words {len(items):2} (x2) + sentences {len(items):2} = {len(items)*3:3} cards "
            f"| media {len(deck_media):2} ({out_path.stat().st_size/1e6:.1f} MB)"
        )
        all_decks.append(deck)

    return all_decks, all_media


if __name__ == "__main__":
    build()
