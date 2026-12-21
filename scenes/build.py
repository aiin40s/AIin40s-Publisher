"""Assemble the 'معركة آخر رغيف' motion-comic short from scene images + Korean voice lines.

Usage: python3 build.py [out.mp4]
Scenes whose image file is missing are skipped (useful for previews).
"""
import os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = "/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf"
W, H, FPS = 720, 1280, 25
VOICE = os.environ.get("VOICE", "ja")

# image, seconds, motion, [(audio, start_sec)], subtitle, sfx
SCENES = [
    ("s01.png", 7.5, "pan_up",   [("a01_narr.mp3", 0.8)], "القاهرة. الساعة خمسة الفجر.\nقدام الفرن الأسطوري.", "rumble"),
    ("s02.png", 6.5, "zoom_in",  [("a02_baker.mp3", 1.0)], "فاضل آخر رغيف!", "boom"),
    ("s03.jpg", 6.5, "shake",    [("a03_narr.mp3", 1.0)], "في اللحظة دي…\nعيون المحاربين اتقابلت.", "whoosh"),
    ("bread-battle.png", 9.0, "left_right", [("v1.mp3", 0.6), ("v2.mp3", 4.4)], ["الرغيف ده… بتاعي!", "مستحيل! آخر رغيف ده قدري!"], "boom"),
    ("s05.jpg", 7.0, "zoom_in_shake", [("a05_galabeya.mp3", 1.2)], "فن الجلابية الصاعق!", "boom"),
    ("s06.jpg", 7.0, "zoom_in_shake", [("a06_bag.mp3", 1.2)], "درع الكيس البلاستيك!", "boom"),
    ("s07.jpg", 7.5, "zoom_out_shake", [("a07_narr.mp3", 2.0)], "القاهرة كلها اتهزت!", "explosion"),
    ("s08.png", 7.5, "zoom_in_slow", [("a08_narr.mp3", 1.5)], "بس… ساعتها…", "silence"),
    ("s09.png", 7.0, "zoom_in",  [("a09_hajja.mp3", 1.5)], "يا ولاد.\nاقفوا في الطابور.", "silence"),
    ("s10.png", 6.5, "shake",    [("a10_terror.mp3", 1.0)], "الـ… الحاجة…!", "whoosh"),
    ("s11.png", 7.0, "pan_up",   [("a11_baker.mp3", 1.5)], "حاضر يا أمي.", "none"),
    ("s12.png", 10.5, "zoom_out", [("a12_baker.mp3", 1.0)], "بكرة الساعة خمسة الفجر!", "boom_late"),
]


def run(cmd):
    subprocess.run(cmd, check=True)


def subtitle_png(text, path):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    font = ImageFont.truetype(FONT, 40)
    lines = text.replace("…", "...").split("\n")
    y = H - 170 - (len(lines) - 1) * 62
    for line in lines:
        bbox = d.textbbox((0, 0), line, font=font, direction="rtl", language="ar")
        tw = bbox[2] - bbox[0]
        x = (W - tw) // 2 - bbox[0]
        d.text((x, y), line, font=font, fill=(255, 230, 90, 255), direction="rtl", language="ar",
               stroke_width=4, stroke_fill=(0, 0, 0, 255))
        y += 62
    img.save(path)


def motion(kind, n):
    t = f"(on/{n})"  # 0..1 over the scene
    sh = "0"
    if "shake" in kind:
        sh = "9*sin(on*2.7)"
    if kind.startswith("zoom_in"):
        z = f"1+0.30*{t}" if kind != "zoom_in_slow" else f"1+0.15*{t}"
        cx, cy = "0.5", "0.5"
    elif kind.startswith("zoom_out"):
        z = f"1.35-0.30*{t}"
        cx, cy = "0.5", "0.5"
    elif kind == "pan_up":
        z = "1.25"
        cx, cy = "0.5", f"0.62-0.24*{t}"
    elif kind == "left_right":
        z = "1.55"
        cx, cy = f"if(lt({t},0.47),0.30,0.72)", "0.45"
        sh = "8*sin(on*2.3)"
    else:  # shake
        z = "1.12"
        cx, cy = "0.5", "0.5"
        sh = "12*sin(on*2.9)"
    x = f"max(0,min(iw-iw/zoom,{cx}*iw-iw/zoom/2+{sh}))"
    y = f"max(0,min(ih-ih/zoom,{cy}*ih-ih/zoom/2+({sh})*0.7))"
    return z, x, y


