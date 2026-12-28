"""nba1o1 Short renderer (Turkish basketball explainers). Fork of pipeline/render.py with its own theme.

Usage:  python3 pipeline/render.py episodes/<id>/spec.json
Output: episodes/<id>/video.mp4  (1080x1920, 30 fps, H.264 + AAC)

A spec is a JSON file: see pipeline/SPEC.md for the format.
"""
import json, math, os, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "pipeline"))
import endcards, captions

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

BG = (18, 12, 10); GRID = (34, 24, 20); WHITE = (240, 244, 255); DIM = (120, 134, 170)
COLORS = {"cyan": (255, 140, 40), "blue": (70, 150, 255), "orange": (255, 140, 40), "green": (64, 230, 140),
          "pink": (255, 92, 150), "white": WHITE, "dim": DIM, "yellow": (255, 214, 64)}
def col(c, default="cyan"): return COLORS.get(c or default, COLORS[default])

def tr_upper(s): return s.replace("i", "İ").replace("ı", "I").upper()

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
    elif k == "box":  # open wooden crate (nba)
        for i in range(3): d.rectangle((cx - 110*s, cy - 70*s + i*52*s, cx + 110*s, cy - 24*s + i*52*s), fill=(176, 124, 80), outline=(30, 18, 12), width=5)
        for x in (-110, 80): d.rectangle((cx + x*s, cy - 70*s, cx + (x + 30)*s, cy + 80*s), fill=(150, 100, 62), outline=(30, 18, 12), width=5)
    elif k == "basket":  # peach basket (nba)
        d.polygon([(cx - 115*s, cy - 60*s), (cx + 115*s, cy - 60*s), (cx + 80*s, cy + 85*s), (cx - 80*s, cy + 85*s)], fill=(222, 178, 104), outline=(30, 18, 12))
        for i in range(-3, 4): d.line([(cx + i*34*s, cy - 60*s), (cx + i*24*s, cy + 85*s)], fill=(160, 116, 58), width=5)
        for i in (1, 2, 3): d.line([(cx - (115 - 9*i)*s, cy + (i*36 - 60)*s), (cx + (115 - 9*i)*s, cy + (i*36 - 60)*s)], fill=(160, 116, 58), width=6)
        for x in (-55, 5, 60): d.ellipse((cx + (x - 36)*s, cy - 112*s, cx + (x + 36)*s, cy - 42*s), fill=(255, 160, 96), outline=(30, 18, 12), width=4)
        d.rectangle((cx - 118*s, cy - 68*s, cx + 118*s, cy - 44*s), fill=(190, 142, 76), outline=(30, 18, 12), width=4)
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
        ctext(d, (cx, cy + 135*s), tr_upper(n["label"]), fit_font(d, tr_upper(n["label"]), "Inter-Black.otf", 42*s, 400), WHITE)

def packet(d, x, y, text, c):
    f = font("mono", 52)
    tw = d.textlength(text, font=f)
    rr(d, (x - tw/2 - 30, y - 48, x + tw/2 + 30, y + 48), 24, fill=c)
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
    f = fit_font(d, tr_upper(spec["text"]), "Inter-ExtraBold.otf", 80 * (0.8 + 0.2 * a), 980)
    ctext(d, (W/2, y), tr_upper(spec["text"]), f, col(spec.get("color"), "green"))


# ---------------------------------------------------------------- frame-filling layout (night studio 2026-12-14)
# Visual band (pre-lift coordinates): BAND_TOP..BAND_BOT = final 320..1290 px, just above the caption (final y=1360).
BAND_TOP, BAND_BOT, MIN_TXT = 450, 1420, 42  # MIN_TXT: smallest body text on screen (px at 1080 wide)
def wrap_text(d, text, name, size, maxw, maxlines=2, minsize=MIN_TXT):
    """Largest font (size..minsize) whose word-wrap fits maxw in <= maxlines lines. Returns (font, lines).
    If even minsize needs more lines, keeps minsize and allows more lines (never shrinks below minsize)."""
    words = str(text).split() or [""]
    def lay(sz):
        f = font(name, sz); out, cur = [], ""
        for w in words:
            tryl = (cur + " " + w).strip()
            if cur and d.textlength(tryl, font=f) > maxw: out.append(cur); cur = w
            else: cur = tryl
        out.append(cur); return f, out
    sz = int(size)
    while sz > minsize:
        f, ls = lay(sz)
        if len(ls) <= maxlines and all(d.textlength(l, font=f) <= maxw for l in ls): return f, ls
        sz -= 2
    f, ls = lay(minsize)
    if any(d.textlength(l, font=f) > maxw for l in ls):  # one unbreakable long word: shrink just enough
        sz = minsize
        while sz > 26 and any(d.textlength(l, font=font(name, sz)) > maxw for l in ls): sz -= 2
        f = font(name, sz)
    return f, ls

def block_h(f, lines, gap=1.18):
    return int(f.size * gap) * len(lines)

def draw_block(d, cx, top, f, lines, fill, gap=1.18, anchor="mm", x=None):
    lh = int(f.size * gap)
    for i, l in enumerate(lines):
        y = top + lh * i + lh / 2
        if anchor == "lm": d.text((x, y), l, font=f, fill=fill, anchor="lm")
        else: ctext(d, (cx, y), l, f, fill)
    return top + lh * len(lines)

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
    s = 1.25  # nodes 1.25x (frame-filling pass); labels >= 50 px
    node(d, L, LX, NY, s); node(d, R, RX, NY, s)
    wy = NY - 30
    wire(d, LX + 205, RX - 175, wy, sc.get("wire", "dashed"))
    for p in sc.get("packets", []):
        t0 = p.get("at", 0.3) * dur; t1 = t0 + p.get("travel", 0.9)
        if t0 <= t <= t1 + 0.15:
            k = ease((t - t0) / (t1 - t0))
            xa, xb = (LX, RX) if p.get("dir", "right") == "right" else (RX, LX)
            packet(d, lerp(xa, xb, k), wy - 200, p["label"], col(p.get("color"), "cyan"))
    if "lockAt" in sc:
        closed = t > sc["lockAt"] * dur
        lock(d, W/2, wy + 150, closed, COLORS["green"] if closed else DIM)
    badge(d, t, dur, sc.get("result"), NY + 360 if "lockAt" in sc else NY + 330)

def scene_chain(d, sc, t, dur):
    nodes = sc["nodes"]; n = len(nodes)
    top, bot = BAND_TOP + 90, BAND_BOT - 110
    ys = [top + i * ((bot - top) / max(1, n - 1)) for i in range(n)] if n > 1 else [(top + bot) / 2]
    gap = (bot - top) / max(1, n - 1) if n > 1 else 400
    s = max(0.55, min(0.9, gap / 260))
    x = 290; tx = x + 150 * s + 40; tw = W - 40 - tx
    for i in range(n - 1):
        d.line([(x, ys[i] + 120 * s), (x, ys[i + 1] - 120 * s)], fill=DIM, width=8)
    for i, nd in enumerate(nodes):
        icon(d, nd.get("icon"), x, ys[i], col(nd.get("color"), "cyan"), s)
        lab = tr_upper(nd["label"]) if nd.get("label") else ""
        fl, ll = wrap_text(d, lab, "Inter-Black.otf", 64, tw, 1, 46) if lab else (None, [])
        fn, nl = wrap_text(d, nd["note"], "Inter-SemiBold.otf", 46, tw, 2, MIN_TXT) if nd.get("note") else (None, [])
        h = (block_h(fl, ll, 1.1) if ll else 0) + (block_h(fn, nl, 1.15) if nl else 0)
        y = ys[i] - h / 2
        if ll: y = draw_block(d, 0, y, fl, ll, WHITE, 1.1, "lm", tx)
        if nl: draw_block(d, 0, y, fn, nl, (170, 182, 214), 1.15, "lm", tx)
    p = sc.get("packet")
    if p:
        t0, t1 = p.get("from", 0.15) * dur, p.get("to", 0.85) * dur
        if t0 <= t <= t1 + 0.3:
            k = ease((t - t0) / (t1 - t0)) * (n - 1)
            i = min(int(k), n - 2); f = k - i
            y = lerp(ys[i], ys[i + 1], f)
            r = 32
            d.ellipse((x - r, y - r, x + r, y + r), fill=col(p.get("color"), "orange"))
            if p.get("label"):
                d.text((x - 150 * s - 10, y), p["label"], font=fit_font(d, p["label"], "mono", 44, x - 150 * s - 30), fill=col(p.get("color"), "orange"), anchor="rm")

