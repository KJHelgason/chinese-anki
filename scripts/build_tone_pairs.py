#!/usr/bin/env python3
"""Build upgraded TonePairs.apkg: single best human clip per word, pinned GUIDs.

Preserves original Model ID, Deck ID, field schema, and note GUIDs from
data/legacy_guids.json so re-importing updates existing Anki cards in-place
without losing review history.
"""
import csv
import json
import os
import re
from pathlib import Path
import genanki

ROOT = Path(__file__).resolve().parent.parent
CSV_IN = ROOT / "data" / "tone-pairs-final.csv"
GUIDS_FILE = ROOT / "data" / "legacy_guids.json"
MEDIA_DIR = ROOT / "media" / "tone-pairs"
OUT = ROOT / "dist" / "TonePairs.apkg"

MODEL_ID, DECK_ID = 1607392319, 2059400110

CSS = """
.card { font-family: system-ui, -apple-system, sans-serif; text-align: center;
        background: #fdfdfc; color: #1a1a1a; padding: 24px 16px; }
.nightMode.card { background: #1e1e20; color: #eee; }
.hanzi   { font-size: 64px; line-height: 1.25; margin: 12px 0; }
.pinyin  { font-size: 30px; color: #b4453c; margin: 6px 0; }
.nightMode .pinyin { color: #ff8a7a; }
.meaning { font-size: 19px; color: #555; margin: 6px 0; }
.nightMode .meaning { color: #aaa; }
.pair    { font-size: 15px; letter-spacing: .12em; color: #888;
           border: 1px solid #ccc; border-radius: 999px;
           padding: 3px 12px; display: inline-block; margin-top: 14px; }
.nightMode .pair { border-color: #555; color: #999; }
.prompt  { font-size: 17px; color: #888; margin-bottom: 18px; }
.hint    { font-size: 13px; color: #999; margin-top: 16px; }
hr#answer { border: none; border-top: 1px solid #ddd; margin: 22px 0; }
.nightMode hr#answer { border-top-color: #444; }
"""

BACK = """{{FrontSide}}<hr id="answer">
<div class="pinyin">{{Pinyin}}</div>
<div class="meaning">{{Meaning}}</div>
<div class="pair">{{TonePair}}</div>"""

model = genanki.Model(
    MODEL_ID,
    "Mandarin Tone Pair",
    fields=[{"name": n} for n in ("Hanzi", "Pinyin", "Meaning", "Audio", "TonePair")],
    templates=[
        {
            "name": "Recognition",
            "qfmt": '<div class="hanzi">{{Hanzi}}</div>',
            "afmt": BACK + "<div>{{Audio}}</div>",
        },
        {
            "name": "Listening",
            "qfmt": '<div class="prompt">Which tone pair?</div><div>{{Audio}}</div>',
            "afmt": '<div class="hanzi">{{Hanzi}}</div>' + BACK.replace("{{FrontSide}}", ""),
        },
    ],
    css=CSS,
)


def build():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    guids = json.loads(GUIDS_FILE.read_text(encoding="utf-8"))["tone_pairs"]
    rows = [
        next(csv.reader([line]))
        for line in CSV_IN.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.startswith("#")
    ]

    deck = genanki.Deck(DECK_ID, "Chinese::Tone Pairs")
    media, missing = set(), []

    for hanzi, pinyin, meaning, audio, pair, tags in rows:
        clips = re.findall(r"\[sound:([^\]]+)\]", audio)
        if not clips:
            raise SystemExit(f"No audio clip found for {hanzi}")
        # Single highest-priority human/Forvo recording (eliminates double playback)
        best = clips[0]
        path = MEDIA_DIR / best
        if not path.exists():
            missing.append(best)
        else:
            media.add(str(path))

        note = genanki.Note(
            model=model,
            fields=[hanzi, pinyin, meaning, f"[sound:{best}]", pair],
            tags=tags.split(),
        )
        note.guid = guids[hanzi]
        deck.add_note(note)

    if missing:
        raise SystemExit(f"Missing media files: {missing[:5]}")

    genanki.Package(deck, media_files=sorted(media)).write_to_file(str(OUT))
    print(f"TonePairs: {len(rows)} notes x 2 cards, {len(media)} media -> {OUT.name} ({OUT.stat().st_size/1e6:.1f} MB)")
    return [deck], media


if __name__ == "__main__":
    build()
