#!/usr/bin/env python3
"""Neural TTS for every HSK 1 example sentence, alternating female/male voices."""
import asyncio, json, os, sys, unicodedata
import edge_tts
from hsk1_data import LESSONS

MEDIA = 'media-hsk1'; os.makedirs(MEDIA, exist_ok=True)
VOICES = ['zh-CN-XiaoxiaoNeural', 'zh-CN-YunxiNeural']

def slug(py):
    s = unicodedata.normalize('NFD', py.lower().replace('ü', 'v'))
    return ''.join(c for c in s if not unicodedata.combining(c) and c.isalnum())

async def main():
    sem = asyncio.Semaphore(5); jobs = []; manifest = {}
    async def synth(text, voice, path):
        async with sem:
            for n in range(3):
                try:
                    await edge_tts.Communicate(text, voice).save(path); return
                except Exception as e:
                    if n == 2: print(f'FAILED {text}: {e}', file=sys.stderr)
                    await asyncio.sleep(1 + n)
    k = 0
    for num, _, ws in LESSONS:
        for i, (hanzi, py, _m, sent, *_ ) in enumerate(ws, 1):
            fn = f'hsk1s_{num:02}_{i:02}_{slug(py)}.mp3'
            jobs.append(synth(sent, VOICES[k % 2], os.path.join(MEDIA, fn)))
            manifest[sent] = fn; k += 1
    await asyncio.gather(*jobs)
    json.dump(manifest, open('hsk1-sent-manifest.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    made = sum(os.path.exists(os.path.join(MEDIA, f)) for f in manifest.values())
    print(f'{made}/{len(manifest)} sentence clips')
asyncio.run(main())