def dim_c(c, k=0.4):  # colour faded toward the background (k=1: full colour)
    return tuple(int(lerp(BG[j], c[j], k)) for j in range(3))
FIRST_ALL_BY = 0.25  # s; in a Short's first scene every card/row starts by then, so all is fully on screen by ~0.5 s

def reveal_at(sc, dur, i, n, default):
    """Start time (s) of card/row i: spec `delays` (fractions of the scene) or the default; capped in scene 1."""
    dl = sc.get("delays") or []
    at = (dl[i] if i < len(dl) else default) * dur
    if i == 0 and sc.get("type") == "compare": at = 0.0  # first card always on screen at t=0
    if sc.get("_first"): at = min(at, FIRST_ALL_BY * i / max(1, n - 1))
    return max(0.0, at)

def scene_compare(d, sc, t, dur):
    """Two cards. `delays`: [left, right] (fractions of the scene; left is always 0). A card not on yet is drawn as a
    dim outline with its head readable (body hidden), so the band is never half empty; scene 1 shows both by ~0.5 s."""
    sides = (("left", 280, 0.0), ("right", 800, 0.45))
    hw, ch = 250, BAND_BOT - BAND_TOP - 60  # two cards fill the band (500 x ~910 px each)
    for k, (side, cx, default) in enumerate(sides):
        b = sc.get(side)
        if not b: continue
        at = reveal_at(sc, dur, k, 2, default)
        c = col(b.get("color"), "pink" if side == "left" else "green")
        if t < at:  # ghost: outline + head, lights up when spoken
            rr(d, (cx - hw, BAND_TOP, cx + hw, BAND_TOP + ch), 40, fill=(26, 18, 15), outline=dim_c(c, 0.45), width=5)
            fh, hl_ = wrap_text(d, tr_upper(b["head"]), "Inter-Black.otf", 88, 2 * hw - 50, 2, 48)
            draw_block(d, cx, BAND_TOP + 40, fh, hl_, dim_c(c, 0.55), 1.05)
            continue
        a = enter(t, at)
        top = BAND_TOP + (1 - a) * 60
        rr(d, (cx - hw, top, cx + hw, top + ch), 40, fill=(16, 26, 52), outline=c, width=7)
        fh, hl_ = wrap_text(d, tr_upper(b["head"]), "Inter-Black.otf", 88, 2 * hw - 50, 2, 48)
        y = draw_block(d, cx, top + 40, fh, hl_, c, 1.05)
        mid = b.get("icon") or b.get("big")
        if b.get("icon"):
            icon(d, b["icon"], cx, y + 180, c, 0.95); y += 360
        elif b.get("big"):  # big number in the card's empty middle (nba)
            by = max(top + 300, y + 130)  # never touches a 2-line header
            ctext(d, (cx, by), str(b["big"]), fit_font(d, str(b["big"]), "Inter-Black.otf", 280, 440), WHITE)
        if b.get("big") and not b.get("icon"): y = max(top + 300, y + 130) + 160
        lines = b.get("lines", [])[:4]
        avail = top + ch - 40 - (y if mid else y + 20)
        size = 62
        while True:
            lay = [wrap_text(d, ln, "Inter-SemiBold.otf", size, 2 * hw - 56, 2, min(size, MIN_TXT)) for ln in lines]
            tot = sum(block_h(f, ls, 1.15) + 22 for f, ls in lay)
            if tot <= avail or size <= MIN_TXT: break
            size -= 2
        yy = (y if mid else y + 20) + max(0, (avail - tot) / 2)
        for f, ls in lay:
            yy = draw_block(d, cx, yy, f, ls, WHITE, 1.15) + 22
    if sc.get("vs", False):
        vy = BAND_TOP + (BAND_BOT - BAND_TOP - 60) / 2
        d.ellipse((W/2 - 46, vy - 46, W/2 + 46, vy + 46), fill=BG, outline=DIM, width=4)
        ctext(d, (W/2, vy), "VS", font("Inter-Black.otf", 44), WHITE)

def scene_list(d, sc, t, dur):
    """Numbered rows. `delays`: per-row start (fraction of the scene). Rows not spoken yet show as dim numbered outlines."""
    items = sc["items"][:5]; n = max(1, len(items))
    gap = min(240, (BAND_BOT - BAND_TOP) / n); box = min(140, gap - 36)
    y0 = BAND_TOP + ((BAND_BOT - BAND_TOP) - gap * n) / 2
    for i, it in enumerate(items):
        at = reveal_at(sc, dur, i, n, 0.0 if i == 0 else 0.1 + i * (0.75 / n))
        yc = y0 + i * gap + gap / 2
        c = col(it.get("color") if isinstance(it, dict) else None, "cyan")
        if t < at:  # ghost row: numbered outline, text hidden until it is spoken
            rr(d, (60, yc - box / 2, 60 + box, yc + box / 2), 32, outline=dim_c(c, 0.5), width=5)
            ctext(d, (60 + box / 2, yc), str(i + 1), font("Inter-Black.otf", int(box * 0.6)), dim_c(c, 0.5))
            d.line([(60 + box + 40, yc), (W - 160, yc)], fill=dim_c(DIM, 0.35), width=4)
            continue
        a = enter(t, at)
        x0 = 60 + (1 - a) * 80
        label = it["text"] if isinstance(it, dict) else it
        rr(d, (x0, yc - box / 2, x0 + box, yc + box / 2), 32, fill=c)
        ctext(d, (x0 + box / 2, yc), str(i + 1), font("Inter-Black.otf", int(box * 0.6)), BG)
        tx = x0 + box + 40
        f, ls = wrap_text(d, label, "Inter-ExtraBold.otf", 78, W - 50 - tx, 2, 46)
        draw_block(d, 0, yc - block_h(f, ls, 1.12) / 2, f, ls, WHITE, 1.12, "lm", tx)

def scene_cta(d, sc, t, dur):
    pulse = 1 + 0.06 * math.sin(t * 7)
    bw, bh = 560 * pulse, 170 * pulse
    rr(d, (W/2 - bw/2, 860 - bh/2, W/2 + bw/2, 860 + bh/2), 85, fill=COLORS["pink"])
    ctext(d, (W/2, 860), "ABONE OL", font("Inter-Black.otf", int(76 * pulse)), WHITE)
    ctext(d, (W/2, 1040), "@packetsecrets", font("mono", 46), COLORS["cyan"])

