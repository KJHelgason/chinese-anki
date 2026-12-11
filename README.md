# Chinese Anki Decks

Personal Mandarin Chinese Anki decks, source datasets, backed-up human audio recordings, and reproducible build scripts.

## Decks (`dist/`)

| Deck | Type | Notes / Cards | Audio Source | Key Features |
| :--- | :--- | :--- | :--- | :--- |
| **`TonePairs.apkg`** | Upgraded (in-place) | 80 notes / 160 cards | Human (Commons + Forvo) | **1 clip per word** (no double playback); original Anki GUIDs preserved |
| **`ToneSyllables.apkg`** | Upgraded (in-place) | 100 notes / 100 cards | Human (Forvo) | **1 clip per syllable** (no double playback or back auto-replay); original GUIDs preserved |
| **`HSK1.apkg`** | Upgraded (in-place) | 426 notes / 579 cards | Human (Forvo words) + `edge-tts` | **1 clip per word & sentence**; natural colloquial Mandarin sentences & dialogues; audio-first listening with tap-to-peek Hanzi; all 426 original GUIDs preserved |
| **`HSK2_Spoken.apkg`** | **New** | 180 notes / 330 cards | Free `edge-tts` (4 voices) | 150 core HSK 2 spoken words across 10 practical themes + 30 realistic Q&A dialogues |
| **`Conversational_Mandarin.apkg`** | **New** | 110 notes / 190 cards | Free `edge-tts` (4 voices) | 3 subdecks: *Fillers, Reactions & Survival* (45), *Spoken Grammar Frames* (35), *Co-worker & Daily Dialogues* (30) with active speaking + audio-first listening |

---

## How to Import Safely into Anki (One-Click Import, Preserving Review History)

You can import **everything in one go** using `dist/Chinese_All.apkg` (or import individual `.apkg` files if you prefer).

### Step 1: Back up your Anki collection first (30 seconds)
1. Open Anki Desktop and sync first (if you use AnkiWeb / AnkiMobile).
2. Click **File → Create Backup** (or **File → Export → Anki Collection Package (.colpkg)** with media & scheduling included).

### Step 2: Import `dist/Chinese_All.apkg` in one go
Every existing note keeps its **exact original GUID, Note Type ID, field list, and Deck ID**, so Anki updates your existing 606 notes in-place (preserving 100% of your review history) and adds the 290 new HSK 2 + Conversational Bridge notes in the same import.

1. Click **File → Import…** and select `dist/Chinese_All.apkg`.
2. In Anki's import dialog, set:
   - **Updates → Update notes:** `Always` (updates the old double-audio fields & textbook sentences in-place)
   - **Updates → Update note types:** **Checked / ON** (applies the audio-first + tap-to-peek templates and removes back-side auto-replay)
   - **Updates → Update deck configs:** Leave **OFF** (keeps your existing FSRS / daily limits)
3. Click **Import**.
4. Verify the summary shows **606 notes updated** (`TonePairs` 80 + `ToneSyllables` 100 + `HSK1` 426) and **290 notes added** (`HSK2_Spoken` 180 + `Conversational_Mandarin` 110).
5. Sync to AnkiWeb / mobile, and optionally run **Tools → Check Media → Delete Unused** to clear old duplicate audio files.

### Suggested Starting Pace
- Keep total Anki time around **15–20 min/day**.
- Start `Conversational Bridge::01 Fillers, Reactions & Survival` right away (5 new cards/day) — immediate payoff with your co-worker and teacher.
- Add `HSK 2 Spoken` at 5–10 new cards/day as your HSK 1 reviews wind down.

---

## Rebuilding / Editing Decks

Uses `uv` + free `edge-tts` (no paid API keys required). All paid human Forvo/Commons audio files are permanently backed up in git under `media/`.

```bash
# 1. Regenerate any missing/changed TTS audio clips
uv run scripts/gen_audio.py

# 2. Build all 5 .apkg files into dist/
uv run scripts/build_all.py

# 3. Verify 100% GUID parity, single playback, and media integrity
uv run scripts/verify_decks.py
```

## Repo Structure

```text
chinese-anki/
├── data/
│   ├── legacy_guids.json      # Frozen original Anki GUIDs for safe in-place updates
│   ├── hsk1_data.py           # Upgraded HSK 1 (153 words, natural spoken examples)
│   ├── hsk1_extra.py          # Upgraded HSK 1 (75 practice sentences + 45 dialogues)
│   ├── hsk2_data.py           # HSK 2 Spoken Core (150 words + 30 dialogues)
│   ├── conversational_data.py # Fillers/reactions, spoken grammar frames, co-worker dialogues
│   ├── tone-pairs-final.csv   # Tone Pairs source
│   ├── monosyllables.py       # Tone Syllables source
│   └── manifests/             # Audio clip manifests
├── media/                     # Human Forvo/Commons audio (tracked in git) + TTS cache
├── scripts/                   # Builders, audio generator, verifier, and legacy/ archive
└── dist/                      # Built .apkg files ready to import (gitignored)
```
