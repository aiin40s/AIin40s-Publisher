#!/usr/bin/env python3
"""Build a real sound-effects library from Openverse (CC0 only) for the real-sfx skill.

    python tools/openverse_sfx.py search "camera shutter" [--n 10]          # look before downloading
    python tools/openverse_sfx.py fetch "camera shutter" --type camera --n 4 # download into assets/sfx/camera/
    python tools/openverse_sfx.py preset                                    # the starter pack for our ads

Every file is CC0 (public domain): free for commercial use, no credit required. A credits list is still kept
in assets/sfx/CREDITS.csv, and assets/sfx/catalog.csv tells real-sfx what each sound is (whoosh, impact, riser ...).
Anonymous Openverse access is rate limited (about 100 requests a day); a preset run uses ~20.
"""
import argparse, csv, json, re, subprocess, sys, time, urllib.parse, urllib.request
from pathlib import Path

API = "https://api.openverse.org/v1/audio/"
ROOT = Path(__file__).resolve().parent.parent / "assets" / "sfx"
UA = {"User-Agent": "aiin40s-sfx-fetcher/1.0"}

# real-sfx pack types: whoosh impact riser pop chime click camera paper foley ambience glitch water ui
PRESET = [
    ("whoosh", "whoosh", 6, 3.0), ("whoosh", "swoosh", 4, 3.0), ("impact", "cinematic impact", 4, 4.0),
    ("impact", "hit punch", 3, 2.0), ("foley", "thud table", 4, 2.0), ("riser", "riser", 4, 6.0),
    ("pop", "pop", 4, 1.0), ("click", "pen click", 3, 1.0), ("click", "button click", 3, 1.0),
    ("chime", "chime", 4, 4.0), ("chime", "sparkle shimmer", 3, 4.0), ("camera", "camera shutter", 4, 2.0),
    ("paper", "paper", 3, 3.0), ("ambience", "wind", 3, 12.0), ("ambience", "room tone", 2, 15.0),
    ("glitch", "glitch", 3, 2.0),
]


def api(query, page_size=20, max_dur=None):
    q = {"q": query, "license": "cc0", "page_size": page_size, "mature": "false"}
    if max_dur:
        q["duration"] = "short" if max_dur <= 4 else "medium"   # Openverse buckets; exact check below
    url = API + "?" + urllib.parse.urlencode(q)
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                return json.load(r)["results"]
        except urllib.error.HTTPError as e:
            if e.code == 400 and "duration" in q:      # older API without duration filter
                q.pop("duration"); url = API + "?" + urllib.parse.urlencode(q); continue
            if e.code == 429:
                time.sleep(15 * (attempt + 1)); continue
            raise
    return []


def ok(item, max_dur):
    d = (item.get("duration") or 0) / 1000
    return item.get("license") == "cc0" and item.get("url") and (not max_dur or 0 < d <= max_dur)


def slug(s):
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")[:40] or "sound"


def fetch(query, ptype, n, max_dur):
    out = ROOT / ptype
    out.mkdir(parents=True, exist_ok=True)
    cat_f, cred_f = ROOT / "catalog.csv", ROOT / "CREDITS.csv"
    have = set()
    if cat_f.exists():
        have = {r["file"] for r in csv.DictReader(cat_f.open(encoding="utf-8"))}
    got = 0
    for it in api(query, max_dur=max_dur):
        if got >= n:
            break
        if not ok(it, max_dur):
            continue
        rel = f"{ptype}/{slug(it['title'])}_{it['id'][:8]}.wav"
        if rel in have:
            continue
        tmp = out / ("_dl_" + it["id"][:8])
        try:
            with urllib.request.urlopen(urllib.request.Request(it["url"], headers=UA), timeout=60) as r:
                tmp.write_bytes(r.read())
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-nostdin", "-i", str(tmp), "-ar", "44100", "-ac", "2",
                            "-af", "silenceremove=start_periods=1:start_threshold=-60dB", str(ROOT / rel)], check=True)
        except Exception as e:
            print(f"  skip {it['title']!r}: {e}", file=sys.stderr); continue
        finally:
            tmp.unlink(missing_ok=True)
        new_cat, new_cred = not cat_f.exists(), not cred_f.exists()
        with cat_f.open("a", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            if new_cat: w.writerow(["file", "type", "source", "hit", "hits_in_source"])
            w.writerow([rel, ptype, f"{it['title']} ({query})", 1, 1])
        with cred_f.open("a", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            if new_cred: w.writerow(["file", "title", "creator", "license", "source_url"])
            w.writerow([rel, it["title"], it.get("creator", ""), "CC0 1.0", it.get("foreign_landing_url", "")])
        have.add(rel); got += 1
        print(f"  + {rel}  ({(it.get('duration') or 0)/1000:.1f}s, {it.get('creator','')})")
    print(f"{query!r} -> {got} x {ptype}")
    return got


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search"); s.add_argument("query"); s.add_argument("--n", type=int, default=10)
    f = sub.add_parser("fetch"); f.add_argument("query"); f.add_argument("--type", required=True)
    f.add_argument("--n", type=int, default=4); f.add_argument("--max-dur", type=float, default=None)
    sub.add_parser("preset")
    a = ap.parse_args()
    if a.cmd == "search":
        for it in api(a.query)[: a.n]:
            print(f"{(it.get('duration') or 0)/1000:5.1f}s  {it['license']:5}  {it['title'][:50]:50}  {it.get('foreign_landing_url','')}")
    elif a.cmd == "fetch":
        fetch(a.query, a.type, a.n, a.max_dur)
    else:
        for ptype, q, n, md in PRESET:
            fetch(q, ptype, n, md); time.sleep(1)


if __name__ == "__main__":
    main()
