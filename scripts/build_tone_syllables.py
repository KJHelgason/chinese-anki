#!/usr/bin/env python3
"""Build upgraded ToneSyllables.apkg: single best Forvo clip per syllable, pinned GUIDs.

Fixes double playback both within the Audio field (1 top-rated clip instead of 2)
and removes redundant auto-replay on the back side (press R / tap replay anytime).
"""
import json
import sys
from pathlib import Path
import genanki

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "data"))
from monosyllables import SETS  # noqa: E402

GUIDS_FILE = ROOT / "data" / "legacy_guids.json"
MANIFEST_FILE = ROOT / "data" / "manifests" / "mono-manifest.json"
MEDIA_DIR = ROOT / "media" / "tone-syllables"
OUT = ROOT / "dist" / "ToneSyllables.apkg"

MODEL_ID, DECK_ID = 1607392444, 2059400222
TONE_NAME = {1: "high level", 2: "rising", 3: "dipping", 4: "falling"}

CSS = """
.card { font-family: system-ui, -apple-system, sans-serif; text-align: center;
        background: #fdfdfc; color: #1a1a1a; padding: 24px 16px; }
.nightMode.card { background: #1e1e20; color: #eee; }
.hanzi   { font-size: 72px; line-height: 1.2; margin: 10px 0; }
.pinyin  { font-size: 34px; color: #b4453c; margin: 8px 0; }
.nightMode .pinyin { color: #ff8a7a; }
.meaning { font-size: 18px; color: #555; }
.nightMode .meaning { color: #aaa; }
.tone    { font-size: 15px; letter-spacing: .1em; color: #888; margin-top: 16px;
           border: 1px solid #ccc; border-radius: 999px; padding: 3px 14px;
           display: inline-block; }
.nightMode .tone { border-color: #555; color: #999; }
.prompt  { font-size: 17px; color: #888; margin-bottom: 20px; }
hr#answer { border: none; border-top: 1px solid #ddd; margin: 22px 0; }
.nightMode hr#answer { border-top-color: #444; }
"""

model = genanki.Model(
    MODEL_ID,
    "Mandarin Tone Syllable",
    fields=[{"name": n} for n in ("Audio", "Hanzi", "Pinyin", "Meaning", "Tone", "Syllable")],
    templates=[
        {
            "name": "Tone perception",
            "qfmt": '<div class="prompt">Which tone?</div><div>{{Audio}}</div>',
            "afmt": (
                '<div class="hanzi">{{Hanzi}}</div>'
                '<div class="pinyin">{{Pinyin}}</div>'
                '<div class="meaning">{{Meaning}}</div>'
                '<div class="tone">{{Tone}}</div>'
            ),
        }
    ],
    css=CSS,
)


def build() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    guids = json.loads(GUIDS_FILE.read_text(encoding="utf-8"))["tone_syllables"]
    manifest = json.loads(MANIFEST_FILE.read_text(encoding="utf-8"))["found"]

    deck = genanki.Deck(DECK_ID, "Chinese::Tone Syllables")
    media = set()

    for syl, entries in SETS.items():
        for tone, (hanzi, pinyin, meaning) in enumerate(entries, 1):
            clips = manifest.get(hanzi, [])
            if not clips:
                raise SystemExit(f"No audio for {hanzi}")
            best = clips[0]  # single highest-rated speaker
            path = MEDIA_DIR / best
            if not path.exists():
                raise SystemExit(f"Missing media: {path}")
            media.add(str(path))

            note = genanki.Note(
                model=model,
                fields=[
                    f"[sound:{best}]",
                    hanzi,
                    pinyin,
                    meaning,
                    f"Tone {tone} — {TONE_NAME[tone]}",
                    syl,
                ],
                tags=[f"tone-{tone}", f"syl-{syl}"],
            )
            note.guid = guids[hanzi]
            deck.add_note(note)

    genanki.Package(deck, media_files=sorted(media)).write_to_file(str(OUT))
    print(f"ToneSyllables: {len(SETS)*4} notes, {len(media)} media -> {OUT.name} ({OUT.stat().st_size/1e6:.1f} MB)")
    return [deck], media


if __name__ == "__main__":
    build()
