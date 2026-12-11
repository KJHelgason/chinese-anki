#!/usr/bin/env python3
"""Build Conversational_Mandarin.apkg:
Three high-ROI subdecks designed specifically to bridge HSK 1/2 -> real conversation:
  01 Fillers, Reactions & Survival (45 notes x 2 cards: Active Speaking + Listening)
  02 Spoken Grammar Frames         (35 notes x 2 cards: Active Recall + Listening)
  03 Co-worker & Daily Dialogues   (30 notes x 1 card:  Audio-first Respond)
"""
import json
import sys
from pathlib import Path
import genanki

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "data"))
from conversational_data import FILLERS, FRAMES, WORKPLACE_DIALOGUES  # noqa: E402

MEDIA_DIR = ROOT / "media" / "conversational"
MANIFEST = ROOT / "data" / "manifests" / "conversational-audio-manifest.json"
OUT = ROOT / "dist" / "Conversational_Mandarin.apkg"

FILLER_MODEL_ID = 1607393201
FRAME_MODEL_ID = 1607393202
DLG_MODEL_ID = 1607393203

DECK_FILLERS = 2059400501
DECK_FRAMES = 2059400502
DECK_DLGS = 2059400503

CSS = """
.card { font-family: system-ui, -apple-system, sans-serif; text-align: center;
        background: #fdfdfc; color: #1a1a1a; padding: 24px 16px; }
.nightMode.card { background: #1e1e20; color: #eee; }
.hanzi   { font-size: 46px; line-height: 1.3; margin: 10px 0; }
.sent    { font-size: 30px; line-height: 1.45; margin: 10px 0; }
.pinyin  { font-size: 21px; color: #b4453c; margin: 6px 0; }
.nightMode .pinyin { color: #ff8a7a; }
.meaning { font-size: 20px; color: #333; margin: 8px 0; font-weight: 500; }
.nightMode .meaning { color: #ddd; }
.note    { font-size: 15px; color: #666; max-width: 520px; margin: 10px auto; line-height: 1.45; }
.nightMode .note { color: #aaa; }
.frame   { font-size: 26px; font-weight: 600; color: #2b5b84; margin: 8px 0; }
.nightMode .frame { color: #7eb6e6; }
.ex      { margin-top: 20px; padding-top: 16px; border-top: 1px dashed #ccc; }
.nightMode .ex { border-top-color: #444; }
.ex .sent { font-size: 24px; }
.ex .pinyin { font-size: 17px; }
.ex .meaning { font-size: 16px; font-weight: 400; color: #555; }
.nightMode .ex .meaning { color: #aaa; }
.role    { font-size: 12px; letter-spacing: .14em; color: #999; text-transform: uppercase; margin-top: 14px; }
.badge   { font-size: 13px; letter-spacing: .08em; color: #888;
           border: 1px solid #ccc; border-radius: 999px;
           padding: 3px 12px; display: inline-block; margin-top: 16px; }
.nightMode .badge { border-color: #555; color: #aaa; }
.prompt  { font-size: 16px; color: #888; margin-bottom: 14px; }
details.peek { margin: 16px auto 0; max-width: 520px; }
details.peek summary { cursor: pointer; font-size: 14px; color: #888;
                       border: 1px solid #ddd; border-radius: 999px;
                       padding: 4px 14px; display: inline-block; list-style: none; }
.nightMode details.peek summary { border-color: #444; color: #aaa; }
details.peek[open] summary { margin-bottom: 10px; }
hr#answer { border: none; border-top: 1px solid #ddd; margin: 22px 0; }
.nightMode hr#answer { border-top-color: #444; }
"""

