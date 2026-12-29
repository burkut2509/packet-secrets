"""Packet Secrets Short renderer.

Usage:  python3 pipeline/render.py episodes/<id>/spec.json
Output: episodes/<id>/video.mp4  (1080x1920, 30 fps, H.264 + AAC)

A spec is a JSON file: see pipeline/SPEC.md for the format.
"""
import json, math, os, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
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
    elif k == "camera":  # home security camera on a wall arm
        d.line([(cx + 20*s, cy + 10*s), (cx + 20*s, cy + 70*s)], fill=c, width=int(16*s))
        rr(d, (cx - 40*s, cy + 56*s, cx + 80*s, cy + 76*s), int(8*s), fill=c)
        rr(d, (cx - 120*s, cy - 70*s, cx + 110*s, cy + 20*s), int(24*s), fill=(16, 26, 52), outline=c, width=6)
        d.ellipse((cx - 104*s, cy - 60*s, cx - 34*s, cy + 10*s), fill=(4, 6, 14), outline=c, width=6)
        d.ellipse((cx - 80*s, cy - 36*s, cx - 58*s, cy - 14*s), fill=c)
        d.ellipse((cx + 66*s, cy - 34*s, cx + 84*s, cy - 16*s), fill=COLORS["pink"])
    elif k == "cable":  # undersea cable cross-section
        for r, cc in ((110, c), (80, DIM), (50, COLORS["orange"]), (20, WHITE)):
            d.ellipse((cx - r*s, cy - r*s, cx + r*s, cy + r*s), outline=cc, width=10)
    elif k == "earbuds":  # two true-wireless earbuds (round bud + stem)
        for dx in (-62, 62):
            x = cx + dx*s
            d.ellipse((x - 46*s, cy - 100*s, x + 46*s, cy - 8*s), fill=(16, 26, 52), outline=c, width=6)
            d.ellipse((x - 16*s, cy - 70*s, x + 16*s, cy - 38*s), fill=c)
            rr(d, (x - 16*s, cy - 20*s, x + 16*s, cy + 80*s), int(14*s), fill=(16, 26, 52), outline=c, width=6)
    elif k == "person":  # head + shoulders (a body in the radio path)
        d.ellipse((cx - 50*s, cy - 120*s, cx + 50*s, cy - 20*s), fill=(16, 26, 52), outline=c, width=6)
        d.pieslice((cx - 120*s, cy - 10*s, cx + 120*s, cy + 170*s), 180, 360, fill=(16, 26, 52), outline=c, width=6)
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
        ctext(d, (cx, cy + 135*s), n["label"].upper(), fit_font(d, n["label"].upper(), "Inter-Black.otf", 42*s, 400), WHITE)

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
    f = fit_font(d, spec["text"].upper(), "Inter-ExtraBold.otf", 80 * (0.8 + 0.2 * a), 980)
    ctext(d, (W/2, y), spec["text"].upper(), f, col(spec.get("color"), "green"))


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
        lab = str(nd["label"]).upper() if nd.get("label") else ""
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

