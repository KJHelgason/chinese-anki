#!/usr/bin/env python3
"""Merge human (Commons) + TTS audio into one Anki-ready deck.

Priority: human recordings > TTS. Renames to ASCII filenames, tags each
note with its audio source so TTS cards can be upgraded later.
"""
import csv, json, os, shutil, unicodedata

MEDIA = 'media-final'
os.makedirs(MEDIA, exist_ok=True)

def slug(pinyin):
    s = unicodedata.normalize('NFD', pinyin.lower().replace('ü', 'v'))
    return ''.join(c for c in s if not unicodedata.combining(c) and c.isalnum())

rows = [next(csv.reader([l])) for l in open('tone-pairs.csv', encoding='utf-8')
        if l.strip() and not l.startswith('#')]
manifest = json.load(open('commons-manifest.json', encoding='utf-8'))
human_words = set(manifest['found'])

out, n_human, n_tts = [], 0, 0
for hanzi, pinyin, meaning, _a, pair, tags in rows:
    tag = pair.replace('+', '').replace('T', '').lower()
    base = f'tp{tag}_{slug(pinyin)}'
    refs = []

    if hanzi in human_words:
        for i in range(2):
            src = f'media-human/{hanzi}_{i}.wav'
            if os.path.exists(src):
                dest = f'{base}_h{i}.wav'
                shutil.copy(src, os.path.join(MEDIA, dest))
                refs.append(f'[sound:{dest}]')
    if refs:
        source, n_human = 'src-human', n_human + 1
    else:
        for suffix in ('f', 'm'):
            src = f'media/{base}_{suffix}.mp3'
            if os.path.exists(src):
                shutil.copy(src, os.path.join(MEDIA, f'{base}_{suffix}.mp3'))
                refs.append(f'[sound:{base}_{suffix}.mp3]')
        source, n_tts = 'src-tts', n_tts + 1

    out.append([hanzi, pinyin, meaning, ''.join(refs), pair, f'{tags} {source}'])

with open('tone-pairs-final.csv', 'w', newline='', encoding='utf-8') as f:
    f.write('#separator:comma\n#html:false\n')
    f.write('#columns:Hanzi,Pinyin,Meaning,Audio,TonePair,tags\n#tags column:6\n')
    csv.writer(f).writerows(out)

missing = [r[0] for r in out if not r[3]]
print(f'human: {n_human}   tts: {n_tts}   no audio: {len(missing)}')
print(f'{len(os.listdir(MEDIA))} files in {MEDIA}/')
if missing:
    print('no audio:', ' '.join(missing))