filler_model = genanki.Model(
    FILLER_MODEL_ID,
    "Mandarin Spoken Phrase",
    fields=[
        {"name": n}
        for n in (
            "Phrase",
            "Pinyin",
            "Meaning",
            "UsageNote",
            "PhraseAudio",
            "Example",
            "ExamplePinyin",
            "ExampleEnglish",
            "ExampleAudio",
        )
    ],
    templates=[
        {
            "name": "Speak",
            "qfmt": (
                '<div class="role">say in natural mandarin</div>'
                '<div class="meaning">{{Meaning}}</div>'
                '<div class="note">{{UsageNote}}</div>'
            ),
            "afmt": (
                '<div class="hanzi">{{Phrase}}</div>'
                '<div class="pinyin">{{Pinyin}}</div>'
                '<div class="meaning">{{Meaning}}</div>'
                '<div class="note">{{UsageNote}}</div>'
                '<div class="ex"><div class="sent">{{Example}}</div>'
                '<div class="pinyin">{{ExamplePinyin}}</div>'
                '<div class="meaning">{{ExampleEnglish}}</div>{{ExampleAudio}}</div>'
            ),
        },
        {
            "name": "Listening",
            "qfmt": (
                '<div class="prompt">Hear the phrase in context</div>{{ExampleAudio}}'
                '<details class="peek"><summary>Peek hanzi</summary>'
                '<div class="sent">{{Example}}</div></details>'
            ),
            "afmt": (
                '<div class="hanzi">{{Phrase}}</div>'
                '<div class="pinyin">{{Pinyin}}</div>'
                '<div class="meaning">{{Meaning}}</div>'
                '<div class="note">{{UsageNote}}</div>'
                '<hr id="answer"><div class="sent">{{Example}}</div>'
                '<div class="pinyin">{{ExamplePinyin}}</div>'
                '<div class="meaning">{{ExampleEnglish}}</div>'
            ),
        },
    ],
    css=CSS,
)

frame_model = genanki.Model(
    FRAME_MODEL_ID,
    "Mandarin Grammar Frame",
    fields=[
        {"name": n}
        for n in (
            "Frame",
            "FramePinyin",
            "FrameMeaning",
            "SpeakPrompt",
            "Example",
            "ExamplePinyin",
            "ExampleEnglish",
            "ExampleAudio",
        )
    ],
    templates=[
        {
            "name": "Speak Frame",
            "qfmt": (
                '<div class="role">use this pattern aloud</div>'
                '<div class="frame">{{Frame}}</div>'
                '<div class="note">{{FrameMeaning}}</div>'
                '<hr id="answer">'
                '<div class="meaning">{{SpeakPrompt}}</div>'
            ),
            "afmt": (
                '<div class="frame">{{Frame}} &nbsp;·&nbsp; {{FramePinyin}}</div>'
                '<div class="note">{{FrameMeaning}}</div>'
                '<hr id="answer">'
                '<div class="sent">{{Example}}</div>{{ExampleAudio}}'
                '<div class="pinyin">{{ExamplePinyin}}</div>'
                '<div class="meaning">{{ExampleEnglish}}</div>'
            ),
        },
        {
            "name": "Listening",
            "qfmt": (
                '<div class="prompt">Listen &amp; spot the pattern</div>{{ExampleAudio}}'
                '<details class="peek"><summary>Peek hanzi</summary>'
                '<div class="sent">{{Example}}</div></details>'
            ),
            "afmt": (
                '<div class="sent">{{Example}}</div>'
                '<div class="pinyin">{{ExamplePinyin}}</div>'
                '<div class="meaning">{{ExampleEnglish}}</div>'
                '<hr id="answer">'
                '<div class="frame">{{Frame}}</div>'
                '<div class="note">{{FramePinyin}} — {{FrameMeaning}}</div>'
            ),
        },
    ],
    css=CSS,
)