def mascot(d, cx, cy, s, t, talk):
    """'Topik': the channel's basketball mascot."""
    bob = abs(math.sin(t * 4)) * -14 * s; cy += bob; r = 110 * s; c = (255, 140, 40)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=c, outline=(40, 20, 10), width=max(3, int(10 * s)))
    lw = max(2, int(7 * s))
    d.line([(cx, cy - r), (cx, cy + r)], fill=(40, 20, 10), width=lw); d.line([(cx - r, cy), (cx + r, cy)], fill=(40, 20, 10), width=lw)
    d.arc((cx - r * 1.6, cy - r, cx - r * 0.35, cy + r), -48, 48, fill=(40, 20, 10), width=lw)
    d.arc((cx + r * 0.35, cy - r, cx + r * 1.6, cy + r), 132, 228, fill=(40, 20, 10), width=lw)
    blink = (t % 3.2) < 0.12
    for ex in (-38, 38):
        x, y = cx + ex * s, cy - 18 * s
        if blink: d.line([(x - 16 * s, y), (x + 16 * s, y)], fill=WHITE, width=max(2, int(7 * s)))
        else:
            d.ellipse((x - 20 * s, y - 20 * s, x + 20 * s, y + 20 * s), fill=WHITE, outline=(40, 20, 10), width=max(1, int(3 * s)))
            d.ellipse((x - 7 * s, y - 7 * s, x + 9 * s, y + 9 * s), fill=BG)
    mo = 6 * s + 22 * s * talk
    d.ellipse((cx - 20 * s, cy + 38 * s - mo / 2, cx + 20 * s, cy + 38 * s + mo / 2), fill=(40, 20, 10))

def team_badge(d, cx, cy, r, abbr, c1, c2, ink=None):
    """Original round team badge (no real logos): two-tone ring, ball seams, abbreviation. Sample for approval."""
    ink = ink or WHITE; dark = (30, 20, 16)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=c2, outline=dark, width=max(3, int(r * 0.05)))
    ri = r * 0.80
    d.ellipse((cx - ri, cy - ri, cx + ri, cy + ri), fill=c1, outline=dark, width=max(2, int(r * 0.03)))
    sc = tuple(int(v * 0.78) for v in c1); lw = max(2, int(r * 0.035))
    d.arc((cx - ri * 1.55, cy - ri, cx - ri * 0.30, cy + ri), -50, 50, fill=sc, width=lw)
    d.arc((cx + ri * 0.30, cy - ri, cx + ri * 1.55, cy + ri), 130, 230, fill=sc, width=lw)
    d.line([(cx, cy - ri), (cx, cy + ri)], fill=sc, width=lw)
    f = fit_font(d, abbr, "Inter-Black.otf", r * 0.62, ri * 1.7)
    ctext(d, (cx, cy + r * 0.02), abbr, f, ink)
    for a in (-1, 1):  # two small stars on the outer ring
        sx, sy, k = cx + a * r * 0.90, cy, r * 0.10
        d.polygon([(sx + k * math.cos(math.pi / 2 + i * math.pi * 0.8), sy - k * math.sin(math.pi / 2 + i * math.pi * 0.8)) for i in range(5)], fill=c1)

SKIN = {"light": (238, 200, 170), "medium": (176, 122, 84), "dark": (102, 64, 42)}
HAIR = {"light": (70, 46, 30), "medium": (40, 28, 22), "dark": (24, 18, 15)}

def player_back(d, cx, top, s, surname, number, c1, c2, skin="medium"):
    """Original back-view player silhouette with surname + number (no likeness, no real uniform).
    skin: "light" | "medium" | "dark" (match the real player) or an RGB tuple."""
    dark = (30, 20, 16); lw = max(2, int(5 * s))
    hair = HAIR.get(skin, (40, 28, 22)) if isinstance(skin, str) else (40, 28, 22)
    skin = SKIN.get(skin, SKIN["medium"]) if isinstance(skin, str) else skin
    hx, hy, hr = cx, top + 70 * s, 62 * s
    d.rounded_rectangle((cx - 30 * s, hy + 40 * s, cx + 30 * s, hy + 90 * s), int(10 * s), fill=skin, outline=dark, width=lw)  # neck
    for a in (-1, 1):  # arms
        x0, x1 = cx + a * 136 * s, cx + a * 182 * s
        d.rounded_rectangle((min(x0, x1), top + 178 * s, max(x0, x1), top + 430 * s), int(23 * s), fill=skin, outline=dark, width=lw)
    d.ellipse((hx - hr, hy - hr, hx + hr, hy + hr), fill=hair, outline=dark, width=lw)  # head (hair, from behind)
    body = [(cx - 150 * s, top + 165 * s), (cx - 70 * s, top + 145 * s), (cx + 70 * s, top + 145 * s), (cx + 150 * s, top + 165 * s),
            (cx + 132 * s, top + 470 * s), (cx - 132 * s, top + 470 * s)]
    d.polygon(body, fill=c1, outline=dark, width=lw)
    d.line([(cx - 150 * s, top + 165 * s), (cx - 132 * s, top + 470 * s)], fill=c2, width=max(3, int(10 * s)))
    d.line([(cx + 150 * s, top + 165 * s), (cx + 132 * s, top + 470 * s)], fill=c2, width=max(3, int(10 * s)))
    d.rounded_rectangle((cx - 140 * s, top + 465 * s, cx + 140 * s, top + 600 * s), int(14 * s), fill=c1, outline=dark, width=lw)  # shorts
    d.line([(cx, top + 520 * s), (cx, top + 600 * s)], fill=dark, width=lw)
    for a in (-1, 1):  # legs
        d.rounded_rectangle((cx + a * 70 * s - 32 * s, top + 600 * s, cx + a * 70 * s + 32 * s, top + 760 * s), int(18 * s), fill=skin, outline=dark, width=lw)
    name = tr_upper(surname)
    ctext(d, (cx, top + 210 * s), name, fit_font(d, name, "Inter-Black.otf", 44 * s, 230 * s), c2)
    ctext(d, (cx, top + 330 * s), str(number), font("Inter-Black.otf", 150 * s), c2, stroke=0)

