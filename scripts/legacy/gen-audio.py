#!/usr/bin/env python3
"""Generate Mandarin audio for tone-pairs.csv using edge-tts neural voices.

Produces two recordings per word (one female, one male) so the deck has
speaker variation, and rewrites the CSV with the Audio column filled in.
"""
import asyncio, csv, os, sys, unicodedata
import edge_tts

SRC = 'tone-pairs.csv'
OUT_CSV = 'tone-pairs-audio.csv'
MEDIA = 'media'
VOICES = [('f', 'zh-CN-XiaoxiaoNeural'), ('m', 'zh-CN-YunxiNeural')]

def slug(pinyin):
    s = unicodedata.normalize('NFD', pinyin.lower().replace('ü', 'v'))
    return ''.join(c for c in s if not unicodedata.combining(c) and c.isalnum())

def read_rows(path):
    header, rows = [], []
    with open(path, encoding='utf-8') as f:
        for line in f:
            if line.startswith('#'):
                header.append(line.rstrip('\n'))
            elif line.strip():
                rows.append(next(csv.reader([line])))
    return header, rows

async def synth(text, voice, path):
    await edge_tts.Communicate(text, voice).save(path)

async def main():
    header, rows = read_rows(SRC)
    os.makedirs(MEDIA, exist_ok=True)
    sem = asyncio.Semaphore(6)
    jobs, out = [], []

    for hanzi, pinyin, meaning, _audio, pair, tags in rows:
        tag = pair.replace('+', '').replace('T', '').lower()
        refs = []
        for suffix, voice in VOICES:
            fn = f'tp{tag}_{slug(pinyin)}_{suffix}.mp3'
            refs.append(f'[sound:{fn}]')
            jobs.append((hanzi, voice, os.path.join(MEDIA, fn)))
        out.append([hanzi, pinyin, meaning, ''.join(refs), pair, tags])

    async def run(text, voice, path):
        async with sem:
            for attempt in range(3):
                try:
                    return await synth(text, voice, path)
                except Exception as e:
                    if attempt == 2:
                        print(f'FAILED {path}: {e}', file=sys.stderr)
                    await asyncio.sleep(1 + attempt)

    await asyncio.gather(*(run(*j) for j in jobs))

    with open(OUT_CSV, 'w', newline='', encoding='utf-8') as f:
        f.write('\n'.join(header) + '\n')
        csv.writer(f).writerows(out)

    made = len([f for f in os.listdir(MEDIA) if f.endswith('.mp3')])
    print(f'{made}/{len(jobs)} audio files in {MEDIA}/')
    print(f'{len(out)} rows -> {OUT_CSV}')

asyncio.run(main())