def scene_journey(d, sc, t, dur):
    """Packet journey: the packet travels hop by hop along a cable that snakes over the whole band (3-6 labelled stops).
    Every stop is on screen at t=0 (dim) and lights up when the packet arrives."""
    nodes = sc["nodes"][:6]; n = len(nodes); pk = sc.get("packet", {})
    XL, XR = 270, 740  # right stop + its label end at x <= 940: clear of the Shorts buttons
    s = {3: 0.95, 4: 0.80, 5: 0.66}.get(n, 0.56 if n > 3 else 0.95)
    top, bot = BAND_TOP + 120 * s, BAND_BOT - (80 * s + 120)
    ys = [top + i * (bot - top) / max(1, n - 1) for i in range(n)]
    xs = [XL if i % 2 == 0 else XR for i in range(n)]
    cy = [y - 20 * s for y in ys]  # cable height (visual middle of the icons)
    stop = pk.get("stop"); last = n - 1 if stop is None else max(1, min(int(stop), n - 1))
    # timetable: `from`..`to` covers all hops (and the way back with `back`), with a short pause at every stop
    legs = [(i, i + 1) for i in range(last)]
    if pk.get("back"): legs += [(i + 1, i) for i in reversed(range(last))]
    t0, t1 = pk.get("from", 0.08) * dur, pk.get("to", 0.85) * dur
    step = (t1 - t0) / len(legs); move = step * 0.72
    arrive = {0: -1.0}
    for k, (a, b) in enumerate(legs): arrive.setdefault(b, t0 + k * step + move)
    half = lambda i: {"phone": 64, "lock": 76, "laptop": 138, "switch": 154, "hacker": 114}.get(nodes[i].get("icon"), 130) * s  # icon half width
    seg = lambda i: ((xs[i], cy[i]), (xs[i + 1], cy[i]), (xs[i + 1], cy[i + 1]))  # sideways, then down
    labs = pk.get("labels") or [pk.get("label", "")]; fs = 46 if n < 5 else 40
    pill = lambda lab: d.textlength(lab, font=font("mono", fs)) / 2 + 26 if lab else 30  # half width
    def along(i, k, hw=0):  # point at 0..1 on cable i; with hw (packet half width) it rests beside / above the icons
        a, b, c = seg(i); l1 = abs(b[0] - a[0]); l2 = c[1] - b[1]
        q0 = min(l1 * 0.7, half(i) + hw + 6) if hw else 0; q1 = l1 + l2 - (112 * s if hw else 0); q = lerp(q0, q1, k)
        return (a[0] + (q if b[0] > a[0] else -q), a[1]) if q <= l1 else (b[0], b[1] + q - l1)
    def trail(i, k, c):
        a, b, _ = seg(i); e = along(i, k); pts = [a, b, e] if e[1] > a[1] + 0.5 else [a, e]
        d.line(pts, fill=c, width=14, joint="curve")
    pc = col(pk.get("color"), "orange")
    for i in range(n - 1): d.line(seg(i), fill=(52, 66, 108), width=14, joint="curve")
    cur = None
    for k, (a, b) in enumerate(legs):
        ts = t0 + k * step; hw = pill(pk.get("backLabel", labs[-1]) if k >= last else labs[min(k, len(labs) - 1)])
        if t < ts: break
        f = ease((t - ts) / move)
        if b > a: trail(a, f, pc)  # hidden under the packet
        cur = (along(a, f, hw) if b > a else along(b, 1 - f, hw), k, b)
    if cur is None: cur = (along(0, 0, pill(labs[0])), 0, 0)
    for i, nd in enumerate(nodes):
        on = t >= arrive.get(i, 1e9); blocked = stop is not None and i == last
        off = 0.72 if sc.get("_first") else 0.45  # scene 1: waiting stops must already read clearly
        c = col(nd.get("color"), "cyan"); c = c if on else tuple(int(lerp(BG[j], c[j], off)) for j in range(3))
        age = t - arrive.get(i, 1e9)
        if 0 <= age < 0.5 and i > 0:  # arrival pulse
            r = (95 + 110 * ease(age / 0.5)) * s; w = max(2, int(12 * (1 - age / 0.5)))
            d.ellipse((xs[i] - r, cy[i] - r, xs[i] + r, cy[i] + r), outline=c, width=w)
        d.rectangle((xs[i] - half(i) + 4, ys[i] - (24 if nd.get("icon") == "router" else 112) * s, xs[i] + half(i) - 4, ys[i] + 72 * s), fill=BG)  # cable ends at the icon
        icon(d, nd.get("icon"), xs[i], ys[i], c, s * (1.0 + 0.12 * max(0, 1 - abs(age - 0.12) / 0.2)))
        y = ys[i] + 84 * s; tc = WHITE if on else ((205, 213, 236) if sc.get("_first") else (150, 162, 196))
        if nd.get("label"):
            f, ls = wrap_text(d, nd["label"], "Inter-Black.otf", 56 if n < 5 else 50, 400, 1, 42)
            y = draw_block(d, xs[i], y, f, ls, tc, 1.08)
        if nd.get("note") and n < 6 and (not sc.get("reveal") or on):
            room = 2 if n <= 3 or (n == 4 and i >= 2) else 1  # a 2nd line would touch the next cable
            f, ls = wrap_text(d, nd["note"], "Inter-SemiBold.otf", 44, 400, room, 38 if room == 1 else MIN_TXT)
            draw_block(d, xs[i], y, f, ls, c if on or sc.get("_first") else (120, 134, 170), 1.08)
        if blocked and on:  # the packet is dropped here
            q = 46 * enter(t, arrive[i]); bx, by = xs[i] - 150 * s - 20, cy[i]
            d.ellipse((bx - q, by - q, bx + q, by + q), fill=COLORS["pink"])
            for e in (-1, 1): d.line([(bx - q * .45, by - e * q * .45), (bx + q * .45, by + e * q * .45)], fill=WHITE, width=12)
    (px, py), leg, dest = cur
    going_back = leg >= last; lost = stop is not None and not pk.get("back") and t >= arrive.get(last, 1e9)
    if not lost:
        lab = pk.get("backLabel", labs[-1]) if going_back else labs[min(leg, len(labs) - 1)]
        c = col(pk.get("backColor"), "green") if going_back else pc
        if lab:  # pill stays inside x 40..940
            f = font("mono", fs); hw = pill(lab); ph = fs - 5
            px = max(40 + hw, min(940 - hw, px))
            rr(d, (px - hw, py - ph, px + hw, py + ph), 22, fill=c, outline=BG, width=6); ctext(d, (px, py), lab, f, BG)
        else:
            r = 30 + 3 * math.sin(t * 9); d.ellipse((px - r, py - r, px + r, py + r), fill=c, outline=BG, width=6)

