#!/usr/bin/env python3
"""Build the monosyllable tone-perception deck as a self-contained .apkg.

One card per note, audio-first: you hear a syllable and name the tone.
Deliberately no production card -- drilling isolated syllables aloud
teaches the full third-tone dip, which is wrong in connected speech.
"""
import json, os, genanki
from monosyllables import SETS

MODEL_ID, DECK_ID = 1607392444, 2059400222
MEDIA, OUT = 'media-mono', 'ToneSyllables.apkg'
TONE_NAME = {1: 'high level', 2: 'rising', 3: 'dipping', 4: 'falling'}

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
    MODEL_ID, 'Mandarin Tone Syllable',
    fields=[{'name': n} for n in ('Audio', 'Hanzi', 'Pinyin', 'Meaning', 'Tone', 'Syllable')],
    templates=[{
        'name': 'Tone perception',
        'qfmt': '<div class="prompt">Which tone?</div><div>{{Audio}}</div>',
        'afmt': '''<div class="hanzi">{{Hanzi}}</div>
<div class="pinyin">{{Pinyin}}</div>
<div class="meaning">{{Meaning}}</div>
<div class="tone">{{Tone}}</div>
<hr id="answer"><div>{{Audio}}</div>''',
    }],
    css=CSS)

deck = genanki.Deck(DECK_ID, 'Chinese::Tone Syllables')
manifest = json.load(open('mono-manifest.json', encoding='utf-8'))['found']
media = set()

for syl, entries in SETS.items():
    for tone, (hanzi, pinyin, meaning) in enumerate(entries, 1):
        clips = manifest.get(hanzi, [])
        if not clips:
            raise SystemExit(f'no audio for {hanzi}')
        for fn in clips:
            media.add(os.path.join(MEDIA, fn))
        deck.add_note(genanki.Note(
            model=model,
            fields=[''.join(f'[sound:{f}]' for f in clips), hanzi, pinyin, meaning,
                    f'Tone {tone} — {TONE_NAME[tone]}', syl],
            tags=[f'tone-{tone}', f'syl-{syl}']))

genanki.Package(deck, media_files=sorted(media)).write_to_file(OUT)
print(f'{len(SETS)*4} notes, {len(media)} media files -> {OUT}')
print(f'{os.path.getsize(OUT)/1e6:.1f} MB')
