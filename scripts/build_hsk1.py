#!/usr/bin/env python3
"""Build upgraded HSK1.apkg:
- 1 top-rated Forvo human clip per word (no more double playback!)
- 1 natural-speed neural TTS clip per sentence/dialogue (multi-voice, no slow+fast double play)
- Natural colloquial spoken Mandarin example sentences & dialogues
- Audio-first listening fronts with tap-to-peek Hanzi
- 100% preserved Model IDs, Deck IDs, field schemas, and note GUIDs from legacy_guids.json
"""
import json
import sys
from pathlib import Path
import genanki

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "data"))
from hsk1_data import LESSONS  # noqa: E402
from hsk1_extra import SENTENCES, DIALOGUES  # noqa: E402

MEDIA_DIR = ROOT / "media" / "hsk1"
OUT = ROOT / "dist" / "HSK1.apkg"
GUIDS_FILE = ROOT / "data" / "legacy_guids.json"
WORDS_MANIFEST = ROOT / "data" / "manifests" / "hsk1-words-manifest.json"
UPGRADED_AUDIO_MANIFEST = ROOT / "data" / "manifests" / "hsk1-upgraded-audio-manifest.json"

WORD_MODEL_ID, SENT_MODEL_ID, DLG_MODEL_ID, DECK_BASE = (
    1607392555,
    1607392666,
    1607392777,
    2059400300,
)

CSS = """
.card { font-family: system-ui, -apple-system, sans-serif; text-align: center;
        background: #fdfdfc; color: #1a1a1a; padding: 24px 16px; }
.nightMode.card { background: #1e1e20; color: #eee; }
.hanzi   { font-size: 60px; line-height: 1.25; margin: 10px 0; }
.sent    { font-size: 34px; line-height: 1.45; margin: 10px 0; }
.pinyin  { font-size: 24px; color: #b4453c; margin: 6px 0; }
.nightMode .pinyin { color: #ff8a7a; }
.meaning { font-size: 19px; color: #555; margin: 6px 0; }
.nightMode .meaning { color: #aaa; }
.ex      { margin-top: 22px; padding-top: 16px; border-top: 1px dashed #ccc; }
.nightMode .ex { border-top-color: #444; }
.ex .sent { font-size: 26px; }
.ex .pinyin { font-size: 18px; }
.ex .meaning { font-size: 16px; }
.role    { font-size: 12px; letter-spacing: .14em; color: #999; text-transform: uppercase; margin-top: 14px; }
.lesson  { font-size: 13px; letter-spacing: .08em; color: #999; margin-top: 18px; }
.prompt  { font-size: 17px; color: #888; margin-bottom: 16px; }
details.peek { margin: 16px auto 0; max-width: 520px; }
details.peek summary { cursor: pointer; font-size: 14px; color: #888;
                       border: 1px solid #ddd; border-radius: 999px;
                       padding: 4px 14px; display: inline-block; list-style: none; }
.nightMode details.peek summary { border-color: #444; color: #aaa; }
details.peek[open] summary { margin-bottom: 10px; }
hr#answer { border: none; border-top: 1px solid #ddd; margin: 22px 0; }
.nightMode hr#answer { border-top-color: #444; }
"""

WORD_BACK = """<div class="pinyin">{{Pinyin}}</div>
<div class="meaning">{{Meaning}}</div>
<div class="ex"><div class="sent">{{Sentence}}</div>
<div class="pinyin">{{SentencePinyin}}</div>
<div class="meaning">{{SentenceEnglish}}</div>{{SentenceAudio}}</div>
<div class="lesson">{{Lesson}}</div>"""

word_model = genanki.Model(
    WORD_MODEL_ID,
    "HSK 1 Word",
    fields=[
        {"name": n}
        for n in (
            "Hanzi",
            "Pinyin",
            "Meaning",
            "Audio",
            "Sentence",
            "SentencePinyin",
            "SentenceEnglish",
            "SentenceAudio",
            "Lesson",
        )
    ],
    templates=[
        {
            "name": "Recognition",
            "qfmt": '<div class="hanzi">{{Hanzi}}</div>',
            "afmt": '{{FrontSide}}<hr id="answer">{{Audio}}' + WORD_BACK,
        },
        {
            "name": "Listening",
            "qfmt": '<div class="prompt">What word?</div>{{Audio}}',
            "afmt": '<div class="hanzi">{{Hanzi}}</div><hr id="answer">' + WORD_BACK,
        },
    ],
    css=CSS,
)

sent_model = genanki.Model(
    SENT_MODEL_ID,
    "HSK 1 Sentence",
    fields=[{"name": n} for n in ("Sentence", "Pinyin", "English", "Audio", "KeyWord", "Lesson")],
    templates=[
        {
            "name": "Listening",
            "qfmt": (
                '<div class="prompt">Listen &amp; understand</div>{{Audio}}'
                '<details class="peek"><summary>Peek hanzi</summary>'
                '<div class="sent">{{Sentence}}</div></details>'
            ),
            "afmt": (
                '<div class="sent">{{Sentence}}</div><hr id="answer">'
                '<div class="pinyin">{{Pinyin}}</div>'
                '<div class="meaning">{{English}}</div>'
                '<div class="lesson">{{Lesson}} &nbsp;·&nbsp; {{KeyWord}}</div>'
            ),
        }
    ],
    css=CSS,
)