def dim_c(c, k=0.4):  # colour faded toward the background (k=1: full colour)
    return tuple(int(lerp(BG[j], c[j], k)) for j in range(3))
FIRST_ALL_BY = 0.25  # s; in a Short's first scene every card/row starts by then, so all is fully on screen by ~0.5 s

def reveal_at(sc, dur, i, n, default):
    """Start time (s) of card/row i: spec `delays` (fractions of the scene) or the default; capped in scene 1."""
    dl = sc.get("delays") or []
    at = (dl[i] if i < len(dl) else default) * dur
    if sc.get("_first"): at = min(at, FIRST_ALL_BY * i / max(1, n - 1))
    return max(0.0, at)

def scene_compare(d, sc, t, dur):
    """Two cards. `delays`: [left, right] start (fraction of the scene, default [0, 0.45]). A card that is not on yet is
    drawn as a dim outline with its head readable (body hidden), so the band is never half empty."""
    sides = (("left", 280, 0.0), ("right", 800, 0.45))
    hw, ch = 250, BAND_BOT - BAND_TOP - 60  # two cards fill the band (500 x ~910 px each)
    for k, (side, cx, default) in enumerate(sides):
        b = sc.get(side)
        if not b: continue
        at = reveal_at(sc, dur, k, 2, default)
        c = col(b.get("color"), "pink" if side == "left" else "green")
        if t < at:  # ghost: outline + head, lights up when spoken
            rr(d, (cx - hw, BAND_TOP, cx + hw, BAND_TOP + ch), 40, fill=(13, 19, 40), outline=dim_c(c, 0.45), width=5)
            fh, hl_ = wrap_text(d, str(b["head"]).upper(), "Inter-Black.otf", 88, 2 * hw - 50, 2, 48)
            draw_block(d, cx, BAND_TOP + 40, fh, hl_, dim_c(c, 0.55), 1.05)
            continue
        a = enter(t, at)
        top = BAND_TOP + (1 - a) * 60
        rr(d, (cx - hw, top, cx + hw, top + ch), 40, fill=(16, 26, 52), outline=c, width=7)
        fh, hl_ = wrap_text(d, str(b["head"]).upper(), "Inter-Black.otf", 88, 2 * hw - 50, 2, 48)
        y = draw_block(d, cx, top + 40, fh, hl_, c, 1.05)
        mid = b.get("icon") or b.get("big")
        if b.get("icon"):
            icon(d, b["icon"], cx, y + 180, c, 0.95); y += 360
        if b.get("big") and not b.get("icon"): y = top + 300 + 160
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
    "accent": COLORS["cyan"], "button": COLORS["pink"], "btn_text": "SUBSCRIBE", "btn_size": 70, "handle": "@packetsecrets",
    "panel": (16, 26, 52), "check": COLORS["green"], "next_label": "COMING UP", "recap_label": "REMEMBER THIS", "big": 1.45})

SCENES = {"title": scene_title, "big": scene_title, "flow": scene_flow, "chain": scene_chain,
          "compare": scene_compare, "list": scene_list, "journey": scene_journey, "cta": scene_cta2, "terminal": scene_terminal}

# ---------------------------------------------------------------- captions
LIFT, CAP_Y, CAP_MAXW = 130, 1360, 900  # caption at ~71% height, away from the right-side buttons
_cap_d = ImageDraw.Draw(Image.new("RGB", (8, 8)))
def caption_chunks(text, dur):
    # shared chunker (pipeline/captions.py): keeps negations whole, no one-word leftovers, never below 64 px
    words = captions.chunk_words(text, lambda line, size: _cap_d.textlength(line, font=font("Inter-Black.otf", size)),
                                 CAP_MAXW, 64, str.upper, "en")
    return captions.timed(words, dur)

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
    if spec["scenes"]: spec["scenes"][0]["_first"] = True  # hook scene: everything on screen by ~0.5 s
    outdir = spec_path.parent; work = outdir / ".work"; work.mkdir(exist_ok=True)
    endcards.prepare(spec, spec_path)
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
