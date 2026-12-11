#!/usr/bin/env python3
"""Slow-rate TTS for all HSK 1 sentences; slow + natural for the extra material.
Female = Xiaoxiao, male = Yunyang (news-anchor voice, crisp articulation)."""
import asyncio, json, os, sys, unicodedata
import edge_tts
from hsk1_data import LESSONS
from hsk1_extra import SENTENCES, DIALOGUES

MEDIA = 'media-hsk1'; SLOW = '-15%'
F, M = 'zh-CN-XiaoxiaoNeural', 'zh-CN-YunyangNeural'

def slug(py):
    s = unicodedata.normalize('NFD', py.lower().replace('ü', 'v'))
    return ''.join(c for c in s if not unicodedata.combining(c) and c.isalnum())

jobs, manifest = [], {}          # manifest[id] = {'slow': fn, 'normal': fn}
def add(key, text, voice, stem, normal=True):
    manifest[key] = {'slow': f'{stem}_slow.mp3'}
    jobs.append((text, voice, SLOW, manifest[key]['slow']))
    if normal:
        manifest[key]['normal'] = f'{stem}.mp3'
        jobs.append((text, voice, '+0%', manifest[key]['normal']))

k = 0
for num, _, ws in LESSONS:
    for i, (hanzi, py, _m, sent, *_ ) in enumerate(ws, 1):   # existing sentences: slow only (normal exists)
        add(f'sent:{num}:{i}', sent, [F, M][k % 2], f'hsk1s_{num:02}_{i:02}_{slug(py)}', normal=False); k += 1
    for i, (text, *_ ) in enumerate(SENTENCES[num], 1):
        add(f'extra:{num}:{i}', text, [F, M][i % 2], f'hsk1x_{num:02}_{i:02}')
    for i, (q, _qp, _qe, a, *_ ) in enumerate(DIALOGUES[num], 1):
        add(f'dlg:{num}:{i}:q', q, F, f'hsk1d_{num:02}_{i:02}_q')
        add(f'dlg:{num}:{i}:a', a, M, f'hsk1d_{num:02}_{i:02}_a')

async def main():
    sem = asyncio.Semaphore(5)
    async def synth(text, voice, rate, fn):
        path = os.path.join(MEDIA, fn)
        async with sem:
            for n in range(3):
                try:
                    await edge_tts.Communicate(text, voice, rate=rate).save(path); return
                except Exception as e:
                    if n == 2: print(f'FAILED {fn}: {e}', file=sys.stderr)
                    await asyncio.sleep(1 + n)
    await asyncio.gather(*(synth(*j) for j in jobs))
asyncio.run(main())

json.dump(manifest, open('hsk1-audio2-manifest.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
want = [fn for _, _, _, fn in jobs]
have = [fn for fn in want if os.path.exists(os.path.join(MEDIA, fn))]
print(f'{len(have)}/{len(want)} clips generated')