def sfx_expr(kind, dur):
    if kind == "boom":
        return "0.9*sin(2*PI*48*t)*exp(-2.6*t)"
    if kind == "boom_late":
        return f"0.9*sin(2*PI*48*(t-{dur-3:.2f}))*exp(-2.2*(t-{dur-3:.2f}))*gte(t,{dur-3:.2f})"
    if kind == "explosion":
        return "1.0*sin(2*PI*38*t)*exp(-1.5*t)+0.4*sin(2*PI*61*t)*exp(-3*t)"
    if kind == "rumble":
        return "0.35*sin(2*PI*40*t)*(0.5+0.5*sin(2*PI*0.4*t))"
    if kind == "whoosh":
        return "0"
    return "0"


def render_scene(i, sc, tmp):
    img, dur, kind, audios, sub, sfx = sc
    n = int(dur * FPS)
    z, x, y = motion(kind, n)
    subs = sub if isinstance(sub, list) else [sub]
    sub_pngs = []
    for k, s in enumerate(subs):
        p = os.path.join(tmp, f"sub{i}_{k}.png")
        subtitle_png(s, p)
        sub_pngs.append(p)
    out = os.path.join(tmp, f"scene{i:02d}.mp4")
    cmd = ["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-i", os.path.join(HERE, img)]
    for p in sub_pngs:
        cmd += ["-loop", "1", "-i", p]
    for a, _ in audios:
        cmd += ["-i", os.path.join(HERE, VOICE, a)]
    cmd += ["-f", "lavfi", "-t", str(dur), "-i", f"aevalsrc='{sfx_expr(sfx, dur)}':s=44100:c=mono"]
    cmd += ["-f", "lavfi", "-t", str(dur), "-i", "anoisesrc=c=pink:a=0.22:r=44100"]
    ns, na = len(sub_pngs), len(audios)
    sfx_idx, noise_idx = 1 + ns + na, 2 + ns + na
    fc = [f"[0:v]scale=1440:2560:force_original_aspect_ratio=increase,crop=1440:2560,"
          f"zoompan=z='{z}':x='{x}':y='{y}':d={n}:s={W}x{H}:fps={FPS},eq=saturation=1.12[bg]"]
    last = "bg"
    for k in range(ns):
        if ns == 1:
            en = f"gte(t,{audios[0][1]:.2f})"
        else:
            st = audios[k][1]
            nx = audios[k + 1][1] if k + 1 < na else dur
            en = f"between(t,{st:.2f},{nx - 0.1:.2f})"
        fc.append(f"[{last}][{1 + k}:v]overlay=0:0:enable='{en}'[v{k}]")
        last = f"v{k}"
    fc.append(f"[{last}]fade=t=in:st=0:d=0.25,fade=t=out:st={dur - 0.25:.2f}:d=0.25,format=yuv420p[v]")
    mix = []
    for k, (_, st) in enumerate(audios):
        ms = int(st * 1000)
        fc.append(f"[{1 + ns + k}:a]aformat=channel_layouts=mono,adelay={ms},volume=1.7[a{k}]")
        mix.append(f"[a{k}]")
    whoosh = "0.7*exp(-8*t)" if sfx in ("whoosh", "boom", "explosion") else "0"
    fc.append(f"[{noise_idx}:a]volume='{whoosh}':eval=frame,highpass=f=400[wh]")
    fc.append(f"[{sfx_idx}:a][wh]{''.join(mix)}amix=inputs={2 + na}:normalize=0,"
              f"apad,atrim=0:{dur},alimiter=limit=0.95[a]")
    cmd += ["-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]", "-t", str(dur),
            "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-r", str(FPS),
            "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-ac", "2", out]
    run(cmd)
    return out


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "bread-battle-full.mp4")
    tmp = tempfile.mkdtemp(prefix="bb_")
    clips = []
    for i, sc in enumerate(SCENES, 1):
        if not os.path.exists(os.path.join(HERE, sc[0])):
            print(f"skip scene {i}: {sc[0]} missing")
            continue
        clips.append(render_scene(i, sc, tmp))
        print(f"scene {i} ok")
    lst = os.path.join(tmp, "list.txt")
    with open(lst, "w") as f:
        f.writelines(f"file '{c}'\n" for c in clips)
    run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst,
         "-c", "copy", "-movflags", "+faststart", out])
    print("wrote", out)


if __name__ == "__main__":
    main()