dlg_model = genanki.Model(
    DLG_MODEL_ID,
    "Mandarin Real-Life Dialogue",
    fields=[
        {"name": n}
        for n in (
            "Topic",
            "Question",
            "QuestionPinyin",
            "QuestionEnglish",
            "QuestionAudio",
            "Answer",
            "AnswerPinyin",
            "AnswerEnglish",
            "AnswerAudio",
        )
    ],
    templates=[
        {
            "name": "Respond",
            "qfmt": (
                '<div class="role">{{Topic}} · listen &amp; reply aloud</div>{{QuestionAudio}}'
                '<details class="peek"><summary>Peek question</summary>'
                '<div class="sent">{{Question}}</div></details>'
                '<div class="prompt" style="margin-top:18px">Give your own Mandarin reply, then flip</div>'
            ),
            "afmt": (
                '<div class="role">they said</div><div class="sent">{{Question}}</div>'
                '<div class="pinyin">{{QuestionPinyin}}</div>'
                '<div class="meaning">{{QuestionEnglish}}</div>'
                '<hr id="answer"><div class="role">natural reply</div>'
                '<div class="sent">{{Answer}}</div>{{AnswerAudio}}'
                '<div class="pinyin">{{AnswerPinyin}}</div>'
                '<div class="meaning">{{AnswerEnglish}}</div>'
                '<div class="badge">{{Topic}}</div>'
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
    media = set()

    def use(*fns: str) -> None:
        for fn in fns:
            if fn:
                media.add(str(MEDIA_DIR / fn))

    d_fillers = genanki.Deck(DECK_FILLERS, "Chinese::Conversational Bridge::01 Fillers, Reactions & Survival")
    for i, (phrase, py, meaning, note_txt, ex_zh, ex_py, ex_en) in enumerate(FILLERS, 1):
        fp = audio_m[f"filler:{i}:phrase"]
        fe = audio_m[f"filler:{i}:example"]
        use(fp, fe)
        n = genanki.Note(
            model=filler_model,
            tags=["conversational", "fillers"],
            fields=[phrase, py, meaning, note_txt, snd(fp), ex_zh, ex_py, ex_en, snd(fe)],
        )
        n.guid = genanki.guid_for("conv-filler-v1", i, phrase)
        d_fillers.add_note(n)

    d_frames = genanki.Deck(DECK_FRAMES, "Chinese::Conversational Bridge::02 Spoken Grammar Frames")
    for i, (fzh, fpy, fm, prompt, ex_zh, ex_py, ex_en) in enumerate(FRAMES, 1):
        fe = audio_m[f"frame:{i}"]
        use(fe)
        n = genanki.Note(
            model=frame_model,
            tags=["conversational", "grammar-frame"],
            fields=[fzh, fpy, fm, prompt, ex_zh, ex_py, ex_en, snd(fe)],
        )
        n.guid = genanki.guid_for("conv-frame-v1", i, fzh)
        d_frames.add_note(n)

    d_dlgs = genanki.Deck(DECK_DLGS, "Chinese::Conversational Bridge::03 Co-worker & Daily Dialogues")
    for i, (topic, q, qp, qe, a, ap, ae) in enumerate(WORKPLACE_DIALOGUES, 1):
        fq = audio_m[f"dlg:{i}:q"]
        fa = audio_m[f"dlg:{i}:a"]
        use(fq, fa)
        n = genanki.Note(
            model=dlg_model,
            tags=["conversational", "dialogue", topic.lower().replace(" ", "-").replace("&", "and")],
            fields=[topic, q, qp, qe, snd(fq), a, ap, ae, snd(fa)],
        )
        n.guid = genanki.guid_for("conv-dlg-v1", i)
        d_dlgs.add_note(n)

    missing = [m for m in media if not Path(m).exists()]
    if missing:
        raise SystemExit(f"Missing conversational media ({len(missing)}): {missing[:5]}")

    decks = [d_fillers, d_frames, d_dlgs]
    genanki.Package(decks, media_files=sorted(media)).write_to_file(str(OUT))
    nf, ng, nd = len(FILLERS), len(FRAMES), len(WORKPLACE_DIALOGUES)
    print(
        f"Conversational_Mandarin: fillers {nf} (x2) | frames {ng} (x2) | dialogues {nd} "
        f"| cards {nf*2+ng*2+nd} | media {len(media)} -> {OUT.name} ({OUT.stat().st_size/1e6:.1f} MB)"
    )
    return decks, media


if __name__ == "__main__":
    build()
