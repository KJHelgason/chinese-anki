#!/usr/bin/env python3
"""Generate crisp single-clip Mandarin neural TTS audio via free edge-tts.

Generates (skips already-existing non-empty files unless --force):
  - HSK 1 sentences & dialogues -> media/hsk1/hsk1u_*.mp3 (words keep Forvo human audio)
  - HSK 2 words & sentences     -> media/hsk2/hsk2_*.mp3
  - HSK 3 words & sentences     -> media/hsk3/hsk3_*.mp3
  - Spoken words & sentences    -> media/conversational/conv_*.mp3
"""
import asyncio
import hashlib
import json
import re
import sys
from pathlib import Path
import edge_tts

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "data"))
from hsk1_data import LESSONS as HSK1_LESSONS  # noqa: E402
from hsk1_extra import SENTENCES as HSK1_EXTRA, DIALOGUES as HSK1_DIALOGUES  # noqa: E402
from hsk2_data import LESSONS as HSK2_LESSONS  # noqa: E402
from hsk3_data import LESSONS as HSK3_LESSONS  # noqa: E402
from bonus_words_data import GROUPS as BONUS_GROUPS  # noqa: E402
from topics_data import FRUITS_VEGGIES, COLORS, BEIJING_SLANG  # noqa: E402
from conversational_data import GROUPS as CONV_GROUPS  # noqa: E402

MANIFEST_DIR = ROOT / "data" / "manifests"
MANIFEST_DIR.mkdir(parents=True, exist_ok=True)

VOICES_ALL = [
    "zh-CN-XiaoxiaoNeural",
    "zh-CN-YunxiNeural",
    "zh-CN-XiaoyiNeural",
    "zh-CN-YunyangNeural",
]
FEMALE = ["zh-CN-XiaoxiaoNeural", "zh-CN-XiaoyiNeural"]
MALE = ["zh-CN-YunxiNeural", "zh-CN-YunyangNeural"]


def clean_tts(text: str) -> str:
    t = text.replace("……", "，").replace("...", "，").replace("——", "，")
    t = t.replace("666", "六六六")
    t = t.replace(" / ", "，").replace("/", "，")
    t = re.sub(r"[“”\"']", "", t)
    return t.strip(" ，")


def short_hash(text: str) -> str:
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:8]