dlg_model = genanki.Model(
    DLG_MODEL_ID,
    "HSK 1 Dialogue",
    fields=[
        {"name": n}
        for n in (
            "Question",
            "QuestionPinyin",
            "QuestionEnglish",
            "QuestionAudio",
            "Answer",
            "AnswerPinyin",
            "AnswerEnglish",
            "AnswerAudio",
            "Lesson",
        )
    ],
    templates=[
        {
            "name": "Respond",
            "qfmt": (
                '<div class="role">question</div>{{QuestionAudio}}'
                '<details class="peek"><summary>Peek question</summary>'
                '<div class="sent">{{Question}}</div></details>'
                '<div class="prompt" style="margin-top:18px">Say a natural reply, then flip</div>'
            ),
            "afmt": (
                '<div class="role">question</div><div class="sent">{{Question}}</div>'
                '<div class="pinyin">{{QuestionPinyin}}</div>'
                '<div class="meaning">{{QuestionEnglish}}</div>'
                '<hr id="answer"><div class="role">sample answer</div>'
                '<div class="sent">{{Answer}}</div>{{AnswerAudio}}'
                '<div class="pinyin">{{AnswerPinyin}}</div>'
                '<div class="meaning">{{AnswerEnglish}}</div>'
                '<div class="lesson">{{Lesson}}</div>'
            ),
        }
    ],
    css=CSS,
)


def snd(fn: str) -> str:
    return f"[sound:{fn}]" if fn else ""


def build() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    guids = json.loads(GUIDS_FILE.read_text(encoding="utf-8"))
    words_m = json.loads(WORDS_MANIFEST.read_text(encoding="utf-8"))["found"]
    audio_m = json.loads(UPGRADED_AUDIO_MANIFEST.read_text(encoding="utf-8"))

    decks, media = [], set()

    def use(*fns: str) -> None:
        for fn in fns:
            if fn:
                media.add(str(MEDIA_DIR / fn))

    for num, title, ws in LESSONS:
        deck = genanki.Deck(DECK_BASE + num, f"Chinese::HSK 1::L{num:02} {title}")
        label = f"HSK 1 · Lesson {num}"
        tags = ["hsk1", f"lesson-{num:02}"]

        for i, (hanzi, py, meaning, sent, sent_py, sent_en) in enumerate(ws, 1):
            word_clip = words_m[hanzi][0]  # single top-rated human Forvo clip
            sent_clip = audio_m[f"word:{num}:{i}"]
            use(word_clip, sent_clip)

            n = genanki.Note(
                model=word_model,
                tags=tags + ["word"],
                fields=[hanzi, py, meaning, snd(word_clip), sent, sent_py, sent_en, snd(sent_clip), label],
            )
            n.guid = guids["hsk1_words"][hanzi]
            deck.add_note(n)

            ns = genanki.Note(
                model=sent_model,
                tags=tags + ["sentence"],
                fields=[sent, sent_py, sent_en, snd(sent_clip), hanzi, label],
            )
            ns.guid = guids["hsk1_word_sents"][hanzi]
            deck.add_note(ns)

        for i, (text, py, en) in enumerate(SENTENCES[num], 1):
            clip = audio_m[f"extra:{num}:{i}"]
            use(clip)
            n = genanki.Note(
                model=sent_model,
                tags=tags + ["sentence", "practice"],
                fields=[text, py, en, snd(clip), "practice", label],
            )
            n.guid = guids["hsk1_extra_sents"][f"{num}:{i}"]
            deck.add_note(n)

        for i, (q, qp, qe, a, ap, ae) in enumerate(DIALOGUES[num], 1):
            cq = audio_m[f"dlg:{num}:{i}:q"]
            ca = audio_m[f"dlg:{num}:{i}:a"]
            use(cq, ca)
            n = genanki.Note(
                model=dlg_model,
                tags=tags + ["dialogue"],
                fields=[q, qp, qe, snd(cq), a, ap, ae, snd(ca), label],
            )
            n.guid = guids["hsk1_dialogues"][f"{num}:{i}"]
            deck.add_note(n)

        decks.append(deck)

    missing = [m for m in media if not Path(m).exists()]
    if missing:
        raise SystemExit(f"Missing HSK1 media ({len(missing)}): {missing[:5]}")

    genanki.Package(decks, media_files=sorted(media)).write_to_file(str(OUT))
    nw = sum(len(ws) for _, _, ws in LESSONS)
    nx = sum(map(len, SENTENCES.values()))
    nd = sum(map(len, DIALOGUES.values()))
    print(
        f"HSK1: {len(decks)} lessons | words {nw} (x2) | sentences {nw}+{nx} | dialogues {nd} "
        f"| cards {nw*2+nw+nx+nd} | media {len(media)} -> {OUT.name} ({OUT.stat().st_size/1e6:.1f} MB)"
    )
    return decks, media


if __name__ == "__main__":
    build()
