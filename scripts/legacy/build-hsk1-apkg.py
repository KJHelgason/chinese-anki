#!/usr/bin/env python3
"""HSK 1 deck: 15 lesson subdecks with word notes (2 cards), sentence notes (1 card),
extra practice sentences and question/answer dialogue notes.

Sentence audio plays slow first, then natural speed. Note GUIDs are pinned so that
re-importing updates existing cards (and keeps review history) instead of duplicating.
"""
import json, os, genanki
from hsk1_data import LESSONS
from hsk1_extra import SENTENCES, DIALOGUES

MEDIA, OUT = 'media-hsk1', 'HSK1.apkg'
WORD_MODEL_ID, SENT_MODEL_ID, DLG_MODEL_ID, DECK_BASE = 1607392555, 1607392666, 1607392777, 2059400300
words_m = json.load(open('hsk1-words-manifest.json', encoding='utf-8'))['found']
sent_m  = json.load(open('hsk1-sent-manifest.json', encoding='utf-8'))     # original natural-speed clips
a2      = json.load(open('hsk1-audio2-manifest.json', encoding='utf-8'))   # slow (+ natural for new material)

CSS = """
.card { font-family: system-ui, -apple-system, sans-serif; text-align: center;
        background: #fdfdfc; color: #1a1a1a; padding: 24px 16px; }
.nightMode.card { background: #1e1e20; color: #eee; }
.hanzi   { font-size: 60px; line-height: 1.25; margin: 10px 0; }
.sent    { font-size: 36px; line-height: 1.4; margin: 10px 0; }
.pinyin  { font-size: 26px; color: #b4453c; margin: 6px 0; }
.nightMode .pinyin { color: #ff8a7a; }
.meaning { font-size: 19px; color: #555; margin: 6px 0; }
.nightMode .meaning { color: #aaa; }
.ex      { margin-top: 22px; padding-top: 16px; border-top: 1px dashed #ccc; }
.nightMode .ex { border-top-color: #444; }
.ex .sent { font-size: 26px; }
.ex .pinyin { font-size: 18px; }
.ex .meaning { font-size: 16px; }
.role    { font-size: 13px; letter-spacing: .12em; color: #999; text-transform: uppercase; margin-top: 14px; }
.lesson  { font-size: 13px; letter-spacing: .1em; color: #999; margin-top: 18px; }
.prompt  { font-size: 17px; color: #888; margin-bottom: 18px; }
hr#answer { border: none; border-top: 1px solid #ddd; margin: 22px 0; }
.nightMode hr#answer { border-top-color: #444; }
"""

WORD_BACK = """<div class="pinyin">{{Pinyin}}</div>
<div class="meaning">{{Meaning}}</div>
<div class="ex"><div class="sent">{{Sentence}}</div>
<div class="pinyin">{{SentencePinyin}}</div>
<div class="meaning">{{SentenceEnglish}}</div>{{SentenceAudio}}</div>
<div class="lesson">{{Lesson}}</div>"""

word_model = genanki.Model(WORD_MODEL_ID, 'HSK 1 Word',
    fields=[{'name': n} for n in ('Hanzi','Pinyin','Meaning','Audio','Sentence',
                                  'SentencePinyin','SentenceEnglish','SentenceAudio','Lesson')],
    templates=[
        {'name': 'Recognition',
         'qfmt': '<div class="hanzi">{{Hanzi}}</div>',
         'afmt': '{{FrontSide}}<hr id="answer">{{Audio}}' + WORD_BACK},
        {'name': 'Listening',
         'qfmt': '<div class="prompt">What word?</div>{{Audio}}',
         'afmt': '<div class="hanzi">{{Hanzi}}</div><hr id="answer">' + WORD_BACK},
    ], css=CSS)

sent_model = genanki.Model(SENT_MODEL_ID, 'HSK 1 Sentence',
    fields=[{'name': n} for n in ('Sentence','Pinyin','English','Audio','KeyWord','Lesson')],
    templates=[{'name': 'Listening',
        'qfmt': '<div class="sent">{{Sentence}}</div>{{Audio}}',
        'afmt': '{{FrontSide}}<hr id="answer">'
                '<div class="pinyin">{{Pinyin}}</div><div class="meaning">{{English}}</div>'
                '<div class="lesson">{{Lesson}} &nbsp;·&nbsp; {{KeyWord}}</div>'}],
    css=CSS)