def collect_jobs():
    jobs = []

    # 1. HSK 1 sentences & dialogues (words keep Forvo human recordings!)
    hsk1_dir = ROOT / "media" / "hsk1"
    hsk1_dir.mkdir(parents=True, exist_ok=True)
    hsk1_m = {}
    k = 0
    for num, _, ws in HSK1_LESSONS:
        for i, (_hz, _py, _m, sent, _spy, _sen) in enumerate(ws, 1):
            fn = f"hsk1u_w_{num:02}_{i:02}_{short_hash(sent)}.mp3"
            hsk1_m[f"word:{num}:{i}"] = fn
            jobs.append((hsk1_dir, fn, clean_tts(sent), VOICES_ALL[k % len(VOICES_ALL)]))
            k += 1
        for i, (sent, _py, _en) in enumerate(HSK1_EXTRA[num], 1):
            fn = f"hsk1u_x_{num:02}_{i:02}_{short_hash(sent)}.mp3"
            hsk1_m[f"extra:{num}:{i}"] = fn
            jobs.append((hsk1_dir, fn, clean_tts(sent), VOICES_ALL[k % len(VOICES_ALL)]))
            k += 1
        for i, (q, _qp, _qe, a, _ap, _ae) in enumerate(HSK1_DIALOGUES[num], 1):
            fq = f"hsk1u_d_{num:02}_{i:02}_q_{short_hash(q)}.mp3"
            fa = f"hsk1u_d_{num:02}_{i:02}_a_{short_hash(a)}.mp3"
            hsk1_m[f"dlg:{num}:{i}:q"] = fq
            hsk1_m[f"dlg:{num}:{i}:a"] = fa
            v1 = FEMALE[i % len(FEMALE)] if num % 2 else MALE[i % len(MALE)]
            v2 = MALE[i % len(MALE)] if num % 2 else FEMALE[i % len(FEMALE)]
            jobs.append((hsk1_dir, fq, clean_tts(q), v1))
            jobs.append((hsk1_dir, fa, clean_tts(a), v2))

    # 2. HSK 2 words & sentences
    hsk2_dir = ROOT / "media" / "hsk2"
    hsk2_dir.mkdir(parents=True, exist_ok=True)
    hsk2_m = {}
    k = 0
    for num, _, _, ws in HSK2_LESSONS:
        for i, (hz, _py, _m, sent, _spy, _sen) in enumerate(ws, 1):
            fw = f"hsk2_w_{num:02}_{i:02}_{short_hash(hz)}.mp3"
            fs = f"hsk2_s_{num:02}_{i:02}_{short_hash(sent)}.mp3"
            hsk2_m[f"word:{num}:{i}"] = fw
            hsk2_m[f"sent:{num}:{i}"] = fs
            jobs.append((hsk2_dir, fw, clean_tts(hz), VOICES_ALL[k % len(VOICES_ALL)]))
            jobs.append((hsk2_dir, fs, clean_tts(sent), VOICES_ALL[(k + 1) % len(VOICES_ALL)]))
            k += 1

    # 3. HSK 3 words & sentences
    hsk3_dir = ROOT / "media" / "hsk3"
    hsk3_dir.mkdir(parents=True, exist_ok=True)
    hsk3_m = {}
    k = 0
    for num, _, _, ws in HSK3_LESSONS:
        for i, (hz, _py, _m, sent, _spy, _sen) in enumerate(ws, 1):
            fw = f"hsk3_w_{num:02}_{i:02}_{short_hash(hz)}.mp3"
            fs = f"hsk3_s_{num:02}_{i:02}_{short_hash(sent)}.mp3"
            hsk3_m[f"word:{num}:{i}"] = fw
            hsk3_m[f"sent:{num}:{i}"] = fs
            jobs.append((hsk3_dir, fw, clean_tts(hz), VOICES_ALL[k % len(VOICES_ALL)]))
            jobs.append((hsk3_dir, fs, clean_tts(sent), VOICES_ALL[(k + 1) % len(VOICES_ALL)]))
            k += 1

    # 4. Bonus / Extra words
    bonus_dir = ROOT / "media" / "bonus"
    bonus_dir.mkdir(parents=True, exist_ok=True)
    bonus_m = {}
    k = 0
    for num, _, _, ws in BONUS_GROUPS:
        for i, (hz, _py, _m, sent, _spy, _sen) in enumerate(ws, 1):
            fw = f"bonus_w_{num:02}_{i:02}_{short_hash(hz)}.mp3"
            fs = f"bonus_s_{num:02}_{i:02}_{short_hash(sent)}.mp3"
            bonus_m[f"word:{num}:{i}"] = fw
            bonus_m[f"sent:{num}:{i}"] = fs
            jobs.append((bonus_dir, fw, clean_tts(hz), VOICES_ALL[k % len(VOICES_ALL)]))
            jobs.append((bonus_dir, fs, clean_tts(sent), VOICES_ALL[(k + 1) % len(VOICES_ALL)]))
            k += 1

    # 5. Spoken everyday words & phrases
    conv_dir = ROOT / "media" / "conversational"
    conv_dir.mkdir(parents=True, exist_ok=True)
    conv_m = {}
    k = 0
    for num, _, _, items in CONV_GROUPS:
        for i, (hz, _py, _m, _u, sent, _spy, _sen) in enumerate(items, 1):
            fp = f"conv_p_{num:02}_{i:02}_{short_hash(hz)}.mp3"
            fs = f"conv_s_{num:02}_{i:02}_{short_hash(sent)}.mp3"
            conv_m[f"phrase:{num}:{i}"] = fp
            conv_m[f"sent:{num}:{i}"] = fs
            jobs.append((conv_dir, fp, clean_tts(hz), VOICES_ALL[k % len(VOICES_ALL)]))
            jobs.append((conv_dir, fs, clean_tts(sent), VOICES_ALL[(k + 1) % len(VOICES_ALL)]))
            k += 1

    # 6. Topic decks (Fruits & Veggies, Colors, Beijing Slang)
    topics_dir = ROOT / "media" / "topics"
    topics_dir.mkdir(parents=True, exist_ok=True)
    topics_m = {}
    k = 0
    for key, items in (("fv", FRUITS_VEGGIES), ("col", COLORS), ("bj", BEIJING_SLANG)):
        for i, (hz, _py, _m, _n, sent, _spy, _sen, tts_override) in enumerate(items, 1):
            spoken_word = tts_override or hz
            fw = f"topic_{key}_{i:02}_w_{short_hash(spoken_word)}.mp3"
            fs = f"topic_{key}_{i:02}_s_{short_hash(sent)}.mp3"
            topics_m[f"{key}:{i}:word"] = fw
            topics_m[f"{key}:{i}:sent"] = fs
            jobs.append((topics_dir, fw, clean_tts(spoken_word), VOICES_ALL[k % len(VOICES_ALL)]))
            jobs.append((topics_dir, fs, clean_tts(sent), VOICES_ALL[(k + 1) % len(VOICES_ALL)]))
            k += 1

    return jobs, hsk1_m, hsk2_m, hsk3_m, bonus_m, conv_m, topics_m


