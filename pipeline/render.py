"""Packet Secrets Short renderer.

Usage:  python3 pipeline/render.py episodes/<id>/spec.json
Output: episodes/<id>/video.mp4  (1080x1920, 30 fps, H.264 + AAC)

A spec is a JSON file: see pipeline/SPEC.md for the format.
"""
import json, math, os, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
MODELS = Path(os.environ.get("PS_MODELS", str(Path.home() / "ps-models")))
W, H, FPS = 1080, 1920, 30
FONT_DIR = "/usr/share/fonts/opentype/inter/"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
_fc = {}
def font(name, size):
    k = (name, int(size))
    if k not in _fc:
        path = MONO if name == "mono" else FONT_DIR + name
        _fc[k] = ImageFont.truetype(path, int(size))
    return _fc[k]

BG = (9, 13, 28); GRID = (20, 28, 52); WHITE = (240, 244, 255); DIM = (120, 134, 170)
COLORS = {"cyan": (56, 220, 255), "orange": (255, 158, 61), "green": (64, 230, 140),
          "pink": (255, 92, 150), "white": WHITE, "dim": DIM, "yellow": (255, 214, 64)}
def col(c, default="cyan"): return COLORS.get(c or default, COLORS[default])

def ease(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, t): return a + (b - a) * t

# ---------------------------------------------------------------- primitives
def rr(d, box, r, fill=None, outline=None, width=4):
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)

def ctext(d, xy, text, f, fill, stroke=0):
    d.text(xy, text, font=f, fill=fill, anchor="mm", stroke_width=stroke, stroke_fill=BG)

def fit_font(d, text, name, size, maxw):
    while size > 20 and d.textlength(text, font=font(name, size)) > maxw:
        size -= 4
    return font(name, size)

def background(d, t):
    off = int(t * 20) % 90
    for x in range(-90, W + 90, 90):
        d.line([(x + off, 0), (x + off, H)], fill=GRID, width=2)
    for y in range(-90, H + 90, 90):
        d.line([(0, y + off), (W, y + off)], fill=GRID, width=2)

