#!/usr/bin/env python3
"""Fetch Forvo human recordings for the 100 monosyllable characters."""
import json, os, sys, time, urllib.parse, urllib.request
from monosyllables import SETS

KEY = os.environ.get('FORVO_KEY') or sys.exit('set FORVO_KEY')
MEDIA = 'media-mono'
UA = {'User-Agent': 'ToneDeckBuilder/1.0 (personal Mandarin study)'}
os.makedirs(MEDIA, exist_ok=True)

def forvo(word, tries=4):
    url = (f'https://apifree.forvo.com/key/{KEY}/format/json'
           f'/action/word-pronunciations/word/{urllib.parse.quote(word)}'
           f'/language/zh/order/rate-desc/limit/2')
    for n in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                return json.load(r).get('items', [])
        except Exception as e:
            if n == tries - 1:
                print(f'  ! {word}: {e}', file=sys.stderr)
                return []
            time.sleep(3 * (n + 1))

manifest, missing = {}, []
for syl, entries in SETS.items():
    line = []
    for tone, (hanzi, pinyin, meaning) in enumerate(entries, 1):
        items = forvo(hanzi)
        refs = []
        for i, item in enumerate(items):
            src = item.get('pathmp3')
            if not src:
                continue
            dest = os.path.join(MEDIA, f'{syl}{tone}_{i}.mp3')
            try:
                with urllib.request.urlopen(urllib.request.Request(src, headers=UA), timeout=60) as r, \
                     open(dest, 'wb') as f:
                    f.write(r.read())
                refs.append(os.path.basename(dest))
            except Exception as e:
                print(f'  ! dl {hanzi}: {e}', file=sys.stderr)
            time.sleep(0.4)
        if refs:
            manifest[hanzi] = refs
        else:
            missing.append((hanzi, pinyin))
        line.append(f'{hanzi}{len(refs)}')
        time.sleep(0.8)
    print(f'{syl:6} ' + ' '.join(line))

json.dump({'found': manifest, 'missing': missing}, open('mono-manifest.json','w',encoding='utf-8'),
          ensure_ascii=False, indent=2)
print(f'\nFound {len(manifest)}/100   missing {len(missing)}')
if missing:
    print('missing:', ' '.join(f'{h}({p})' for h, p in missing))