async def run(force: bool = False) -> None:
    jobs, hsk1_m, hsk2_m, hsk3_m, bonus_m, conv_m, topics_m = collect_jobs()
    todo = [j for j in jobs if force or not ((j[0] / j[1]).exists() and (j[0] / j[1]).stat().st_size > 100)]
    print(f"Total clips: {len(jobs)} | Generating: {len(todo)} | Cached: {len(jobs) - len(todo)}")

    sem = asyncio.Semaphore(10)
    failed = []
    done = 0

    async def synth(d: Path, fn: str, text: str, voice: str) -> None:
        nonlocal done
        path = d / fn
        async with sem:
            for attempt in range(4):
                try:
                    await edge_tts.Communicate(text, voice).save(str(path))
                    if path.exists() and path.stat().st_size > 100:
                        done += 1
                        if done % 100 == 0 or done == len(todo):
                            print(f"  progress: {done}/{len(todo)}", flush=True)
                        return
                except Exception as e:
                    if attempt == 3:
                        failed.append((fn, text, str(e)))
                        print(f"  FAILED {fn}: {e}", file=sys.stderr)
                    await asyncio.sleep(1.5 * (attempt + 1))

    if todo:
        await asyncio.gather(*(synth(*j) for j in todo))

    (MANIFEST_DIR / "hsk1-upgraded-audio-manifest.json").write_text(
        json.dumps(hsk1_m, ensure_ascii=False, indent=1), encoding="utf-8"
    )
    (MANIFEST_DIR / "hsk2-audio-manifest.json").write_text(
        json.dumps(hsk2_m, ensure_ascii=False, indent=1), encoding="utf-8"
    )
    (MANIFEST_DIR / "hsk3-audio-manifest.json").write_text(
        json.dumps(hsk3_m, ensure_ascii=False, indent=1), encoding="utf-8"
    )
    (MANIFEST_DIR / "bonus-audio-manifest.json").write_text(
        json.dumps(bonus_m, ensure_ascii=False, indent=1), encoding="utf-8"
    )
    (MANIFEST_DIR / "conversational-audio-manifest.json").write_text(
        json.dumps(conv_m, ensure_ascii=False, indent=1), encoding="utf-8"
    )
    (MANIFEST_DIR / "topics-audio-manifest.json").write_text(
        json.dumps(topics_m, ensure_ascii=False, indent=1), encoding="utf-8"
    )

    if failed:
        raise SystemExit(f"{len(failed)} audio clips failed to generate")
    print("All audio clips generated and manifests updated.")


if __name__ == "__main__":
    asyncio.run(run(force="--force" in sys.argv))