# ---------------------------------------------------------------- icons (all drawn ~ 240x200, centred)
def icon(d, kind, cx, cy, c, s=1.0):
    k = kind or "server"
    if k == "laptop":
        rr(d, (cx - 120*s, cy - 110*s, cx + 120*s, cy + 40*s), int(16*s), fill=(16, 26, 52), outline=c, width=6)
        rr(d, (cx - 100*s, cy - 92*s, cx + 100*s, cy + 22*s), int(8*s), fill=(22, 40, 78))
        d.polygon([(cx - 160*s, cy + 50*s), (cx + 160*s, cy + 50*s), (cx + 135*s, cy + 80*s), (cx - 135*s, cy + 80*s)], fill=c)
    elif k == "phone":
        rr(d, (cx - 60*s, cy - 120*s, cx + 60*s, cy + 80*s), int(22*s), fill=(16, 26, 52), outline=c, width=6)
        rr(d, (cx - 20*s, cy - 106*s, cx + 20*s, cy - 98*s), 4, fill=c)
    elif k == "server":
        for i in range(3):
            y = cy - 110*s + i * 70*s
            rr(d, (cx - 110*s, y, cx + 110*s, y + 58*s), int(12*s), fill=(16, 26, 52), outline=c, width=6)
            d.ellipse((cx + 60*s, y + 21*s, cx + 76*s, y + 37*s), fill=c)
            d.line([(cx - 80*s, y + 29*s), (cx + 20*s, y + 29*s)], fill=DIM, width=6)
    elif k == "router":
        rr(d, (cx - 130*s, cy - 20*s, cx + 130*s, cy + 60*s), int(18*s), fill=(16, 26, 52), outline=c, width=6)
        for i in range(4):
            d.ellipse((cx - 90*s + i*40*s, cy + 12*s, cx - 74*s + i*40*s, cy + 28*s), fill=c)
        for x in (-80, 80):
            d.line([(cx + x*s, cy - 20*s), (cx + x*s*1.2, cy - 110*s)], fill=c, width=8)
    elif k == "ap":  # wifi access point
        for i, r in enumerate((40, 80, 120)):
            d.arc((cx - r*s, cy - r*s - 20*s, cx + r*s, cy + r*s - 20*s), 220, 320, fill=c, width=10)
        d.ellipse((cx - 14*s, cy - 34*s, cx + 14*s, cy - 6*s), fill=c)
        rr(d, (cx - 90*s, cy + 20*s, cx + 90*s, cy + 70*s), int(16*s), fill=(16, 26, 52), outline=c, width=6)
    elif k == "cloud":
        for (dx, dy, r) in ((-70, 10, 60), (0, -30, 80), (75, 5, 65)):
            d.ellipse((cx + (dx - r)*s, cy + (dy - r)*s, cx + (dx + r)*s, cy + (dy + r)*s), fill=(16, 26, 52), outline=c, width=6)
        rr(d, (cx - 130*s, cy + 10*s, cx + 140*s, cy + 70*s), int(30*s), fill=(16, 26, 52))
        d.line([(cx - 120*s, cy + 70*s), (cx + 130*s, cy + 70*s)], fill=c, width=6)
    elif k == "hacker":
        d.pieslice((cx - 110*s, cy - 120*s, cx + 110*s, cy + 100*s), 180, 360, fill=(16, 26, 52), outline=c, width=6)
        rr(d, (cx - 110*s, cy - 10*s, cx + 110*s, cy + 80*s), int(14*s), fill=(16, 26, 52), outline=c, width=6)
        d.ellipse((cx - 60*s, cy - 80*s, cx + 60*s, cy + 20*s), fill=(4, 6, 14))
        d.line([(cx - 30*s, cy - 30*s), (cx - 10*s, cy - 30*s)], fill=c, width=6)
        d.line([(cx + 10*s, cy - 30*s), (cx + 30*s, cy - 30*s)], fill=c, width=6)
    elif k == "lock":
        lock(d, cx, cy - 20*s, True, c, s)
    elif k == "switch":
        rr(d, (cx - 150*s, cy - 40*s, cx + 150*s, cy + 40*s), int(14*s), fill=(16, 26, 52), outline=c, width=6)
        for i in range(8):
            rr(d, (cx - 128*s + i*33*s, cy - 14*s, cx - 108*s + i*33*s, cy + 14*s), 3, fill=c)
    elif k == "cable":  # undersea cable cross-section
        for r, cc in ((110, c), (80, DIM), (50, COLORS["orange"]), (20, WHITE)):
            d.ellipse((cx - r*s, cy - r*s, cx + r*s, cy + r*s), outline=cc, width=10)
    else:
        rr(d, (cx - 100*s, cy - 80*s, cx + 100*s, cy + 80*s), int(20*s), fill=(16, 26, 52), outline=c, width=6)

def lock(d, cx, cy, closed, c, s=1.0):
    rr(d, (cx - 70*s, cy - 10*s, cx + 70*s, cy + 100*s), int(18*s), fill=c)
    sy = cy - 10*s if closed else cy - 40*s
    d.arc((cx - 48*s, sy - 90*s, cx + 48*s, sy + 6*s), 180, 360, fill=c, width=int(18*s))
    d.line([(cx - 48*s, sy - 42*s), (cx - 48*s, cy if closed else sy)], fill=c, width=int(18*s))
    d.line([(cx + 48*s, sy - 42*s), (cx + 48*s, cy)], fill=c, width=int(18*s))
    d.ellipse((cx - 14*s, cy + 30*s, cx + 14*s, cy + 58*s), fill=BG)

def node(d, n, cx, cy, s=1.0):
    c = col(n.get("color"), "cyan")
    icon(d, n.get("icon"), cx, cy, c, s)
    if n.get("label"):
        ctext(d, (cx, cy + 140*s), n["label"].upper(), fit_font(d, n["label"].upper(), "Inter-Bold.otf", 40*s, 300), WHITE)

def packet(d, x, y, text, c):
    f = font("mono", 40)
    tw = d.textlength(text, font=f)
    rr(d, (x - tw/2 - 26, y - 40, x + tw/2 + 26, y + 40), 20, fill=c)
    ctext(d, (x, y), text, f, BG)

