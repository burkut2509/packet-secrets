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
ENTRY = 0.25  # s; scene-start rule: main visual on screen at once, short entry from >= 70 %
def enter(t, at=0.0, start=0.7):
    """0 before `at`, then start..1 over ENTRY seconds (never an empty frame at a scene start)."""
    if t < at: return 0.0
    return start + (1 - start) * ease((t - at) / ENTRY)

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
                d.text((x - 110, y), p["label"], font=font("mono", 34), fill=col(p.get("color"), "orange"), anchor="rm")

def scene_compare(d, sc, t, dur):
    for side, cx, delay in (("left", 290, 0.0), ("right", 790, 0.45)):
        b = sc.get(side)
        if not b: continue
        a = enter(t, delay * dur)
        if a <= 0: continue
        c = col(b.get("color"), "pink" if side == "left" else "green")
        top = 560 + (1 - a) * 60
        rr(d, (cx - 220, top, cx + 220, top + 700), 36, fill=(16, 26, 52), outline=c, width=6)
        ctext(d, (cx, top + 90), b["head"].upper(), fit_font(d, b["head"].upper(), "Inter-Black.otf", 72, 400), c)
        if b.get("icon"):
            icon(d, b["icon"], cx, top + 300, c, 0.6)
        for i, line in enumerate(b.get("lines", [])[:4]):
            ctext(d, (cx, top + 470 + i * 62), line, fit_font(d, line, "Inter-SemiBold.otf", 44, 400), WHITE)
    if sc.get("vs", False):
        ctext(d, (W/2, 910), "VS", font("Inter-Black.otf", 44), DIM)

def scene_list(d, sc, t, dur):
    items = sc["items"][:5]
    for i, it in enumerate(items):
        at = 0.0 if i == 0 else (0.1 + i * (0.75 / max(1, len(items)))) * dur
        if t < at: continue
        a = enter(t, at)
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
    ctext(d, (W/2, 860), "SUBSCRIBE", font("Inter-Black.otf", int(70 * pulse)), WHITE)
    ctext(d, (W/2, 1040), "@packetsecrets", font("mono", 46), COLORS["cyan"])

def mascot(d, cx, cy, s, t, talk):
    """Packy: the channel's packet mascot. talk = 0..1 mouth opening from voice loudness."""
    c = COLORS["cyan"]; bob = math.sin(t * 4) * 8 * s
    cy += bob
    w, h = 300 * s, 210 * s
    rr(d, (cx - w/2, cy - h/2, cx + w/2, cy + h/2), int(40*s), fill=(16, 26, 52), outline=c, width=max(3, int(14*s)))
    d.line([(cx - w/2 + 24*s, cy - h/2 + 26*s), (cx, cy - 10*s), (cx + w/2 - 24*s, cy - h/2 + 26*s)], fill=c, width=max(3, int(10*s)))
    blink = (t % 3.2) < 0.12
    for ex in (-62, 62):
        x, y = cx + ex*s, cy + 22*s
        if blink:
            d.line([(x - 22*s, y), (x + 22*s, y)], fill=WHITE, width=max(2, int(8*s)))
        else:
            d.ellipse((x - 24*s, y - 24*s, x + 24*s, y + 24*s), fill=WHITE)
            d.ellipse((x - 10*s + 6*s, y - 10*s, x + 10*s + 6*s, y + 10*s), fill=BG)
    mo = 6*s + 26*s * talk
    d.ellipse((cx - 22*s, cy + 62*s - mo/2, cx + 22*s, cy + 62*s + mo/2), fill=COLORS["orange"])

