#!/usr/bin/env python3
"""Build a self-contained Anki .apkg (deck + media) from tone-pairs-final.csv.

Produces two cards per word: recognition (hanzi -> sound) and listening
(sound -> hanzi), the latter being the tone-perception drill.
"""
import csv, os, re, genanki

CSV_IN, MEDIA, OUT = 'tone-pairs-final.csv', 'media-final', 'ToneP airs.apkg'.replace(' ', '')

# fixed ids so re-importing updates the deck instead of duplicating it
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
hr#answer { border: none; border-top: 1px solid #ddd; margin: 22px 0; }
.nightMode hr#answer { border-top-color: #444; }
"""

BACK = """{{FrontSide}}<hr id="answer">
<div class="pinyin">{{Pinyin}}</div>
<div class="meaning">{{Meaning}}</div>
<div class="pair">{{TonePair}}</div>"""

model = genanki.Model(
    MODEL_ID, 'Mandarin Tone Pair',
    fields=[{'name': n} for n in ('Hanzi', 'Pinyin', 'Meaning', 'Audio', 'TonePair')],
    templates=[
        {'name': 'Recognition',
         'qfmt': '<div class="hanzi">{{Hanzi}}</div>',
         'afmt': BACK + '<div>{{Audio}}</div>'},
        {'name': 'Listening',
         'qfmt': '<div class="prompt">Which tone pair?</div><div>{{Audio}}</div>',
         'afmt': '<div class="hanzi">{{Hanzi}}</div>' + BACK.replace('{{FrontSide}}', '')},
    ],
    css=CSS)

deck = genanki.Deck(DECK_ID, 'Chinese::Tone Pairs')
rows = [next(csv.reader([l])) for l in open(CSV_IN, encoding='utf-8')
        if l.strip() and not l.startswith('#')]

media, refs_missing = set(), []
for hanzi, pinyin, meaning, audio, pair, tags in rows:
    for fn in re.findall(r'\[sound:([^\]]+)\]', audio):
        path = os.path.join(MEDIA, fn)
        (media.add(path) if os.path.exists(path) else refs_missing.append(fn))
    deck.add_note(genanki.Note(model=model,
                               fields=[hanzi, pinyin, meaning, audio, pair],
                               tags=tags.split()))

if refs_missing:
    raise SystemExit(f'missing media: {refs_missing}')

genanki.Package(deck, media_files=sorted(media)).write_to_file(OUT)
print(f'{len(rows)} notes x 2 cards, {len(media)} media files -> {OUT}')
print(f'{os.path.getsize(OUT) / 1e6:.1f} MB')
