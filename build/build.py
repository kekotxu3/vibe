#!/usr/bin/env python3
"""Build the self-contained index.html: inline TTS audio as base64 data URIs."""
import base64
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(BUILD, "durations.json"), encoding="utf-8") as f:
    durations = {e["file"]: e["dur"] for e in json.load(f)}

entries = []
for fname in sorted(os.listdir(os.path.join(ROOT, "audio"))):
    if not fname.endswith(".mp3"):
        continue
    with open(os.path.join(ROOT, "audio", fname), "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")
    entries.append({"id": fname, "dur": durations[fname], "src": f"data:audio/mpeg;base64,{b64}"})

with open(os.path.join(BUILD, "template.html"), encoding="utf-8") as f:
    html = f.read()

html = html.replace("__NARRATION_DATA__", json.dumps(entries))

with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
    f.write(html)

print(f"index.html written: {os.path.getsize(os.path.join(ROOT, 'index.html'))/1e6:.2f} MB, {len(entries)} audio tracks")