def scene_terminal(d, sc, t, dur):
    lines = sc.get("lines", [])
    x0, y0, x1, y1 = 50, 500, 1030, 1330
    rr(d, (x0, y0, x1, y1), 28, fill=(6, 9, 20), outline=(40, 56, 96), width=4)
    rr(d, (x0, y0, x1, y0 + 70), 28, fill=(22, 32, 62))
    d.rectangle((x0, y0 + 40, x1, y0 + 70), fill=(22, 32, 62))
    for i, cc in enumerate(("pink", "yellow", "green")):
        d.ellipse((x0 + 30 + i*44, y0 + 22, x0 + 56 + i*44, y0 + 48), fill=COLORS[cc])
    title = sc.get("title", "packet-secrets lab")
    ctext(d, ((x0 + x1) / 2, y0 + 36), title, font("mono", 28), DIM)
    longest = max((len(l) for l in lines), default=20)
    size = 38 if len(lines) <= 6 else (34 if len(lines) <= 10 else 28)
    if sc.get("size"):  # big, phone-readable cold-open terminals (2-3 short lines)
        size = int(sc["size"])
    while not sc.get("size") and size > 28 and longest * d.textlength("M", font=font("mono", size)) > (x1 - x0 - 72) and len(lines) * 2 * size * 1.4 > (y1 - y0 - 140):
        size -= 2
    f = font("mono", size); lh = int(size * 1.42)
    maxc = int((x1 - x0 - 72) // d.textlength("M", font=f))
    shown = []
    for line in lines:
        while len(line) > maxc:
            cut = line.rfind(" ", 0, maxc)
            cut = cut if cut > maxc // 2 else maxc
            shown.append(line[:cut]); line = "   " + line[cut:].lstrip()
        shown.append(line)
    shown = shown[:19]
    t0, t1 = 0.05 * dur, sc.get("typeUntil", 0.7) * dur
    n = max(1, min(len(shown), int(len(shown) * ease((t - t0) / max(0.1, t1 - t0)) + 1)))
    if sc.get("typeUntil") == 0: n = len(shown)  # cold-open hook: whole clue on screen at frame 0
    hl = [h.lower() for h in sc.get("highlightLines", [])]
    for i, line in enumerate(shown[:n]):
        y = y0 + 110 + i * lh
        txt = line
        hit = any(h in line.lower() for h in hl)
        if hit:
            d.rectangle((x0 + 20, y - 6, x1 - 20, y + lh - 6), fill=(20, 60, 80))
        cl = COLORS["green"] if line.startswith(("$", ">>>", "   ")) and (line.startswith(("$", ">>>"))) else (COLORS["cyan"] if hit else (205, 214, 240))
        d.text((x0 + 36, y), txt, font=f, fill=cl)
    if n < len(shown) and int(t * 3) % 2 == 0:
        y = y0 + 110 + n * lh
        d.rectangle((x0 + 36, y, x0 + 36 + size * 0.6, y + size), fill=COLORS["green"])
    if sc.get("caption"):
        ctext(d, (W / 2, y1 + 70), sc["caption"], fit_font(d, sc["caption"], "Inter-Bold.otf", 40, 960), DIM)

def scene_cta2(d, sc, t, dur):
    s = 1.3 + 0.05 * math.sin(t * 5)
    mascot(d, W/2, 720, s, t, 0)
    pulse = 1 + 0.06 * math.sin(t * 7)
    bw, bh = 560 * pulse, 160 * pulse
    rr(d, (W/2 - bw/2, 1010 - bh/2, W/2 + bw/2, 1010 + bh/2), 80, fill=COLORS["pink"])
    ctext(d, (W/2, 1010), "SUBSCRIBE", font("Inter-Black.otf", int(70 * pulse)), WHITE)
    ctext(d, (W/2, 1170), "@packetsecrets", font("mono", 46), COLORS["cyan"])

SCENES = {"title": scene_title, "big": scene_title, "flow": scene_flow, "chain": scene_chain,
          "compare": scene_compare, "list": scene_list, "cta": scene_cta2, "terminal": scene_terminal}

# ---------------------------------------------------------------- captions
LIFT, CAP_Y, CAP_MAXW = 130, 1360, 900  # caption at ~71% height, away from the right-side buttons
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
            while d.textlength(line, font=font("Inter-Black.otf", size)) > CAP_MAXW: size -= 4
            f = font("Inter-Black.otf", size * (0.85 + 0.15 * pop))
            x = W / 2 - d.textlength(line, font=f) / 2
            for w in words:
                key = w.lower().strip(",.?:!\"'")
                c = COLORS["cyan"] if key in hl else WHITE
                d.text((x, CAP_Y), w.upper(), font=f, fill=c, anchor="lm", stroke_width=10, stroke_fill=BG)
                x += d.textlength(w.upper() + " ", font=f)
            return

# ---------------------------------------------------------------- frame + render
def frame(sc, t, dur, chunks, hl, talk=0.0):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    background(d, t)
    chip = sc.get("chip")
    if chip:
        f = fit_font(d, chip, "Inter-Bold.otf", 40, 680); cw = d.textlength(chip, font=f)
        cx = max(W/2, 250 + cw/2 + 40)
        rr(d, (cx - cw/2 - 40, 300, cx + cw/2 + 40, 380), 40, fill=(24, 36, 72), outline=COLORS["cyan"], width=3)
        ctext(d, (cx, 340), chip, f, COLORS["cyan"])
    SCENES[sc["type"]](d, sc, t, dur)
    if sc["type"] not in ("cta",) and not sc.get("noMascot"):
        mascot(d, 120, 345, 0.36, t, talk)
    # Shorts safe zone: lift the whole picture so captions and visuals stay clear of YouTube's bottom overlay
    lifted = Image.new("RGB", (W, H), BG); background(ImageDraw.Draw(lifted), t)
    lifted.paste(im.crop((0, LIFT, W, H)), (0, 0)); im = lifted; d = ImageDraw.Draw(im)
    draw_caption(d, chunks, t, hl)
    return im

# Channel voice: a fixed blend of stock voices, so it is not identical to any single stock voice.
VOICE_BLENDS = {"packet": {"am_onyx": 0.5, "am_fenrir": 0.35, "am_michael": 0.15}}
VOICE_PITCH = {"packet": 0.95}  # <1 = slightly deeper, tempo kept

def tts(spec, outdir):
    import soundfile as sf
    from kokoro_onnx import Kokoro
    k = Kokoro(str(MODELS / "kokoro.onnx"), str(MODELS / "voices.bin"))
    v = spec.get("voice", "packet")
    if v in VOICE_BLENDS:
        v = sum(k.get_voice_style(n) * w for n, w in VOICE_BLENDS[v].items()).astype(np.float32)
    durs = []
    for i, sc in enumerate(spec["scenes"]):
        smp, sr = k.create(sc["say"], voice=v, speed=spec.get("speed", 1.08), lang="en-us")
        smp = np.concatenate([smp, np.zeros(int(sr * 0.25), dtype=smp.dtype)])
        raw = outdir / f"vo_{i:02d}.raw.wav"; sf.write(raw, smp, sr)
        pf = VOICE_PITCH.get(spec.get("voice", "packet"), 1.0)
        if pf != 1.0:
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw), "-af",
                            f"asetrate={int(sr*pf)},aresample={sr},atempo={1/pf:.5f}", str(outdir / f"vo_{i:02d}.wav")], check=True)
            smp, sr = sf.read(outdir / f"vo_{i:02d}.wav")
        else:
            os.replace(raw, outdir / f"vo_{i:02d}.wav")
        durs.append(len(smp) / sr)
    return durs

