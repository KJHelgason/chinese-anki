#!/usr/bin/env python3
"""Build an Anki CSV + media list from a folder of Tone Perfect audio files.

Usage:  python3 build-tone-deck.py /path/to/audio [--limit-syllables ma,ba,li]

Expects filenames encoding syllable+tone and a speaker id, e.g. ma1_MV1_MP3.mp3.
If the pattern doesn't match your files, it prints samples so the regex can be fixed.
"""
import argparse, csv, os, re, sys

# syllable letters, then tone digit 1-4, then anything containing a speaker code
PATTERN = re.compile(r'^(?P<syl>[a-z]+)(?P<tone>[1-4])[_-](?P<spk>[A-Za-z]+\d+)', re.I)

ap = argparse.ArgumentParser()
ap.add_argument('audio_dir')
ap.add_argument('--limit-syllables', default='')
ap.add_argument('--out', default='tone-perception.csv')
a = ap.parse_args()

keep = {s.strip().lower() for s in a.limit_syllables.split(',') if s.strip()}
rows, unmatched = [], []

for fn in sorted(os.listdir(a.audio_dir)):
    if not fn.lower().endswith(('.mp3', '.wav')):
        continue
    m = PATTERN.match(fn)
    if not m:
        unmatched.append(fn)
        continue
    syl, tone, spk = m['syl'].lower(), m['tone'], m['spk']
    if keep and syl not in keep:
        continue
    rows.append([f'[sound:{fn}]', tone, syl, spk, f'tone-{tone} spk-{spk}'])

if unmatched:
    print(f'{len(unmatched)} files did not match the pattern, e.g.:', file=sys.stderr)
    for f in unmatched[:5]:
        print('   ', f, file=sys.stderr)

with open(a.out, 'w', newline='', encoding='utf-8') as f:
    f.write('#separator:comma\n#html:false\n#tags column:5\n')
    csv.writer(f).writerows(rows)

print(f'{len(rows)} cards -> {a.out}')
print(f'Now copy the audio files into your Anki collection.media folder.')