def wire(d, x1, x2, y, style):
    if style == "none": return
    if style in ("solid", "green"):
        d.line([(x1, y), (x2, y)], fill=COLORS["green"] if style == "green" else DIM, width=8); return
    if style == "red":
        c = COLORS["pink"]
    else:
        c = DIM
    for x in range(int(x1), int(x2), 40):
        d.line([(x, y), (min(x + 22, x2), y)], fill=c, width=6)

def badge(d, t, dur, spec, y):
    if not spec: return
    at = spec.get("at", 0.75) * dur
    if t < at: return
    a = ease((t - at) / 0.35)
    f = fit_font(d, spec["text"].upper(), "Inter-ExtraBold.otf", 64 * (0.8 + 0.2 * a), 980)
    ctext(d, (W/2, y), spec["text"].upper(), f, col(spec.get("color"), "green"))

# ---------------------------------------------------------------- scene types
LX, RX, NY = 250, 830, 860
def scene_title(d, sc, t, dur):
    big = sc.get("big", "")
    s = 1.0 - 0.10 * max(0, 1 - abs(t - 0.45) / 0.25)
    c = col(sc.get("color"), "cyan")
    if sc.get("icon"):
        icon(d, sc["icon"], W/2, 640, c, 1.2)
        by = 900
    else:
        by = 800
    if big:
        f = fit_font(d, big, "Inter-Black.otf", 190 * s, 960)
        ctext(d, (W/2, by), big, f, WHITE)
    if sc.get("sub") and t > 0.9:
        a = ease((t - 0.9) / 0.45)
        f = fit_font(d, sc["sub"], "Inter-Black.otf", lerp(50, 104, a), 960)
        ctext(d, (W/2, by + 190), sc["sub"], f, col(sc.get("subColor"), "orange"))

def scene_flow(d, sc, t, dur):
    L = sc.get("left", {"icon": "laptop", "label": "YOU"}); R = sc.get("right", {"icon": "server", "label": "SERVER"})
    node(d, L, LX, NY); node(d, R, RX, NY)
    wy = NY - 30
    wire(d, LX + 170, RX - 140, wy, sc.get("wire", "dashed"))
    for p in sc.get("packets", []):
        t0 = p.get("at", 0.3) * dur; t1 = t0 + p.get("travel", 0.9)
        if t0 <= t <= t1 + 0.15:
            k = ease((t - t0) / (t1 - t0))
            xa, xb = (LX, RX) if p.get("dir", "right") == "right" else (RX, LX)
            packet(d, lerp(xa, xb, k), wy - 150, p["label"], col(p.get("color"), "cyan"))
    if "lockAt" in sc:
        closed = t > sc["lockAt"] * dur
        lock(d, W/2, wy + 150, closed, COLORS["green"] if closed else DIM)
    badge(d, t, dur, sc.get("result"), NY + 300 if "lockAt" in sc else NY + 260)

def scene_chain(d, sc, t, dur):
    nodes = sc["nodes"]; n = len(nodes)
    ys = [560 + i * (760 / max(1, n - 1)) for i in range(n)] if n > 1 else [900]
    x = W / 2 - 150
    for i in range(n - 1):
        d.line([(x, ys[i] + 90), (x, ys[i + 1] - 90)], fill=DIM, width=6)
    for i, nd in enumerate(nodes):
        icon(d, nd.get("icon"), x, ys[i], col(nd.get("color"), "cyan"), 0.7)
        if nd.get("label"):
            d.text((x + 130, ys[i] - 10), nd["label"].upper(), font=fit_font(d, nd["label"].upper(), "Inter-Bold.otf", 46, 520), fill=WHITE, anchor="lm")
        if nd.get("note"):
            d.text((x + 130, ys[i] + 40), nd["note"], font=font("mono", 36), fill=DIM, anchor="lm")
    p = sc.get("packet")
    if p:
        t0, t1 = p.get("from", 0.15) * dur, p.get("to", 0.85) * dur
        if t0 <= t <= t1 + 0.3:
            k = ease((t - t0) / (t1 - t0)) * (n - 1)
            i = min(int(k), n - 2); f = k - i
            y = lerp(ys[i], ys[i + 1], f)
            r = 26
            d.ellipse((x - r, y - r, x + r, y + r), fill=col(p.get("color"), "orange"))
            if p.get("label"):
                d.text((x - 50, y), p["label"], font=font("mono", 34), fill=col(p.get("color"), "orange"), anchor="rm")

