#!/usr/bin/env python3
"""Build HSK2_Spoken.apkg:
- 150 high-frequency HSK 2 spoken core words across 10 everyday themes
- 30 realistic Q&A dialogues (3 per theme)
- Single crisp natural-speed neural TTS per word & sentence (no double playback)
- Audio-first listening + Recognition word cards, audio-first Respond dialogue cards
- Deterministic pinned GUIDs so future updates preserve Anki review history
"""
import json
import sys
from pathlib import Path
import genanki

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "data"))
from hsk2_data import THEMES, DIALOGUES  # noqa: E402

MEDIA_DIR = ROOT / "media" / "hsk2"
MANIFEST = ROOT / "data" / "manifests" / "hsk2-audio-manifest.json"
OUT = ROOT / "dist" / "HSK2_Spoken.apkg"

WORD_MODEL_ID = 1607393101
DLG_MODEL_ID = 1607393102
DECK_BASE = 2059400400

CSS = """
.card { font-family: system-ui, -apple-system, sans-serif; text-align: center;
        background: #fdfdfc; color: #1a1a1a; padding: 24px 16px; }
.nightMode.card { background: #1e1e20; color: #eee; }
.hanzi   { font-size: 58px; line-height: 1.25; margin: 10px 0; }
.sent    { font-size: 32px; line-height: 1.45; margin: 10px 0; }
.pinyin  { font-size: 23px; color: #b4453c; margin: 6px 0; }
.nightMode .pinyin { color: #ff8a7a; }
.meaning { font-size: 19px; color: #555; margin: 6px 0; }
.nightMode .meaning { color: #aaa; }
.ex      { margin-top: 22px; padding-top: 16px; border-top: 1px dashed #ccc; }
.nightMode .ex { border-top-color: #444; }
.ex .sent { font-size: 25px; }
.ex .pinyin { font-size: 17px; }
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
<div class="lesson">{{Theme}}</div>"""

word_model = genanki.Model(
    WORD_MODEL_ID,
    "HSK 2 Spoken Word",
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
            "Theme",
        )
    ],
    templates=[
        {
            "name": "Listening",
            "qfmt": '<div class="prompt">What word?</div>{{Audio}}',
            "afmt": '<div class="hanzi">{{Hanzi}}</div><hr id="answer">' + WORD_BACK,
        },
        {
            "name": "Recognition",
            "qfmt": '<div class="hanzi">{{Hanzi}}</div>',
            "afmt": '{{FrontSide}}<hr id="answer">{{Audio}}' + WORD_BACK,
        },
    ],
    css=CSS,
)

dlg_model = genanki.Model(
    DLG_MODEL_ID,
    "HSK 2 Spoken Dialogue",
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
            "Theme",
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
                '<div class="lesson">{{Theme}}</div>'
            ),
        }
    ],
    css=CSS,
)


def snd(fn: str) -> str:
    return f"[sound:{fn}]" if fn else ""


def build() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    audio_m = json.loads(MANIFEST.read_text(encoding="utf-8"))
    decks, media = [], set()

    def use(*fns: str) -> None:
        for fn in fns:
            if fn:
                media.add(str(MEDIA_DIR / fn))

    for num, zh_title, en_title, ws in THEMES:
        deck = genanki.Deck(DECK_BASE + num, f"Chinese::HSK 2 Spoken::{num:02} {zh_title} ({en_title})")
        label = f"HSK 2 · {num:02} {en_title}"
        tags = ["hsk2", f"theme-{num:02}"]

        for i, (hz, py, meaning, sent, spy, sen) in enumerate(ws, 1):
            fw = audio_m[f"word:{num}:{i}"]
            fs = audio_m[f"sent:{num}:{i}"]
            use(fw, fs)
            n = genanki.Note(
                model=word_model,
                tags=tags + ["word"],
                fields=[hz, py, meaning, snd(fw), sent, spy, sen, snd(fs), label],
            )
            n.guid = genanki.guid_for("hsk2-word-v1", num, hz)
            deck.add_note(n)

        for i, (q, qp, qe, a, ap, ae) in enumerate(DIALOGUES[num], 1):
            fq = audio_m[f"dlg:{num}:{i}:q"]
            fa = audio_m[f"dlg:{num}:{i}:a"]
            use(fq, fa)
            n = genanki.Note(
                model=dlg_model,
                tags=tags + ["dialogue"],
                fields=[q, qp, qe, snd(fq), a, ap, ae, snd(fa), label],
            )
            n.guid = genanki.guid_for("hsk2-dlg-v1", num, i)
            deck.add_note(n)

        decks.append(deck)

    missing = [m for m in media if not Path(m).exists()]
    if missing:
        raise SystemExit(f"Missing HSK2 media ({len(missing)}): {missing[:5]}")

    genanki.Package(decks, media_files=sorted(media)).write_to_file(str(OUT))
    nw = sum(len(ws) for _, _, _, ws in THEMES)
    nd = sum(map(len, DIALOGUES.values()))
    print(
        f"HSK2_Spoken: {len(decks)} themes | words {nw} (x2) | dialogues {nd} "
        f"| cards {nw*2+nd} | media {len(media)} -> {OUT.name} ({OUT.stat().st_size/1e6:.1f} MB)"
    )
    return decks, media


if __name__ == "__main__":
    build()
