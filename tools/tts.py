#!/usr/bin/env python3
"""Arabic (Egyptian) AI voice-over with Microsoft Edge neural voices, plus word timings.

    python tools/tts.py lines.json out_dir [--voice ar-EG-ShakirNeural] [--rate +0%] [--gap 0.3]

lines.json: ["sentence one", "sentence two", ...]  -> out_dir/vo.wav and out_dir/timing.json
timing.json: [{"text":..., "start":s, "end":s, "words":[{"w":..., "start":s, "end":s}, ...]}, ...]
Voices: ar-EG-ShakirNeural (male), ar-EG-SalmaNeural (female).
"""
import argparse, asyncio, json, os, ssl, subprocess, wave
from pathlib import Path
import aiohttp, edge_tts

def ctx():
    c = ssl.create_default_context()
    ca = "/root/.ccr/ca-bundle.crt"
    if os.path.exists(ca): c.load_verify_locations(ca)
    return c

async def one(text, voice, rate, mp3):
    com = edge_tts.Communicate(text, voice, rate=rate, boundary=os.environ.get("TTS_BOUNDARY","WordBoundary"),
                               connector=aiohttp.TCPConnector(ssl=ctx()),
                               proxy=os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy"))
    words = []
    with open(mp3, "wb") as f:
        async for ch in com.stream():
            if ch["type"] == "audio": f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                words.append({"w": ch["text"], "start": ch["offset"] / 1e7, "end": (ch["offset"] + ch["duration"]) / 1e7})
    return words

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("lines"); ap.add_argument("out")
    ap.add_argument("--voice", default="ar-EG-ShakirNeural"); ap.add_argument("--rate", default="+0%")
    ap.add_argument("--gap", type=float, default=0.3); a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    lines = json.load(open(a.lines, encoding="utf-8")); sr = 44100; parts = []; timing = []; t = 0.0
    for i, text in enumerate(lines):
        mp3 = out / f"l{i:02d}.mp3"
        cache = out / f"l{i:02d}.json"
        if cache.exists() and mp3.exists() and json.load(open(cache, encoding="utf-8")).get("text") == text:
            words = json.load(open(cache, encoding="utf-8"))["words"]
        else:
          for attempt in range(6):
            try:
                words = asyncio.run(one(text, a.voice, a.rate, mp3)); break
            except Exception as e:
                print(f"  retry {attempt+1}: {type(e).__name__}"); import time; time.sleep(2 + 2 * attempt)
          else:
            raise SystemExit(f"TTS failed for line {i}: {text}")
          json.dump({"text": text, "words": words}, open(cache, "w", encoding="utf-8"), ensure_ascii=False)
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp3), "-f", "s16le", "-ac", "1", "-ar", str(sr), "-"], capture_output=True, check=True).stdout
        dur = len(raw) / 2 / sr
        parts.append(raw); parts.append(b"\0\0" * int(a.gap * sr))
        timing.append({"text": text, "start": t, "end": t + dur, "words": [dict(w, start=w["start"] + t, end=w["end"] + t) for w in words]})
        t += dur + a.gap
    with wave.open(str(out / "vo.wav"), "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(b"".join(parts))
    json.dump(timing, open(out / "timing.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{len(lines)} lines, {t:.1f} s")

if __name__ == "__main__":
    main()