def scene_compare(d, sc, t, dur):
    for side, cx, delay in (("left", 290, 0.15), ("right", 790, 0.45)):
        b = sc.get(side)
        if not b: continue
        a = ease((t - delay * dur) / 0.4)
        if a <= 0: continue
        c = col(b.get("color"), "pink" if side == "left" else "green")
        top = 560 + (1 - a) * 60
        rr(d, (cx - 220, top, cx + 220, top + 700), 36, fill=(16, 26, 52), outline=c, width=6)
        ctext(d, (cx, top + 90), b["head"].upper(), fit_font(d, b["head"].upper(), "Inter-Black.otf", 72, 400), c)
        if b.get("icon"):
            icon(d, b["icon"], cx, top + 300, c, 0.6)
        for i, line in enumerate(b.get("lines", [])[:4]):
            ctext(d, (cx, top + 470 + i * 62), line, fit_font(d, line, "Inter-SemiBold.otf", 44, 400), WHITE)
    if sc.get("vs", True):
        ctext(d, (W/2, 910), "VS", font("Inter-Black.otf", 44), DIM)

def scene_list(d, sc, t, dur):
    items = sc["items"][:5]
    for i, it in enumerate(items):
        at = (0.1 + i * (0.75 / max(1, len(items)))) * dur
        if t < at: continue
        a = ease((t - at) / 0.3)
        y = 560 + i * 170
        x0 = 90 + (1 - a) * 80
        c = col(it.get("color") if isinstance(it, dict) else None, "cyan")
        label = it["text"] if isinstance(it, dict) else it
        rr(d, (x0, y, x0 + 110, y + 110), 28, fill=c)
        ctext(d, (x0 + 55, y + 55), str(i + 1), font("Inter-Black.otf", 64), BG)
        d.text((x0 + 150, y + 55), label, font=fit_font(d, label, "Inter-ExtraBold.otf", 60, 760), fill=WHITE, anchor="lm")

def scene_cta(d, sc, t, dur):
    pulse = 1 + 0.06 * math.sin(t * 7)
    bw, bh = 560 * pulse, 170 * pulse
    rr(d, (W/2 - bw/2, 860 - bh/2, W/2 + bw/2, 860 + bh/2), 85, fill=COLORS["pink"])
    ctext(d, (W/2, 860), "FOLLOW", font("Inter-Black.otf", int(84 * pulse)), WHITE)
    ctext(d, (W/2, 1040), "@packetsecrets", font("mono", 46), COLORS["cyan"])

SCENES = {"title": scene_title, "big": scene_title, "flow": scene_flow, "chain": scene_chain,
          "compare": scene_compare, "list": scene_list, "cta": scene_cta}

# ---------------------------------------------------------------- captions
def caption_chunks(text, dur):
    words = text.split(); chunks, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= 3 or w.endswith((".", ",", "?", ":", "!")):
            chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    speak = dur - 0.3
    weights = [len(" ".join(c)) + 4 for c in chunks]; tot = sum(weights)
    out, t0 = [], 0.0
    for c, wgt in zip(chunks, weights):
        l = wgt / tot * speak; out.append((t0, t0 + l, c)); t0 += l
    return out

def draw_caption(d, chunks, t, hl):
    for i, (a, b, words) in enumerate(chunks):
        if a <= t < b or (i == len(chunks) - 1 and t >= a):
            pop = ease((t - a) / 0.12)
            line = " ".join(w.upper() for w in words)
            size = 84
            while d.textlength(line, font=font("Inter-Black.otf", size)) > 960: size -= 4
            f = font("Inter-Black.otf", size * (0.85 + 0.15 * pop))
            x = W / 2 - d.textlength(line, font=f) / 2
            for w in words:
                key = w.lower().strip(",.?:!\"'")
                c = COLORS["cyan"] if key in hl else WHITE
                d.text((x, 1480), w.upper(), font=f, fill=c, anchor="lm", stroke_width=10, stroke_fill=BG)
                x += d.textlength(w.upper() + " ", font=f)
            return

