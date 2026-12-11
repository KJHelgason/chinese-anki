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

## How to Import Safely into Anki (Preserving Review History)

### Step 1: Back up your Anki collection first (30 seconds)
1. Open Anki Desktop and sync first (if you use AnkiWeb / AnkiMobile).
2. Click **File → Create Backup** (or **File → Export → Anki Collection Package (.colpkg)** with media & scheduling included).

### Step 2: Import the 3 upgraded decks (`TonePairs.apkg`, `ToneSyllables.apkg`, `HSK1.apkg`)
Every existing note keeps its **exact original GUID, Note Type ID, field list, and Deck ID**, so Anki updates your existing cards in-place without resetting any scheduling or review history.

For each of the 3 upgraded `.apkg` files in `dist/`:
1. Click **File → Import…** and select the `.apkg` file.
2. In Anki's import dialog, check these exact settings:
   - **Updates → Update notes:** `Always` (updates the old double-audio fields and textbook sentences to the upgraded versions)
   - **Updates → Update note types:** **Checked / ON** (updates card templates to audio-first listening with tap-to-peek Hanzi and removes back-side auto-replay)
   - **Updates → Update deck configs:** Optional (leave OFF to keep your existing FSRS / daily limits)
3. Click **Import**.
4. Verify the summary shows **Notes updated** (e.g., `80 updated` for TonePairs, `100 updated` for ToneSyllables, `426 updated` for HSK1) and **0 added / 0 duplicates**.

### Step 3: Import the 2 new conversational bridge decks
1. Import `dist/HSK2_Spoken.apkg` and `dist/Conversational_Mandarin.apkg` via **File → Import…** (default settings are fine — all notes are new and land cleanly under `Chinese::HSK 2 Spoken` and `Chinese::Conversational Bridge`).
2. Sync to AnkiWeb / mobile, and optionally run **Tools → Check Media** later to clean up old unused duplicate audio files from your collection.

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
