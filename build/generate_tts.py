#!/usr/bin/env python3
"""Generate TTS narration (Microsoft Edge neural voices) and a JS data file
with the audio embedded as base64 data URIs, plus durations in seconds."""
import asyncio
import base64
import json
import os
import re
import sys

import edge_tts

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIO_DIR = os.path.join(ROOT, "audio")
VOICE_ES = "es-ES-ElviraNeural"
VOICE_EN = "en-US-AriaNeural"
BITRATE_BPS = 48_000  # edge-tts default: audio-24khz-48kbitrate-mono-mp3


async def synth(text, voice, out_path):
    com = edge_tts.Communicate(text, voice, rate="-4%")
    await com.save(out_path)


async def main():
    os.makedirs(AUDIO_DIR, exist_ok=True)
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "narration.json"), encoding="utf-8") as f:
        spec = json.load(f)

    entries = []
    for i, sc in enumerate(spec["scenes"], 1):
        sid = sc["id"]
        text = sc.get("narration") or sc["narration_en"]
        voice = VOICE_ES if "narration" in sc else VOICE_EN
        fname = f"scene{i:02d}-{sid}.mp3"
        path = os.path.join(AUDIO_DIR, fname)
        await synth(text, voice, path)
        size = os.path.getsize(path)
        dur = size * 8 / BITRATE_BPS
        entries.append({"id": sid, "file": fname, "dur": round(dur, 2)})
        print(f"{fname:32s} {size:8d} B  {dur:6.1f} s")

    js = json.dumps(entries, ensure_ascii=False)
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "durations.json"), "w", encoding="utf-8") as f:
        json.dump(entries, f, ensure_ascii=False, indent=2)

    total = sum(e["dur"] for e in entries)
    print(f"TOTAL: {total/60:.1f} min")


if __name__ == "__main__":
    asyncio.run(main())
