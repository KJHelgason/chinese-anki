#!/usr/bin/env python3
"""Upgrade TTS cards to Forvo human recordings via Forvo's official API.

Needs an API key: export FORVO_KEY=... (sign up at api.forvo.com)
Only touches rows tagged src-tts, so Commons recordings are left alone.

  python3 forvo-fill.py            # report what Forvo has
  python3 forvo-fill.py --apply    # download + rewrite the CSV
"""
import csv, json, os, sys, time, urllib.parse, urllib.request

KEY = os.environ.get('FORVO_KEY')
if not KEY:
    sys.exit('Set FORVO_KEY first:  export FORVO_KEY=your_key_here')

APPLY = '--apply' in sys.argv
CSV_IN = 'tone-pairs-final.csv'
MEDIA = 'media-final'
UA = {'User-Agent': 'ToneDeckBuilder/1.0 (personal Mandarin study)'}

def forvo(word):
    """Best-rated Mandarin pronunciations for a word, highest votes first."""
    url = (f'https://apifree.forvo.com/key/{KEY}/format/json'
           f'/action/word-pronunciations/word/{urllib.parse.quote(word)}'
           f'/language/zh/order/rate-desc/limit/2')
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
            return json.load(r).get('items', [])
    except Exception as e:
        print(f'  ! {word}: {e}', file=sys.stderr)
        return []

header = [l.rstrip('\n') for l in open(CSV_IN, encoding='utf-8') if l.startswith('#')]
rows = [next(csv.reader([l])) for l in open(CSV_IN, encoding='utf-8')
        if l.strip() and not l.startswith('#')]

upgraded = 0
for row in rows:
    hanzi, pinyin, meaning, audio, pair, tags = row
    if 'src-tts' not in tags:
        continue

    items = forvo(hanzi)
    if not items:
        print(f'{hanzi:4} -- forvo has none')
        time.sleep(1.0)
        continue

    votes = items[0].get('num_positive_votes', '?')
    print(f'{hanzi:4} -> {len(items)} clip(s), top votes={votes}')

    if APPLY:
        refs = []
        base = audio.split('_')[0].replace('[sound:', '')  # reuse tpNN_pinyin stem
        stem = os.path.splitext(audio.split(']')[0].replace('[sound:', ''))[0].rsplit('_', 1)[0]
        for i, item in enumerate(items):
            src = item.get('pathmp3')
            if not src:
                continue
            dest = os.path.join(MEDIA, f'{stem}_forvo{i}.mp3')
            try:
                with urllib.request.urlopen(urllib.request.Request(src, headers=UA), timeout=60) as r, \
                     open(dest, 'wb') as f:
                    f.write(r.read())
                refs.append(f'[sound:{os.path.basename(dest)}]')
            except Exception as e:
                print(f'  ! download {hanzi}: {e}', file=sys.stderr)
            time.sleep(0.5)
        if refs:
            row[3] = ''.join(refs)
            row[5] = tags.replace('src-tts', 'src-forvo')
            upgraded += 1
    time.sleep(1.0)

if APPLY:
    with open(CSV_IN, 'w', newline='', encoding='utf-8') as f:
        f.write('\n'.join(header) + '\n')
        csv.writer(f).writerows(rows)
    print(f'\nUpgraded {upgraded} cards to Forvo. Re-import {CSV_IN}.')
else:
    print('\nDry run. Re-run with --apply to download and rewrite the CSV.')
