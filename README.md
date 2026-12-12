# Chinese Anki Decks

Personal Mandarin Chinese Anki decks, source datasets, backed-up human audio recordings, and reproducible build scripts.

## Decks (`dist/`)

| Deck | Type | Notes / Cards | Audio Source | Key Features |
| :--- | :--- | :--- | :--- | :--- |
| **`Chinese_All.apkg`** | **One-click bundle** | **1,161 notes / 1,949 cards** | Human + `edge-tts` | Contains all 7 decks below in a single `.apkg` import (100% sentence word coverage) |
| **`TonePairs.apkg`** | Upgraded (in-place) | 80 notes / 160 cards | Human (Commons + Forvo) | **1 clip per word** (no double playback); original GUIDs preserved |
| **`ToneSyllables.apkg`** | Upgraded (in-place) | 100 notes / 100 cards | Human (Forvo) | **1 clip per syllable** (no double playback or back auto-replay); original GUIDs preserved |
| **`HSK1.apkg`** | Upgraded (in-place) | 426 notes / 579 cards | Human (Forvo words) + `edge-tts` | **1 clip per word & sentence**; strictly HSK 1 vocabulary; **Hanzi + Audio visible on front**; all 426 original GUIDs preserved |
| **`HSK2_Words.apkg`** | **New** | 150 notes / 300 cards | Free `edge-tts` (4 voices) | 150 official HSK 2 word flashcards (15 lessons) — **Read & Listen (Hanzi + Audio)** + **Speak (English → Mandarin)** |
| **`HSK3_Words.apkg`** | **New** | 300 notes / 600 cards | Free `edge-tts` (4 voices) | 300 core HSK 3 word flashcards (20 lessons) — **Read & Listen (Hanzi + Audio)** + **Speak (English → Mandarin)** |
| **`Bonus_Words.apkg`** | **New** | 45 notes / 90 cards | Free `edge-tts` (4 voices) | 45 extra words appearing across HSK 2/3/Spoken examples so **every** word in every sentence has its own card |
| **`Conversational_Words.apkg`** | **New** | 60 notes / 120 cards | Free `edge-tts` (4 voices) | 60 everyday spoken words & short phrases (4 groups) — **Read & Listen (Hanzi + Audio)** + **Speak** |

---

## How to Import Safely into Anki (One-Click Import, Preserving Review History)

1. Open Anki and **Sync** first (and create a backup via **File → Create Backup** or AnkiMobile/AnkiDroid Backups).
2. *(Only if you previously imported `v2.0.0`)*: Delete the old `Chinese::HSK 2 Spoken` and `Chinese::Conversational Bridge` subdecks so you don't have duplicate v2.0 sentence decks alongside the new word decks.
3. Import **`dist/Chinese_All.apkg`** with:
   - **Update existing notes:** `Always`
   - **Update note types:** **ON**
   - **Update deck configs:** **OFF**
4. Verify **606 notes updated** (`TonePairs` 80 + `ToneSyllables` 100 + `HSK1` 426, review history preserved) and **510 notes added** (`HSK 2` 150 + `HSK 3` 300 + `Spoken Words` 60).
5. **Sync** across devices.

---

## Rebuilding / Editing Decks

Uses `uv` + free `edge-tts` (zero paid APIs). Paid human Forvo/Commons audio files are permanently backed up in git under `media/`.

```bash
uv run scripts/gen_audio.py
uv run scripts/build_all.py
uv run scripts/verify_decks.py
```
