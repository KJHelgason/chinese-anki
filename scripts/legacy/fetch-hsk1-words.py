#!/usr/bin/env python3
"""Forvo human recordings for every HSK 1 word (up to 2 speakers each)."""
import json, os, sys, time, unicodedata, urllib.parse, urllib.request
from hsk1_data import LESSONS

KEY = os.environ.get('FORVO_KEY') or sys.exit('set FORVO_KEY')
MEDIA = 'media-hsk1'; os.makedirs(MEDIA, exist_ok=True)
UA = {'User-Agent': 'ToneDeckBuilder/1.0 (personal Mandarin study)'}

def slug(py):
    s = unicodedata.normalize('NFD', py.lower().replace('ü', 'v'))
    return ''.join(c for c in s if not unicodedata.combining(c) and c.isalnum())

def forvo(word, tries=4):
    url = (f'https://apifree.forvo.com/key/{KEY}/format/json/action/word-pronunciations'
           f'/word/{urllib.parse.quote(word)}/language/zh/order/rate-desc/limit/2')
    for n in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                return json.load(r).get('items', [])
        except Exception as e:
            if n == tries - 1:
                print(f'  ! {word}: {e}', file=sys.stderr); return []
            time.sleep(3 * (n + 1))

found, missing = {}, []
for num, title, ws in LESSONS:
    got = 0
    for i, (hanzi, py, *_ ) in enumerate(ws, 1):
        stem = f'hsk1w_{num:02}_{i:02}_{slug(py)}'
        refs = []
        for k, item in enumerate(forvo(hanzi)):
            src = item.get('pathmp3')
            if not src: continue
            dest = os.path.join(MEDIA, f'{stem}_{k}.mp3')
            try:
                with urllib.request.urlopen(urllib.request.Request(src, headers=UA), timeout=60) as r, open(dest, 'wb') as f:
                    f.write(r.read())
                refs.append(os.path.basename(dest))
            except Exception as e:
                print(f'  ! dl {hanzi}: {e}', file=sys.stderr)
            time.sleep(0.3)
        (found.__setitem__(hanzi, refs) if refs else missing.append(hanzi))
        got += bool(refs)
        time.sleep(0.6)
    print(f'L{num:02} {title:10} {got}/{len(ws)}')

json.dump({'found': found, 'missing': missing}, open('hsk1-words-manifest.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print(f'\nwords with Forvo audio: {len(found)}/{len(found)+len(missing)}')
print('missing:', ' '.join(missing) or 'none')
