#!/usr/bin/env python3
"""Find Wikimedia Commons human recordings for each word in tone-pairs.csv.

Searches Lingua Libre Mandarin (LL-Q9192 cmn) plus legacy Zh-* naming.
Pass --download to actually fetch; default is a coverage report only.
"""
import csv, json, os, sys, time, urllib.parse, urllib.request

UA = {'User-Agent': 'ToneDeckBuilder/1.0 (personal Mandarin study)'}
API = 'https://commons.wikimedia.org/w/api.php'
FILEPATH = 'https://commons.wikimedia.org/wiki/Special:FilePath/'
AUDIO_EXT = ('.wav', '.ogg', '.oga', '.flac', '.mp3')

def api(params, tries=5):
    url = API + '?' + urllib.parse.urlencode({**params, 'format': 'json'})
    req = urllib.request.Request(url, headers=UA)
    for n in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 429 and n < tries - 1:
                wait = 5 * (2 ** n)
                print(f'  429, backing off {wait}s', file=sys.stderr)
                time.sleep(wait)
                continue
            raise

def candidates(hanzi):
    """Return Commons File: titles that are a pronunciation of exactly this word."""
    hits = []
    for query in (f'{hanzi} filetype:audio',):
        try:
            res = api({'action': 'query', 'list': 'search', 'srsearch': query,
                       'srnamespace': 6, 'srlimit': 30})
        except Exception as e:
            print(f'  ! search failed for {hanzi}: {e}', file=sys.stderr)
            continue
        for item in res.get('query', {}).get('search', []):
            title = item['title']
            name = title[5:] if title.startswith('File:') else title
            low = name.lower()
            if not low.endswith(AUDIO_EXT):
                continue
            stem = os.path.splitext(name)[0]
            # exact-word match: Lingua Libre ends with -<word>, legacy is Zh-<word>
            if stem.endswith('-' + hanzi) or stem == f'Zh-{hanzi}' or stem == f'zh-{hanzi}':
                if '(cmn)' in name or stem.lower().startswith('zh-'):
                    hits.append(name)
    seen, out = set(), []
    for h in hits:
        if h not in seen:
            seen.add(h); out.append(h)
    return out

def read_rows(path):
    with open(path, encoding='utf-8') as f:
        return [next(csv.reader([l])) for l in f if l.strip() and not l.startswith('#')]

def main():
    download = '--download' in sys.argv
    rows = read_rows('tone-pairs.csv')
    os.makedirs('media-human', exist_ok=True)
    found, missing, manifest = 0, [], {}

    for i, row in enumerate(rows, 1):
        hanzi, pinyin = row[0], row[1]
        c = candidates(hanzi)
        if c:
            found += 1
            manifest[hanzi] = c
            print(f'[{i:2}/80] {hanzi:4} {pinyin:12} {len(c)} file(s)')
            if download:
                for n, name in enumerate(c[:2]):
                    ext = os.path.splitext(name)[1]
                    dest = os.path.join('media-human', f'{hanzi}_{n}{ext}')
                    if os.path.exists(dest):
                        continue
                    try:
                        req = urllib.request.Request(
                            FILEPATH + urllib.parse.quote(name.replace(' ', '_')), headers=UA)
                        with urllib.request.urlopen(req, timeout=60) as r, open(dest, 'wb') as f:
                            f.write(r.read())
                    except Exception as e:
                        print(f'  ! download failed {name}: {e}', file=sys.stderr)
                    time.sleep(1.0)
        else:
            missing.append((hanzi, pinyin))
            print(f'[{i:2}/80] {hanzi:4} {pinyin:12} -- none')
        time.sleep(1.0)

    with open('commons-manifest.json', 'w', encoding='utf-8') as f:
        json.dump({'found': manifest, 'missing': missing}, f, ensure_ascii=False, indent=2)

    print(f'\nCoverage: {found}/80 words ({found*100//80}%)')
    print(f'Missing {len(missing)}: ' + ' '.join(h for h, _ in missing))

main()