# ---------------------------------------------------------------- frame + render
def frame(sc, t, dur, chunks, hl):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    background(d, t)
    chip = sc.get("chip")
    if chip:
        f = font("Inter-Bold.otf", 40); cw = d.textlength(chip, font=f)
        rr(d, (W/2 - cw/2 - 40, 300, W/2 + cw/2 + 40, 380), 40, fill=(24, 36, 72), outline=COLORS["cyan"], width=3)
        ctext(d, (W/2, 340), chip, f, COLORS["cyan"])
    SCENES[sc["type"]](d, sc, t, dur)
    draw_caption(d, chunks, t, hl)
    return im

def tts(spec, outdir):
    import soundfile as sf
    from kokoro_onnx import Kokoro
    k = Kokoro(str(MODELS / "kokoro.onnx"), str(MODELS / "voices.bin"))
    durs = []
    for i, sc in enumerate(spec["scenes"]):
        smp, sr = k.create(sc["say"], voice=spec.get("voice", "am_michael"), speed=spec.get("speed", 1.08), lang="en-us")
        smp = np.concatenate([smp, np.zeros(int(sr * 0.25), dtype=smp.dtype)])
        sf.write(outdir / f"vo_{i:02d}.wav", smp, sr)
        durs.append(len(smp) / sr)
    return durs

def render(spec_path, only_preview=False):
    spec_path = Path(spec_path); spec = json.loads(spec_path.read_text())
    outdir = spec_path.parent; work = outdir / ".work"; work.mkdir(exist_ok=True)
    hl = {w.lower() for w in spec.get("highlight", [])}
    durs = tts(spec, work)
    total = sum(durs)
    if only_preview:
        sheet = Image.new("RGB", (270 * len(durs), 480))
        for i, (sc, dur) in enumerate(zip(spec["scenes"], durs)):
            ch = caption_chunks(sc.get("show", sc["say"]), dur)
            sheet.paste(frame(sc, dur * 0.7, dur, ch, hl).resize((270, 480)), (270 * i, 0))
        sheet.save(outdir / "preview.png"); print("preview", outdir / "preview.png", round(total, 1), "s"); return
    files = []
    for i, (sc, dur) in enumerate(zip(spec["scenes"], durs)):
        ch = caption_chunks(sc.get("show", sc["say"]), dur)
        n = int(round(dur * FPS)); tmp = work / f"s{i:02d}.tmp.mp4"; fin = work / f"s{i:02d}.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                              "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                              "-pix_fmt", "yuv420p", str(tmp)], stdin=subprocess.PIPE)
        for j in range(n):
            p.stdin.write(frame(sc, j / FPS, dur, ch, hl).tobytes())
        p.stdin.close()
        if p.wait() != 0: sys.exit(f"scene {i} failed")
        os.replace(tmp, fin); files.append(fin)
    (work / "v.txt").write_text("".join(f"file '{f.name}'\n" for f in files))
    (work / "a.txt").write_text("".join(f"file 'vo_{i:02d}.wav'\n" for i in range(len(durs))))
    run = lambda *a: subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *a], check=True, cwd=work)
    run("-f", "concat", "-safe", "0", "-i", "v.txt", "-c", "copy", "video.mp4")
    run("-f", "concat", "-safe", "0", "-i", "a.txt", "-c", "pcm_s16le", "voice.wav")
    run("-f", "lavfi", "-i", f"aevalsrc='0.05*sin(2*PI*110*t)*(0.6+0.4*sin(2*PI*0.25*t))+0.035*sin(2*PI*164.8*t)+0.03*sin(2*PI*220*t)*(0.5+0.5*sin(2*PI*0.5*t))':s=24000:d={total}", "pad.wav")
    run("-i", "video.mp4", "-i", "voice.wav", "-i", "pad.wav", "-filter_complex",
        f"[2:a]volume=0.5,afade=t=out:st={max(0, total - 1.5)}:d=1.5[m];[1:a][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5[a]",
        "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", "final.tmp.mp4")
    os.replace(work / "final.tmp.mp4", outdir / "video.mp4")
    print("video", outdir / "video.mp4", round(total, 1), "s")

if __name__ == "__main__":
    args = sys.argv[1:]
    render(args[-1], only_preview="--preview" in args)
