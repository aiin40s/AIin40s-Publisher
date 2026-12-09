#!/usr/bin/env python3
"""Place real recorded sounds on exact times over a music bed.

    python tools/sfx_mix.py cues.json --music bed.wav --dur 15 --out mix.wav [--sfx-out sfx.wav]

cues.json: [{"t": 2.0, "file": "click/pen_click_3214bac4.wav", "db": -12, "align": "onset|peak", "max": 1.5}, ...]
  file  path inside assets/sfx (or absolute)
  align onset = the sound starts at t (clicks, hits, thuds, shutters);
        peak  = the loudest point lands on t (whooshes and risers: the "swish" meets the movement)
  db    level of the sound's own peak, in dBFS before the final limiter (-6 loud accent ... -20 soft texture)
  max   cut the sound after this many seconds (with a short fade)
"""
import argparse, json, subprocess, wave
from pathlib import Path
import numpy as np

SR = 44100
LIB = Path(__file__).resolve().parent.parent / "assets" / "sfx"


def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-i", str(path), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cues"); ap.add_argument("--music"); ap.add_argument("--music-db", type=float, default=-3)
    ap.add_argument("--dur", type=float, required=True); ap.add_argument("--out", required=True); ap.add_argument("--sfx-out")
    a = ap.parse_args()
    n = int(a.dur * SR)
    sfx = np.zeros((n, 2))
    for c in json.load(open(a.cues)):
        p = Path(c["file"]); p = p if p.is_absolute() else LIB / p
        x = load(p)
        if c.get("max"):
            m = int(c["max"] * SR); x = x[:m].copy()
            f = min(len(x), int(0.05 * SR)); x[-f:] *= np.linspace(1, 0, f)[:, None]
        x *= 10 ** (c.get("db", -12) / 20) / (np.abs(x).max() + 1e-9)
        env = np.convolve(np.abs(x).mean(1), np.ones(441) / 441, "same")
        start = c["t"] - (env.argmax() / SR if c.get("align") == "peak" else 0)
        i = int(round(start * SR)); s0 = max(0, -i); i = max(0, i)
        j = min(n, i + len(x) - s0)
        if j > i:
            sfx[i:j] += x[s0:s0 + j - i]
        print(f"{c['t']:6.2f}  {c.get('align','onset'):5}  start {start:6.2f}  {p.name}")
    out = sfx.copy()
    if a.music:
        mu = load(a.music)[:n]
        mu = mu / (np.abs(mu).max() + 1e-9) * 10 ** (a.music_db / 20)
        out[: len(mu)] += mu
    out = np.tanh(out * 1.2) / 1.2                     # gentle limiter
    out *= 0.97 / max(1e-9, np.abs(out).max())
    def write(path, y):
        w = wave.open(path, "w"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    write(a.out, out)
    if a.sfx_out:
        write(a.sfx_out, sfx / max(1e-9, np.abs(sfx).max()) * 0.9)
    rms = [20 * np.log10(np.sqrt(np.mean(out[k * SR:(k + 1) * SR] ** 2)) + 1e-9) for k in range(int(a.dur))]
    print("loudness per second (dB):", " ".join(f"{r:.0f}" for r in rms))


if __name__ == "__main__":
    main()