def render(spec_path, only_preview=False):
    spec_path = Path(spec_path); spec = json.loads(spec_path.read_text())
    outdir = spec_path.parent; work = outdir / ".work"; work.mkdir(exist_ok=True)
    hl = {w.lower() for w in spec.get("highlight", [])}
    for sc in spec["scenes"]:
        if sc["type"] == "terminal" and sc.get("lab"):
            out = subprocess.run([sys.executable, str(ROOT / "lab.py"), *sc["lab"]], capture_output=True, text=True, timeout=60)
            sc["lines"] = [l for l in out.stdout.splitlines() if l.strip()]
            (outdir / f"lab_{sc['lab'][0]}.txt").write_text(out.stdout)
    durs = tts(spec, work)
    total = sum(durs)
    if only_preview:
        sheet = Image.new("RGB", (270 * len(durs), 480))
        for i, (sc, dur) in enumerate(zip(spec["scenes"], durs)):
            ch = caption_chunks(sc.get("show", sc["say"]), dur)
            sheet.paste(frame(sc, dur * 0.7, dur, ch, hl).resize((270, 480)), (270 * i, 0))
        sheet.save(outdir / "preview.png"); print("preview", outdir / "preview.png", round(total, 1), "s"); return
    import soundfile as sf
    files = []
    for i, (sc, dur) in enumerate(zip(spec["scenes"], durs)):
        ch = caption_chunks(sc.get("show", sc["say"]), dur)
        n = int(round(dur * FPS)); tmp = work / f"s{i:02d}.tmp.mp4"; fin = work / f"s{i:02d}.mp4"
        a, sr = sf.read(work / f"vo_{i:02d}.wav"); hop = sr // FPS
        env = np.array([np.sqrt(np.mean(a[j*hop:(j+1)*hop] ** 2)) if j*hop < len(a) else 0 for j in range(n)])
        env = np.clip(env / (env.max() + 1e-6) * 1.4, 0, 1)
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                              "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                              "-pix_fmt", "yuv420p", str(tmp)], stdin=subprocess.PIPE)
        for j in range(n):
            p.stdin.write(frame(sc, j / FPS, dur, ch, hl, float(env[j])).tobytes())
        p.stdin.close()
        if p.wait() != 0: sys.exit(f"scene {i} failed")
        os.replace(tmp, fin); files.append(fin)
    (work / "v.txt").write_text("".join(f"file '{f.name}'\n" for f in files))
    (work / "a.txt").write_text("".join(f"file 'vo_{i:02d}.wav'\n" for i in range(len(durs))))
    run = lambda *a: subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *a], check=True, cwd=work)
    run("-f", "concat", "-safe", "0", "-i", "v.txt", "-c", "copy", "video.mp4")
    run("-f", "concat", "-safe", "0", "-i", "a.txt", "-c", "pcm_s16le", "voice.wav")
    run("-f", "lavfi", "-i", f"aevalsrc='0.05*sin(2*PI*110*t)*(0.6+0.4*sin(2*PI*0.25*t))+0.035*sin(2*PI*164.8*t)+0.03*sin(2*PI*220*t)*(0.5+0.5*sin(2*PI*0.5*t))':s=24000:d={total}", "pad.wav")
    cta_at = sum(durs[:-1]) if spec["scenes"][-1]["type"] == "cta" else total
    run("-f", "lavfi", "-i", "aevalsrc='0.22*sin(2*PI*880*t)*exp(-6*t)*lt(t,0.18)+0.22*sin(2*PI*1318.5*(t-0.16))*exp(-5*(t-0.16))*gte(t,0.16)':s=24000:d=1.2", "chime.wav")
    run("-i", "video.mp4", "-i", "voice.wav", "-i", "pad.wav", "-i", "chime.wav", "-filter_complex",
        f"[2:a]volume=0.5,afade=t=out:st={max(0, total - 1.5)}:d=1.5[m];[3:a]adelay={int(cta_at*1000)}|{int(cta_at*1000)}[c];[1:a][m][c]amix=inputs=3:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5[a]",
        "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", "final.tmp.mp4")
    os.replace(work / "final.tmp.mp4", outdir / "video.mp4")
    print("video", outdir / "video.mp4", round(total, 1), "s")

if __name__ == "__main__":
    args = sys.argv[1:]
    render(args[-1], only_preview="--preview" in args)
