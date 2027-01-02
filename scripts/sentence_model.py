"""Shared Mandarin Sentence note type for standalone short-sentence reading cards.

Front: Pure Chinese characters (no audio spoiler).
Back:  Audio on reveal + Pinyin + English + Lesson & KeyWord.
"""
import genanki

SENTENCE_MODEL_ID = 1607393401

CSS = """
.card { font-family: system-ui, -apple-system, sans-serif; text-align: center;
        background: #fdfdfc; color: #1a1a1a; padding: 24px 16px; }
.nightMode.card { background: #1e1e20; color: #eee; }
.sent    { font-size: 34px; line-height: 1.45; margin: 12px 0; }
.pinyin  { font-size: 22px; color: #b4453c; margin: 6px 0; }
.nightMode .pinyin { color: #ff8a7a; }
.meaning { font-size: 19px; color: #555; margin: 8px 0; }
.nightMode .meaning { color: #aaa; }
.lesson  { font-size: 13px; letter-spacing: .08em; color: #999; margin-top: 18px; }
hr#answer { border: none; border-top: 1px solid #ddd; margin: 22px 0; }
.nightMode hr#answer { border-top-color: #444; }
"""

sentence_model = genanki.Model(
    SENTENCE_MODEL_ID,
    "Mandarin Sentence",
    fields=[{"name": n} for n in ("Sentence", "Pinyin", "English", "Audio", "KeyWord", "Lesson")],
    templates=[
        {
            "name": "Read Sentence",
            "qfmt": '<div class="sent">{{Sentence}}</div>',
            "afmt": (
                '<div class="sent">{{Sentence}}</div><hr id="answer">{{Audio}}'
                '<div class="pinyin">{{Pinyin}}</div>'
                '<div class="meaning">{{English}}</div>'
                '<div class="lesson">{{Lesson}} &nbsp;·&nbsp; {{KeyWord}}</div>'
            ),
        }
    ],
    css=CSS,
)