def _packy_unused(d, cx, cy, s, t, talk):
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
    if sc.get("focus"):  # keep only the command line(s) and the highlighted lines (still real output, just cropped)
        hl0 = [h.lower() for h in sc.get("highlightLines", [])]
        lines = [l for l in lines if l.startswith(("$", ">>>")) or any(h in l.lower() for h in hl0)] or lines
    x0, y0, x1, y1 = 36, BAND_TOP, W - 36, BAND_BOT - 90
    inner_w, inner_h = x1 - x0 - 64, y1 - y0 - 120
    mw = lambda sz: d.textlength("M", font=font("mono", sz))
    hl = [h.lower() for h in sc.get("highlightLines", [])]
    hitset = set()  # indices of wrapped rows whose ORIGINAL line matches a highlight (continuations included)
    def wrapped(sz):
        maxc = max(8, int(inner_w // mw(sz))); out = []; hitset.clear()
        for line in lines:
            hit0 = any(h in line.lower() for h in hl); first = len(out)
            while len(line) > maxc:
                cut = line.rfind(" ", 0, maxc)
                if cut <= maxc // 2:  # no space: break after _ - , : / . instead of mid-token
                    cut = max(line.rfind(ch, 0, maxc - 1) for ch in "_-,:/.") + 1
                    cut = cut if cut > maxc // 2 else maxc
                out.append(line[:cut]); line = "   " + line[cut:].lstrip()
            out.append(line)
            if hit0: hitset.update(range(first, len(out)))
        return out
    if sc.get("size"):  # explicit size (e.g. 80 for a 2-3 line cold-open hook)
        size = int(sc["size"])
    else:  # biggest mono size (72 .. 42): first try without wrapping (>= 46 px), else wrapped without scrolling
        fits = lambda sz, nowrap: len(wrapped(sz)) * int(sz * 1.4) <= inner_h and (not nowrap or len(wrapped(sz)) == len(lines))
        size = next((sz for sz in range(72, 45, -2) if fits(sz, True)), None) or next((sz for sz in range(72, 41, -2) if fits(sz, False)), 42)
    f = font("mono", size); lh = int(size * 1.4)
    shown = wrapped(size); cap = max(1, int(inner_h // lh))
    bh = min(y1 - y0, 120 + min(cap, len(shown)) * lh + 30)  # box hugs the output, centred in the band
    y0 = BAND_TOP + ((y1 - BAND_TOP) - bh) // 2; y1 = y0 + bh
    rr(d, (x0, y0, x1, y1), 28, fill=(6, 9, 20), outline=(40, 56, 96), width=4)
    rr(d, (x0, y0, x1, y0 + 76), 28, fill=(22, 32, 62))
    d.rectangle((x0, y0 + 40, x1, y0 + 76), fill=(22, 32, 62))
    for i, cc in enumerate(("pink", "yellow", "green")):
        d.ellipse((x0 + 30 + i*46, y0 + 24, x0 + 58 + i*46, y0 + 52), fill=COLORS[cc])
    title = sc.get("title", "packet-secrets lab")
    ctext(d, ((x0 + x1) / 2 + 60, y0 + 38), title, fit_font(d, title, "mono", 34, x1 - x0 - 260), DIM)
    t0, t1 = 0.05 * dur, sc.get("typeUntil", 0.7) * dur
    n = max(1, min(len(shown), int(len(shown) * ease((t - t0) / max(0.1, t1 - t0)) + 1)))
    if sc.get("typeUntil") == 0: n = len(shown)  # cold-open hook: whole clue on screen at frame 0
    start = max(0, n - cap)  # long output scrolls like a real terminal instead of shrinking the font
    if n == len(shown) and start > 0:
        hits = sorted(hitset)
        if hits and hits[0] < start: start = max(0, min(hits[0] - 1, len(shown) - cap))
    for row, line in enumerate(shown[start:min(n, start + cap)]):
        y = y0 + 110 + row * lh
        hit = (start + row) in hitset
        if hit:
            d.rectangle((x0 + 16, y - 8, x1 - 16, y + lh - 8), fill=(20, 60, 80))
        cl = COLORS["green"] if line.startswith(("$", ">>>")) else (COLORS["cyan"] if hit else (205, 214, 240))
        d.text((x0 + 32, y), line, font=f, fill=cl)
    if n < len(shown) and int(t * 3) % 2 == 0:
        y = y0 + 110 + min(n - start, cap - 1) * lh
        d.rectangle((x0 + 32, y, x0 + 32 + size * 0.6, y + size), fill=COLORS["green"])
    if sc.get("caption"):
        ctext(d, (W / 2, y1 + 48), sc["caption"], fit_font(d, sc["caption"], "Inter-Bold.otf", 44, 1000), (150, 162, 196))

# end cards: layouts live in pipeline/endcards.py (shared by both channels), chosen by cta.layout
scene_cta2 = endcards.make({**{k: globals()[k] for k in ("W", "BG", "WHITE", "font", "rr", "ctext", "wrap_text", "block_h", "draw_block", "enter", "mascot")},
    "accent": COLORS["orange"], "button": (220, 60, 50), "btn_text": "ABONE OL", "btn_size": 76, "handle": "@nba1o1tr",
    "panel": (34, 24, 20), "check": COLORS["green"], "next_label": "SIRADAKİ", "recap_label": "AKLINDA KALSIN", "big": 1.75})

WOOD, WOOD2, LINEC = (214, 160, 100), (200, 146, 88), (250, 245, 235)
def court_xy(x, y):  # normalised 0-1 -> pixels on the half court (hoop at top)
    return 110 + x * 860, 520 + y * 800

def scene_court(d, sc, t, dur):
    x0, y0, x1, y1 = 110, 520, 970, 1320
    d.rectangle((x0, y0, x1, y1), fill=WOOD)
    for x in range(x0, x1, 60): d.line([(x, y0), (x, y1)], fill=WOOD2, width=3)
    hl = sc.get("highlight"); flash = 0.55 + 0.45 * math.sin(t * 6)
    kx0, kx1, ky1 = 370, 710, 520 + 380
    if sc.get("paint"):  # paint width in feet, animated (daily run 2026-12-28): {"from": 6, "to": 12, "at": 0.4}; 16 ft = today's drawn width
        pw = sc["paint"]; fw = pw.get("from", 16)
        if "to" in pw: fw = lerp(fw, pw["to"], ease((t - pw.get("at", 0.4) * dur) / 1.2))
        half = 170 * fw / 16; kx0, kx1 = 540 - half, 540 + half
    if hl == "paint": d.rectangle((kx0, y0, kx1, ky1), fill=lerp_c((214, 160, 100), (230, 70, 50), flash))
    if hl == "three" and not sc.get("nothree"):
        d.rectangle((x0, y0, x1, y1), fill=lerp_c(WOOD, (90, 150, 230), 0.35 * flash))
        d.pieslice((x0 + 40, y0 - 380, x1 - 40, y0 + 480), 0, 180, fill=WOOD)
    d.rectangle((x0, y0, x1, y1), outline=LINEC, width=8)
    d.rectangle((kx0, y0, kx1, ky1), outline=LINEC, width=7)
    d.ellipse((440, ky1 - 100, 640, ky1 + 100), outline=LINEC, width=7)
    if not sc.get("nothree"):  # nothree: true = court before 1979-80 (no three-point line)
        d.arc((x0 + 40, y0 - 380, x1 - 40, y0 + 480), 0, 180, fill=LINEC, width=7)
        d.line([(x0 + 40, y0), (x0 + 40, y0 + 50)], fill=LINEC, width=7); d.line([(x1 - 40, y0), (x1 - 40, y0 + 50)], fill=LINEC, width=7)
    if sc.get("ra"):  # restricted area arc (charge/block); drawn a little larger than scale so it reads on a phone
        r = 105; cx0, cy0 = 540, y0 + 86
        f = lerp_c(WOOD, (90, 190, 120), 0.45 + 0.35 * flash) if sc["ra"] == "flash" else WOOD
        d.pieslice((cx0 - r, cy0 - r, cx0 + r, cy0 + r), 0, 180, fill=f); d.rectangle((cx0 - r, y0 + 60, cx0 + r, cy0), fill=f)
        d.arc((cx0 - r, cy0 - r, cx0 + r, cy0 + r), 0, 180, fill=(40, 120, 70), width=9)
        for x in (cx0 - r, cx0 + r - 9): d.rectangle((x, y0 + 60, x + 8, cy0), fill=(40, 120, 70))
    d.line([(470, y0 + 60), (610, y0 + 60)], fill=LINEC, width=8)
    d.ellipse((520, y0 + 66, 560, y0 + 106), outline=(240, 90, 40), width=7)
    for a in sc.get("arrows", []):
        if t < a.get("at", 0.2) * dur: continue
        k = ease((t - a.get("at", 0.2) * dur) / 0.6)
        (ax, ay), (bx, by) = court_xy(*a["from"]), court_xy(*a["to"])
        ex, ey = lerp(ax, bx, k), lerp(ay, by, k)
        c = col(a.get("color"), "white")
        d.line([(ax, ay), (ex, ey)], fill=c, width=8)
        if k > 0.95:
            ang = math.atan2(by - ay, bx - ax)
            d.polygon([(bx, by), (bx - 34 * math.cos(ang - 0.45), by - 34 * math.sin(ang - 0.45)), (bx - 34 * math.cos(ang + 0.45), by - 34 * math.sin(ang + 0.45))], fill=c)
    for pl in sc.get("players", []):
        px, py = court_xy(pl["x"], pl["y"])
        if "to" in pl:
            k = ease((t - pl.get("at", 0.2) * dur) / pl.get("travel", 1.0))
            tx, ty = court_xy(*pl["to"]); px, py = lerp(px, tx, k), lerp(py, ty, k)
        c = (220, 60, 50) if pl.get("team", "a") == "a" else (70, 120, 220)
        d.ellipse((px - 34, py - 34, px + 34, py + 34), fill=c, outline=WHITE, width=5)
        if pl.get("label"): ctext(d, (px, py), str(pl["label"]), font("Inter-Black.otf", 32), WHITE)
        if pl.get("ball"): d.ellipse((px + 22, py - 52, px + 52, py - 22), fill=(255, 140, 40), outline=(40, 20, 10), width=3)
    if sc.get("timer"):
        a, b = sc["timer"].get("from", 24), sc["timer"].get("to", 0)
        v = max(b, a - (a - b) * min(1, t / (dur * sc["timer"].get("span", 0.9))))
        rr(d, (W - 260, 420, W - 60, 500), 16, fill=(10, 10, 10), outline=LINEC, width=4)
        ctext(d, (W - 160, 460), f"{int(math.ceil(v)):02d}", font("mono", 56), (255, 60, 50) if v <= 5 else (255, 200, 60))
    if sc.get("label"):
        ctext(d, (W / 2, 1380), sc["label"], fit_font(d, sc["label"], "Inter-ExtraBold.otf", 52, 960), col(sc.get("labelColor"), "orange"))

def scene_player(d, sc, t, dur):
    """Original player card: back-view figure in team colours + original team badge (approved look)."""
    tm = sc.get("team", {}); c1 = tuple(tm.get("c1", (40, 40, 60))); c2 = tuple(tm.get("c2", (255, 200, 60)))
    if sc.get("name"):
        nm = tr_upper(sc["name"])
        ctext(d, (W/2, 470), nm, fit_font(d, nm, "Inter-Black.otf", 96, 960), WHITE)
    a = enter(t)
    player_back(d, W/2 - 40, 545 + (1 - a) * 90, 0.92, sc.get("surname", ""), sc.get("number", ""), c1, c2, sc.get("skin", "medium"))
    if tm.get("abbr") and t > 0.3:
        b = ease(min(1, (t - 0.3) / 0.35))
        team_badge(d, 860, 720, 105 * (0.6 + 0.4 * b), tm["abbr"], c1, c2)
    if sc.get("sub") and t > 0.6:
        f = fit_font(d, sc["sub"], "Inter-ExtraBold.otf", 54, 960)
        ctext(d, (W/2, 1300), sc["sub"], f, COLORS["orange"])

def lerp_c(a, b, t): return tuple(int(lerp(x, y, t)) for x, y in zip(a, b))

def scene_stat(d, sc, t, dur):
    y = BAND_TOP - 20
    if sc.get("name"):
        f, ls = wrap_text(d, tr_upper(sc["name"]), "Inter-Black.otf", 100, 980, 1, 60)
        y = draw_block(d, W / 2, y, f, ls, WHITE, 1.05)
    if sc.get("sub"):
        f, ls = wrap_text(d, sc["sub"], "Inter-SemiBold.otf", 52, 960, 2, MIN_TXT)
        y = draw_block(d, W / 2, y + 4, f, ls, (170, 182, 214), 1.15)
    items = sc.get("items", [])[:4]; n = max(1, len(items))
    top = y + 40; gap = min(280, (BAND_BOT - top) / n); h = gap - 34
    for i, it in enumerate(items):
        at = reveal_at(sc, dur, i, n, 0.0 if i == 0 else 0.08 + i * 0.12)
        yy = top + i * gap
        c = col(it.get("color"), "orange")
        if t < at:  # ghost row (night studio 2026-12-23): dim outline + dim label, value lights up when spoken
            rr(d, (60, yy, 1020, yy + h), 34, fill=(26, 18, 15), outline=dim_c(c, 0.45), width=5)
            ctext(d, (250, yy + h / 2), "?", font("Inter-Black.otf", int(min(110, h * 0.75))), dim_c(c, 0.45))
            f, ls = wrap_text(d, it["label"], "Inter-ExtraBold.otf", 60, 1000 - 450, 2, MIN_TXT)
            draw_block(d, 0, yy + h / 2 - block_h(f, ls, 1.12) / 2, f, ls, dim_c(WHITE, 0.4), 1.12, "lm", 450)
            continue
        k = ease((t - at) / 0.8)
        rr(d, (60, yy, 1020, yy + h), 34, fill=(34, 24, 20), outline=col(it.get("color"), "orange"), width=6)
        v = it["value"]
        try:
            if it.get("count") is False: raise ValueError
            num = float(str(v).replace(",", ".")); dec = len(str(v).split(".")[1]) if "." in str(v) else 0
            shown = f"{num * k:.{dec}f}"
        except ValueError:
            shown = str(v)
        txt = shown + it.get("unit", "")
        ctext(d, (250, yy + h / 2), txt, fit_font(d, str(v) + it.get("unit", ""), "Inter-Black.otf", min(110, h * 0.75), 340), col(it.get("color"), "orange"))
        f, ls = wrap_text(d, it["label"], "Inter-ExtraBold.otf", 60, 1000 - 450, 2, MIN_TXT)
        draw_block(d, 0, yy + h / 2 - block_h(f, ls, 1.12) / 2, f, ls, WHITE, 1.12, "lm", 450)

def ball(d, cx, cy, r, kind="orange", spin=0.0):
    """Original basketball drawing. kind: brown | orange | tricolor (red/white/blue, ABA style colours)."""
    ink = (30, 18, 12); lw = max(3, int(r * 0.055))
    base = {"brown": (112, 66, 36), "orange": (255, 140, 40), "tricolor": (240, 240, 244)}[kind]
    S = int(r * 2 + 12); im = Image.new("RGB", (S, S), base); b = ImageDraw.Draw(im); c = S / 2
    if kind == "tricolor":
        for k, f in enumerate(((200, 40, 50), (240, 240, 244), (40, 80, 180), (240, 240, 244))):
            b.rectangle((k * S / 4, 0, (k + 1) * S / 4, c), fill=f)
            b.rectangle((k * S / 4, c, (k + 1) * S / 4, S), fill=((40, 80, 180), (240, 240, 244), (200, 40, 50), (240, 240, 244))[k])
    b.line([(c, 0), (c, S)], fill=ink, width=lw); b.line([(0, c), (S, c)], fill=ink, width=lw)
    b.arc((c - r * 1.6, c - r, c - r * 0.35, c + r), -60, 60, fill=ink, width=lw)
    b.arc((c + r * 0.35, c - r, c + r * 1.6, c + r), 120, 240, fill=ink, width=lw)
    im = im.rotate(spin, resample=Image.BICUBIC, fillcolor=base)
    m = Image.new("L", (S, S), 0); ImageDraw.Draw(m).ellipse((c - r, c - r, c + r, c + r), fill=255)
    d._image.paste(im, (int(cx - c), int(cy - c)), m)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=ink, width=lw)

def scene_balls(d, sc, t, dur):
    """1-3 bouncing balls on a parquet floor. balls: [{kind, label, at}], big = text above, label = text below."""
    x0, y0, x1, y1 = 60, 620 if sc.get("big") else 470, 1020, 1300
    d.rectangle((x0, y0, x1, y1), fill=(150, 100, 62))
    for k, y in enumerate(range(y0, y1, 70)):
        d.line([(x0, y), (x1, y)], fill=(130, 84, 50), width=4)
        for x in range(x0 + (k % 2) * 120, x1, 240): d.line([(x, y), (x, min(y + 70, y1))], fill=(130, 84, 50), width=4)
    d.rectangle((x0, y0, x1, y1), outline=(245, 235, 220), width=8)
    if sc.get("big"): ctext(d, (W / 2, 520), sc["big"], fit_font(d, sc["big"], "Inter-Black.otf", 130, 940), WHITE)
    if sc.get("fly"):  # small ball passed quickly across the floor (shows how hard/easy a colour is to follow)
        r = 62; u = (t / 0.9) % 2; u = u if u <= 1 else 2 - u
        cx = lerp(x0 + 130, x1 - 130, ease(u)); cy = lerp(y1 - 330, y0 + 200, math.sin(math.pi * u))
        ball(d, cx, cy, r, sc["balls"][0].get("kind", "brown"), -t * 240)
        for px, n_ in ((x0 + 100, "1"), (x1 - 100, "2")):
            d.ellipse((px - 55, y1 - 270, px + 55, y1 - 160), fill=(220, 60, 50), outline=WHITE, width=6)
            ctext(d, (px, y1 - 215), n_, font("Inter-Black.otf", 54), WHITE)
        if sc.get("label"): ctext(d, (W / 2, 1375), sc["label"], fit_font(d, sc["label"], "Inter-ExtraBold.otf", 56, 960), col(sc.get("labelColor"), "orange"))
        return
    bs = sc["balls"]; n = len(bs); r = {1: 210, 2: 175, 3: 130}[n]
    for i, b in enumerate(bs):
        at = b.get("at", 0) * dur
        if t < at: continue
        cx = x0 + (x1 - x0) * (i + 0.5) / n; floor = y1 - 150 - r
        hop = abs(math.sin((t - at) * 3.4 + 1.2 + i * 0.5)) * max(60, floor - r - y0 - 50) * (1.0 if n == 1 else 0.8)
        k = 1 - 0.6 * hop / max(1, floor - y0)
        d.ellipse((cx - r * 0.8 * k, y1 - 150 - 16, cx + r * 0.8 * k, y1 - 150 + 16), fill=(104, 66, 40))
        ball(d, cx, floor - hop, r * enter(t, at), b.get("kind", "orange"), -t * 60)
        if b.get("label"):
            ctext(d, (cx, y1 - 70), b["label"], fit_font(d, b["label"], "Inter-Black.otf", 64, (x1 - x0) / n - 24), WHITE, 6)
    if sc.get("label"):
        ctext(d, (W / 2, 1375), sc["label"], fit_font(d, sc["label"], "Inter-ExtraBold.otf", 56, 960), col(sc.get("labelColor"), "orange"))

def scene_hoop(d, sc, t, dur):
    """Front view of a hoop with a height ruler. kind: basket (peach basket nailed to a balcony rail, 1891) | rim (plain board + rim).
    ft: hoop height in feet (default 10); raise: {at, to} moves it; person: false hides the figure; shot: in | miss (looping ball); label;
    ruler: false hides the height ruler; fans: true (basket only) draws spectators on the balcony, one reaching down to the basket."""
    x0, x1, top, floor, u = 60, 1020, 460, 1300, 53  # u = px per foot
    old = sc.get("kind", "basket") == "basket"
    d.rectangle((x0, top, x1, floor), fill=(92, 58, 44) if old else (44, 52, 78))
    if old:
        for k, y in enumerate(range(top, floor - 60, 44)):
            d.line([(x0, y), (x1, y)], fill=(76, 46, 35), width=4)
            for x in range(x0 + (k % 2) * 50, x1, 100): d.line([(x, y), (x, min(y + 44, floor))], fill=(76, 46, 35), width=4)
    d.rectangle((x0, floor - 60, x1, floor), fill=WOOD2)
    base = floor - 30; ft = sc.get("ft", 10)
    if sc.get("raise"):
        r = sc["raise"]; ft = lerp(ft, r["to"], ease((t - r.get("at", 0.4) * dur) / 1.2))
    hy = base - ft * u; hx = 540; ink = (30, 18, 12)
    fans = old and sc.get("fans")
    if fans:  # spectators behind the balcony rail (drawn before the balusters)
        for k, (fx, sk, sh) in enumerate([(hx - 330, (236, 196, 160), (60, 90, 150)), (hx - 190, (150, 100, 70), (150, 60, 50)),
                                          (hx + 200, (220, 176, 140), (70, 120, 80)), (hx + 340, (110, 72, 50), (120, 100, 60))]):
            bob = 6 * math.sin(t * 3 + k)
            rr(d, (fx - 50, hy - 70 + bob, fx + 50, hy + 10), 26, fill=sh)
            d.ellipse((fx - 38, hy - 150 + bob, fx + 38, hy - 74 + bob), fill=sk, outline=(30, 18, 12), width=4)
    if old:  # balcony: lower rail at hoop height, balusters, top rail
        for x in range(x0 + 20, x1, 60): d.rectangle((x, hy - 170, x + 14, hy), fill=(150, 104, 66))
        d.rectangle((x0, hy - 190, x1, hy - 160), fill=(176, 124, 80), outline=ink, width=3)
        d.rectangle((x0, hy - 14, x1, hy + 26), fill=(176, 124, 80), outline=ink, width=3)
        d.polygon([(hx - 82, hy), (hx + 82, hy), (hx + 58, hy + 120), (hx - 58, hy + 120)], fill=(222, 178, 104), outline=ink)
        for k in range(1, 5):
            y = hy + k * 24; w = 82 - 24 * (k * 24 / 120); d.line([(hx - w, y), (hx + w, y)], fill=(160, 116, 58), width=5)
        for k in range(-3, 4): d.line([(hx + k * 24, hy), (hx + k * 17, hy + 120)], fill=(160, 116, 58), width=4)
        d.ellipse((hx - 86, hy - 18, hx + 86, hy + 18), fill=(120, 80, 40), outline=ink, width=6)
        if fans:  # the fan next to the basket leans over the rail and swats at the ball above the basket
            reach = 0.5 + 0.5 * math.sin(t * 4)
            sx, sy = hx - 190, hy - 50; ex, ey = lerp(hx - 150, hx - 40, reach), lerp(hy - 60, hy - 110, reach)
            d.line([(sx, sy), (ex, ey)], fill=(150, 100, 70), width=26)
            d.ellipse((ex - 22, ey - 22, ex + 22, ey + 22), fill=(150, 100, 70), outline=ink, width=3)
            ball(d, hx + 10, hy - 150 + 30 * reach, 40, "brown", t * 90)
    else:
        d.rectangle((hx - 10, hy + 30, hx + 10, base), fill=(96, 106, 140))
        rr(d, (hx - 168, hy - 168, hx + 168, hy + 28), 12, fill=(232, 236, 246), outline=ink, width=6)
        d.rectangle((hx - 56, hy - 98, hx + 56, hy - 14), outline=(220, 60, 50), width=7)
        for k in range(-3, 4): d.line([(hx + k * 22, hy + 8), (hx + k * 13, hy + 92)], fill=WHITE, width=4)
        for k in (1, 2, 3): d.line([(hx - 66 + k * 9, hy + 8 + k * 26), (hx + 66 - k * 9, hy + 8 + k * 26)], fill=WHITE, width=4)
        d.ellipse((hx - 72, hy - 12, hx + 72, hy + 16), outline=(240, 90, 40), width=10)
    if sc.get("person", True):
        pf = sc.get("personFt", 6.5) / 6.5  # personFt: the figure's real height in feet (daily run 2026-12-28)
        pc1 = tuple(sc["personColors"][0]) if sc.get("personColors") else ((236, 232, 220) if old else (70, 120, 220))
        pc2 = tuple(sc["personColors"][1]) if sc.get("personColors") else ((90, 90, 90) if old else WHITE)
        player_back(d, 250, base - 345 * pf, 0.45 * pf, "", sc.get("number", ""), pc1, pc2, sc.get("skin", "light" if old else "medium"))
    if sc.get("shot"):
        miss = sc["shot"] == "miss"; q = (t % 1.5) / 1.5
        if q < 0.68: k = q / 0.68; bx, by = lerp(300, hx - (64 if miss else 0), k), lerp(base - 330, hy - 20, k) - 170 * math.sin(math.pi * k) * (1 if ft < 11 else 0.7)
        else: k = (q - 0.68) / 0.32; bx, by = hx - (64 + 110 * k if miss else 0), hy - 20 + 230 * k * k
        ball(d, bx, max(by, top + 46), 42, "brown" if old else "orange", -t * 240)
    if sc.get("ruler", True):
        rx = 800; g = COLORS["yellow"]  # ruler
        d.line([(rx, hy), (rx, base)], fill=g, width=10)
        for y in (hy, base): d.line([(rx - 34, y), (rx + 34, y)], fill=g, width=10)
        d.line([(hx + 96, hy), (rx - 44, hy)], fill=g, width=4)
        txt = f"{ft * 0.3048:.2f}".replace(".", ",") + " m"; my = (hy + base) / 2
        rr(d, (rx - 170, my - 70, rx + 170, my + 70), 30, fill=BG, outline=g, width=6)
        ctext(d, (rx, my), txt, font("Inter-Black.otf", 84), g)
    d.rectangle((x0, top, x1, floor), outline=(245, 235, 220), width=8)
    if sc.get("label"):
        ctext(d, (W / 2, 1375), sc["label"], fit_font(d, sc["label"], "Inter-ExtraBold.otf", 56, 960), col(sc.get("labelColor"), "orange"))


# ---------------------------------------------------------------- closing question (night studio 2026-12-23)
def question_parts(sc):
    """(ask, options) of a closing-question scene. `options`: [str | {label, note, color}] or, for the older
    `title` form, the "?"-separated parts of `big` ("KAREEM? SHAQ? HAKEEM?"). ask: `ask`, else the first sentence
    of `show` when it is a question, else `sub`."""
    opts = sc.get("options")
    if not opts:
        parts = [p.strip() for p in str(sc.get("big", "")).split("?") if p.strip()]
        opts = parts if len(parts) >= 2 else []
    opts = [o if isinstance(o, dict) else {"label": str(o)} for o in opts][:3]
    ask = sc.get("ask")
    if not ask:
        first = str(sc.get("show", sc.get("say", ""))).split("?")[0].strip()
        if first and "?" in str(sc.get("show", "")) and not any(o["label"].lower() in first.lower() for o in opts):
            ask = first + "?"
    if not ask and sc.get("sub"):
        ask = sc["sub"][0].upper() + sc["sub"][1:] + ("" if sc["sub"].endswith("?") else "?")
    return ask or "", opts

def is_question(sc):
    if sc.get("type") == "question": return True
    return sc.get("type") in ("title", "big") and len(question_parts(sc)[1]) >= 2 and str(sc.get("big", "")).count("?") >= 2

def _norm(w): return tr_upper(w).strip(",.?:!\"'").replace("'", "")

def speech_bubble(d, cx, cy, s, c):
    rr(d, (cx - 46 * s, cy - 34 * s, cx + 46 * s, cy + 26 * s), int(20 * s), fill=c)
    d.polygon([(cx - 20 * s, cy + 22 * s), (cx - 30 * s, cy + 48 * s), (cx + 2 * s, cy + 24 * s)], fill=c)
    for k in (-1, 0, 1):
        d.ellipse((cx + k * 24 * s - 7 * s, cy - 4 * s - 7 * s, cx + k * 24 * s + 7 * s, cy - 4 * s + 7 * s), fill=BG)

def scene_question(d, sc, t, dur):
    """2-3 answer cards filling the band; the card whose name is being spoken lights up (from the caption timing),
    then a 'YORUMLARA YAZ' line pulses. Every card is on screen by ~0.3 s."""
    ask, opts = question_parts(sc)
    n = max(1, len(opts))
    if "_qchunks" not in sc:
        sc["_qchunks"] = caption_chunks(sc.get("show", sc.get("say", "")), dur)
    spoken = " ".join(" ".join(w for w in ws) for a, b, ws in sc["_qchunks"] if a <= t < b)
    spoken_n = {_norm(w) for w in spoken.split()}
    y = BAND_TOP + 10
    if ask:
        f, ls = wrap_text(d, ask, "Inter-Black.otf", 84, 960, 2, 56)
        y = draw_block(d, W / 2, y, f, ls, WHITE, 1.1)
    foot = 110
    top = y + 34; bot = BAND_BOT - foot
    gap = 30; ch = min(300, (bot - top - gap * (n - 1)) / n)
    top += max(0, (bot - top) - (ch * n + gap * (n - 1))) / 2
    palette = ("orange", "blue", "yellow")
    for i, o in enumerate(opts):
        at = 0.12 * i
        if t < at: continue
        a = enter(t, at)
        c = col(o.get("color") or palette[i % 3])
        words = {_norm(w) for w in o["label"].split()}
        others = set().union(*[{_norm(w) for w in q["label"].split()} for j, q in enumerate(opts) if j != i]) if n > 1 else set()
        words = (words - others) or words  # "3 saniye / 8 saniye": only the number picks the card
        live = bool(words & spoken_n)
        yy = top + i * (ch + gap) + (1 - a) * 40
        x0, x1 = 60 + (1 - a) * 40, 1020
        if live:
            rr(d, (x0 - 8, yy - 8, x1 + 8, yy + ch + 8), 44, fill=c)
            fill_in, ink, badge_bg, badge_ink = dim_c(c, 0.30), WHITE, BG, c
        else:
            fill_in, ink, badge_bg, badge_ink = (34, 24, 20), WHITE, c, BG
        rr(d, (x0, yy, x1, yy + ch), 40, fill=fill_in, outline=c, width=6)
        bs = min(150, ch - 50)
        bx = x0 + 40
        rr(d, (bx, yy + ch / 2 - bs / 2, bx + bs, yy + ch / 2 + bs / 2), 30, fill=badge_bg)
        ctext(d, (bx + bs / 2, yy + ch / 2), "ABC"[i], font("Inter-Black.otf", int(bs * 0.62)), badge_ink)
        tx = bx + bs + 40; tw = 920 - tx  # text stays left of the Shorts buttons (x <= 940)
        lab = o["label"]  # as written: tr_upper would turn English names into "BİRD"
        note = o.get("note")
        fl, ll = wrap_text(d, lab, "Inter-Black.otf", min(120, ch * 0.5 if note else ch * 0.6), tw, 1, 52)
        fn, nl = wrap_text(d, note, "Inter-SemiBold.otf", 50, tw, 1, MIN_TXT) if note else (None, [])
        hh = block_h(fl, ll, 1.05) + (block_h(fn, nl, 1.1) if nl else 0)
        yt = draw_block(d, 0, yy + ch / 2 - hh / 2, fl, ll, ink, 1.05, "lm", tx)
        if nl: draw_block(d, 0, yt, fn, nl, (220, 210, 200), 1.1, "lm", tx)
    pul = 1 + 0.05 * math.sin(t * 6)
    fy = BAND_BOT - foot / 2 + 10
    f = font("Inter-Black.otf", int(64 * pul)); txt = "YORUMLARA YAZ"
    tw = d.textlength(txt, font=f); bx = W / 2 - (tw + 110) / 2
    speech_bubble(d, bx + 46, fy, 1.0 * pul, COLORS["yellow"])
    d.text((bx + 110, fy), txt, font=f, fill=COLORS["yellow"], anchor="lm")

SCENES = {"hoop": scene_hoop, "balls": scene_balls, "title": scene_title, "big": scene_title, "flow": scene_flow, "chain": scene_chain,
          "compare": scene_compare, "list": scene_list, "cta": scene_cta2, "terminal": scene_terminal, "court": scene_court, "stat": scene_stat, "player": scene_player, "question": scene_question}

# ---------------------------------------------------------------- captions
LIFT, CAP_Y, CAP_MAXW = 130, 1360, 900  # caption at ~71% height, away from the right-side buttons
_cap_d = ImageDraw.Draw(Image.new("RGB", (8, 8)))
def caption_chunks(text, dur):
    # shared chunker (pipeline/captions.py): keeps negations whole, no one-word leftovers, never below 64 px
    words = captions.chunk_words(text, lambda line, size: _cap_d.textlength(line, font=font("Inter-Black.otf", size)),
                                 CAP_MAXW, 64, tr_upper, "tr")
    return captions.timed(words, dur)

# Phonetic spellings used only in `say` so the Turkish voice pronounces English names. If one reaches a caption, the
# scene is missing its `show` (12-26-01 cta: "EN Bİ EY HİKÂYESİ"). Lower-case Turkish, punctuation stripped.
PHONETIC = {"en bi ey", "bi ey", "vilt", "çembırleyn", "çembırlen", "yokiç", "tandır", "nagıts", "leykırs", "cordın", "kobi",
            "flegrınt", "stefın", "köri", "maykıl", "buls", "şak", "şakil", "steyt", "şikago", "börd", "böörd", "pistıns",
            "niks", "goltending", "goltendinge", "hyustın", "milvoki", "baks", "vorriırs", "neysmit", "seltiks", "rasıl",
            "rassıl", "vaşington", "vembi", "rodmın", "ayverson", "alsindor", "mecik", "brayınt", "kevalırs", "kevıliırs",
            "ceyms", "kley", "tamsın", "uilyım", "lerri", "larri", "teytım", "detroyt", "yuta", "vallıs", "volıs", "valas",
            "didrik", "nikırbokır", "nikırbokırs", "yuing", "bransın", "corç", "maykın", "novitski", "mayami", "ueyd",
            "dankın", "hinkıl", "drammond", "sakrey", "vins", "karter", "kerri", "dürent", "dreymınd", "raşid", "aurbah",
            "grizlis", "morent", "minesota", "ayzaya", "antonyo", "anceles", "skayls", "mozis", "malon", "andırsın", "kari"}

def phonetic_hits(chunks):
    """Known phonetic spellings that ended up on screen (single words and the 2-3 word "EN Bİ EY")."""
    words = [w.lower().strip(",.?:!\"'()") for _, _, ws in chunks for w in ws]
    words = [w.replace("i̇", "i") for w in words]
    hits = []
    for n in (3, 2, 1):
        for i in range(len(words) - n + 1):
            g = " ".join(words[i:i + n])
            if g in PHONETIC and not any(g in h for h in hits): hits.append(g)
    return hits

def warn_phonetic(i, sc, chunks):
    hits = phonetic_hits(chunks)
    if hits:
        print(f"WARNING: phonetic spelling in the caption of scene {i} ({sc['type']}): {', '.join(h.upper() for h in hits)}"
              f" -- add a `show` with the real spelling", file=sys.stderr)
    return hits

def draw_caption(d, chunks, t, hl):
    for i, (a, b, words) in enumerate(chunks):
        if a <= t < b or (i == len(chunks) - 1 and t >= a):
            pop = ease((t - a) / 0.12)
            line = " ".join(tr_upper(w) for w in words)
            size = 84
            while d.textlength(line, font=font("Inter-Black.otf", size)) > CAP_MAXW: size -= 4
            f = font("Inter-Black.otf", size * (0.85 + 0.15 * pop))
            x = W / 2 - d.textlength(line, font=f) / 2
            for w in words:
                key = w.lower().strip(",.?:!\"'")
                c = COLORS["orange"] if key in hl else WHITE
                d.text((x, CAP_Y), tr_upper(w), font=f, fill=c, anchor="lm", stroke_width=10, stroke_fill=BG)
                x += d.textlength(tr_upper(w) + " ", font=f)
            return

# ---------------------------------------------------------------- frame + render
def frame(sc, t, dur, chunks, hl, talk=0.0):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    background(d, t)
    chip = sc.get("chip")
    if chip:
        f = fit_font(d, chip, "Inter-Bold.otf", 40, 680); cw = d.textlength(chip, font=f)
        cx = max(W/2, 250 + cw/2 + 40)
        rr(d, (cx - cw/2 - 40, 300, cx + cw/2 + 40, 380), 40, fill=(24, 36, 72), outline=COLORS["orange"], width=3)
        ctext(d, (cx, 340), chip, f, COLORS["orange"])
    (scene_question if is_question(sc) else SCENES[sc["type"]])(d, sc, t, dur)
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

VOICE_REF_TR = ROOT.parent / "nba" / "voice_ref_tr.wav"  # our own generated reference clip (male narrator timbre)

def tts(spec, outdir):
    import soundfile as sf
    if spec.get("lang", "tr") == "tr":
        # Chatterbox Multilingual (MIT licence, commercial use OK). Weights come from Hugging Face.
        # Cache per sentence (key: text + voice settings + optional "take"), so a re-render only re-voices the
        # scenes whose text changed. Set "take": 2, 3... on a scene to force a fresh take of the same text.
        import hashlib, shutil
        cache = Path(spec.get("_episode_dir", outdir)) / "tts_cache"; cache.mkdir(parents=True, exist_ok=True)
        ex, cfg = spec.get("exaggeration", 0.5), spec.get("cfgWeight", 0.5)
        m = None; durs = []
        for i, sc in enumerate(spec["scenes"]):
            key = hashlib.sha1(f"{sc['say']}|{ex}|{cfg}|{VOICE_REF_TR.name}|{sc.get('take', 1)}".encode()).hexdigest()[:16]
            hit = cache / f"{key}.wav"
            if not hit.exists():
                if m is None:
                    import torch
                    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
                    torch.set_num_threads(max(1, os.cpu_count() or 4))
                    m = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
                wav = m.generate(sc["say"], language_id="tr", audio_prompt_path=str(VOICE_REF_TR), exaggeration=ex, cfg_weight=cfg)
                smp = wav.squeeze(0).numpy()
                smp = np.concatenate([smp, np.zeros(int(m.sr * 0.25), dtype=smp.dtype)])
                sf.write(hit, smp, m.sr)
            shutil.copy(hit, outdir / f"vo_{i:02d}.wav")
            smp, sr = sf.read(hit); durs.append(len(smp) / sr)
        return durs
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
    if spec["scenes"]: spec["scenes"][0]["_first"] = True  # hook scene: everything on screen by ~0.5 s
    outdir = spec_path.parent; work = outdir / ".work"; work.mkdir(exist_ok=True)
    endcards.prepare(spec, spec_path)
    hl = {w.lower() for w in spec.get("highlight", [])}
    for sc in spec["scenes"]:
        if sc["type"] == "terminal" and sc.get("lab"):
            out = subprocess.run([sys.executable, str(ROOT / "lab.py"), *sc["lab"]], capture_output=True, text=True, timeout=60)
            sc["lines"] = [l for l in out.stdout.splitlines() if l.strip()]
            (outdir / f"lab_{sc['lab'][0]}.txt").write_text(out.stdout)
    for i, sc in enumerate(spec["scenes"]):  # cheap check before the slow voice step
        warn_phonetic(i, sc, caption_chunks(sc.get("show", sc["say"]), 10.0))
    try:  # repeated topic (night studio 2026-12-25): warns only, the run decides
        import check_dupes; check_dupes.warn(spec, spec_path.parent.name)
    except Exception as e: print("check_dupes skipped:", e)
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