dlg_model = genanki.Model(DLG_MODEL_ID, 'HSK 1 Dialogue',
    fields=[{'name': n} for n in ('Question','QuestionPinyin','QuestionEnglish','QuestionAudio',
                                  'Answer','AnswerPinyin','AnswerEnglish','AnswerAudio','Lesson')],
    templates=[{'name': 'Respond',
        'qfmt': '<div class="role">question</div><div class="sent">{{Question}}</div>{{QuestionAudio}}'
                '<div class="prompt" style="margin-top:20px">Say an answer, then flip</div>',
        'afmt': '<div class="role">question</div><div class="sent">{{Question}}</div>'
                '<div class="pinyin">{{QuestionPinyin}}</div><div class="meaning">{{QuestionEnglish}}</div>'
                '<hr id="answer"><div class="role">answer</div><div class="sent">{{Answer}}</div>{{AnswerAudio}}'
                '<div class="pinyin">{{AnswerPinyin}}</div><div class="meaning">{{AnswerEnglish}}</div>'
                '<div class="lesson">{{Lesson}}</div>'}],
    css=CSS)

def snd(*fns): return ''.join(f'[sound:{f}]' for f in fns if f)

decks, media = [], set()
def use(*fns):
    for f in fns:
        if f: media.add(os.path.join(MEDIA, f))

for num, title, ws in LESSONS:
    deck = genanki.Deck(DECK_BASE + num, f'Chinese::HSK 1::L{num:02} {title}')
    label = f'HSK 1 · Lesson {num}'
    tags = ['hsk1', f'lesson-{num:02}']

    for i, (hanzi, py, meaning, sent, sent_py, sent_en) in enumerate(ws, 1):
        w_refs = words_m[hanzi]; normal = sent_m[sent]; slow = a2[f'sent:{num}:{i}']['slow']
        use(*w_refs, normal, slow)
        s_audio_old = snd(normal)                       # what the previously imported notes contained
        s_audio_new = snd(slow, normal)                 # slow first, then natural speed

        old_word_fields = [hanzi, py, meaning, snd(*w_refs), sent, sent_py, sent_en, s_audio_old, label]
        n = genanki.Note(model=word_model, tags=tags + ['word'],
            fields=[hanzi, py, meaning, snd(*w_refs), sent, sent_py, sent_en, s_audio_new, label])
        n.guid = genanki.guid_for(*old_word_fields)     # pin to the GUID Anki already has
        deck.add_note(n)

        old_sent_fields = [sent, sent_py, sent_en, s_audio_old, hanzi, label]
        n = genanki.Note(model=sent_model, tags=tags + ['sentence'],
            fields=[sent, sent_py, sent_en, s_audio_new, hanzi, label])
        n.guid = genanki.guid_for(*old_sent_fields)
        deck.add_note(n)

    for i, (text, py, en) in enumerate(SENTENCES[num], 1):
        c = a2[f'extra:{num}:{i}']; use(c['slow'], c['normal'])
        n = genanki.Note(model=sent_model, tags=tags + ['sentence', 'practice'],
            fields=[text, py, en, snd(c['slow'], c['normal']), 'practice', label])
        n.guid = genanki.guid_for('hsk1-extra', num, i)
        deck.add_note(n)

    for i, (q, qp, qe, a, ap, ae) in enumerate(DIALOGUES[num], 1):
        cq, ca = a2[f'dlg:{num}:{i}:q'], a2[f'dlg:{num}:{i}:a']
        use(cq['slow'], cq['normal'], ca['slow'], ca['normal'])
        n = genanki.Note(model=dlg_model, tags=tags + ['dialogue'],
            fields=[q, qp, qe, snd(cq['slow'], cq['normal']), a, ap, ae, snd(ca['slow'], ca['normal']), label])
        n.guid = genanki.guid_for('hsk1-dialogue', num, i)
        deck.add_note(n)
    decks.append(deck)

missing = [m for m in media if not os.path.exists(m)]
if missing: raise SystemExit(f'missing media: {missing[:5]}')
genanki.Package(decks, media_files=sorted(media)).write_to_file(OUT)
nw = sum(len(ws) for _,_,ws in LESSONS); nx = sum(map(len, SENTENCES.values())); nd = sum(map(len, DIALOGUES.values()))
print(f'{len(decks)} lessons | words {nw} (x2 cards) | sentences {nw}+{nx} | dialogues {nd} | cards {nw*2+nw+nx+nd} | media {len(media)}')
print(f'{os.path.getsize(OUT)/1e6:.1f} MB -> {OUT}')
