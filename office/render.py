"""Just One Tiny Fix - office-humor Shorts renderer.

Usage: python3 office/render.py [--preview] office/episodes/<id>/spec.json   (see office/SPEC.md)
"""
import json, math, os, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, SR = 1080, 1920, 30, 24000
MODELS = Path(os.environ.get("PS_MODELS", str(Path.home() / "ps-models")))
FD = "/usr/share/fonts/opentype/inter/"; MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
_fc = {}
def font(n, s):
    k = (n, int(s))
    if k not in _fc: _fc[k] = ImageFont.truetype(MONO if n == "mono" else FD + n, int(s))
    return _fc[k]
INK = (25, 25, 30); WHITE = (255, 255, 255); YEL = (255, 210, 60); RED = (230, 60, 60); GREEN = (110, 240, 140)
WALLS = {"desk": ((243, 232, 208), (234, 220, 190)), "talk": ((214, 232, 240), (200, 222, 233)), "meeting": ((236, 228, 244), (224, 214, 236))}
FLOOR, FLOOR2 = (196, 142, 92), (176, 124, 78)
def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, t): return a + (b - a) * t
def lc(c1, c2, t): return tuple(int(lerp(a, b, t)) for a, b in zip(c1, c2))
def orr(d, box, fill, r=14, w=8): d.rounded_rectangle(box, r, fill=fill, outline=INK, width=w)
def oel(d, box, fill, w=8): d.ellipse(box, fill=fill, outline=INK, width=w)

VOICES = {"dev": {"am_puck": 0.6, "am_liam": 0.4}, "boss": {"am_onyx": 0.7, "bm_george": 0.3},
          "coworker": {"af_bella": 0.6, "af_nova": 0.4}, "narrator": {"am_michael": 0.5, "am_eric": 0.5}}

# ------------------------------------------------------------------ characters
CHAR = {
    "dev": {"shirt": (250, 250, 252), "tie": (214, 64, 64), "hair": (70, 50, 40), "glasses": True, "badge": "DEV", "pants": (60, 70, 100)},
    "boss": {"shirt": (60, 66, 84), "tie": (240, 190, 60), "hair": (160, 160, 168), "glasses": False, "badge": None, "pants": (45, 48, 60), "bald": True},
    "coworker": {"shirt": (120, 190, 140), "tie": None, "hair": (150, 70, 40), "glasses": False, "badge": "OPS", "pants": (70, 60, 90), "ponytail": True},
}
SKIN = (255, 255, 255)

def arm(d, a, b, c, shirt):
    for p, q in ((a, b), (b, c)):
        d.line([p, q], fill=INK, width=36); d.line([p, q], fill=shirt, width=22)
    d.ellipse((b[0] - 18, b[1] - 18, b[0] + 18, b[1] + 18), fill=shirt)
    oel(d, (c[0] - 22, c[1] - 22, c[0] + 22, c[1] + 22), SKIN, 6)

def character(d, who, cx, hy, t, pose="idle", expr="neutral", talk=0.0, mess=0.0, seated=True, flip=False):
    c = CHAR[who]; s = -1 if flip else 1
    bob = math.sin(t * (18 if pose == "typing" else 3)) * (6 if pose == "typing" else 3)
    hy += bob
    if pose == "sleep": hy += 40
    if not seated:  # legs
        for lx in (-55, 55):
            d.line([(cx + lx, 1180), (cx + lx, 1440)], fill=INK, width=58); d.line([(cx + lx, 1180), (cx + lx, 1440)], fill=c["pants"], width=42)
            orr(d, (cx + lx - 45, 1430, cx + lx + 45, 1470), INK, r=16, w=4)
    orr(d, (cx - 150, hy + 120, cx + 150, 1200), c["shirt"], r=60)
    if c.get("tie"):
        d.polygon([(cx - 22, hy + 125), (cx + 22, hy + 125), (cx + 30, hy + 330), (cx, hy + 370), (cx - 30, hy + 330)], fill=c["tie"], outline=INK)
    if c.get("badge"):
        d.line([(cx - 70, hy + 125), (cx - 20, hy + 290)], fill=(60, 110, 200), width=8)
        d.line([(cx + 70, hy + 125), (cx + 20, hy + 290)], fill=(60, 110, 200), width=8)
        orr(d, (cx - 40, hy + 280, cx + 40, hy + 360), WHITE, r=8, w=6)
        d.text((cx, hy + 320), c["badge"], font=font("Inter-Black.otf", 26), fill=INK, anchor="mm")
    sh = c["shirt"]; L, R = (cx - 135, hy + 175), (cx + 135, hy + 175)
    wig = math.sin(t * 30) * 10
    if pose == "arms_up":
        for P, sg in ((L, -1), (R, 1)): arm(d, P, (P[0] + sg * 70, hy + 40), (P[0] + sg * 100, hy - 90), sh)
    elif pose == "facepalm":
        arm(d, L, (cx - 170, hy + 330), (cx - 175, 1150), sh); arm(d, R, (cx + 120, hy + 230), (cx + 30, hy + 20), sh)
    elif pose == "shrug":
        for P, sg in ((L, -1), (R, 1)): arm(d, P, (P[0] + sg * 60, hy + 300), (P[0] + sg * 150, hy + 200), sh)
    elif pose == "point":
        arm(d, L, (cx - 170, hy + 330), (cx - 160, hy + 450), sh); arm(d, R if not flip else L, (cx + s * 260, hy + 200), (cx + s * 360, hy + 150), sh)
    elif pose == "phone":
        arm(d, L, (cx - 170, hy + 330), (cx - 160, hy + 450), sh); arm(d, R, (cx + 150, hy + 300), (cx + 110, hy + 40), sh)
        orr(d, (cx + 85, hy - 40, cx + 135, hy + 70), (40, 40, 48), r=10, w=5)
    elif pose == "typing":
        arm(d, L, (cx - 175, hy + 330), (cx - 175, 1150 - wig), sh); arm(d, R, (cx + 175, hy + 330), (cx + 205, 1150 + wig), sh)
    elif pose == "sleep":
        arm(d, L, (cx - 175, hy + 330), (cx - 60, 1150), sh); arm(d, R, (cx + 175, hy + 330), (cx + 60, 1150), sh)
    else:  # idle / talk
        g = math.sin(t * 6) * 15 * talk
        arm(d, L, (cx - 175, hy + 330), (cx - 165, hy + 450 + g), sh); arm(d, R, (cx + 175, hy + 330), (cx + 165, hy + 450 - g), sh)
    # head
    if c.get("ponytail"):
        oel(d, (cx - s * 150 - 50, hy - 40, cx - s * 150 + 40, hy + 120), c["hair"], 7)
    oel(d, (cx - 125, hy - 125, cx + 125, hy + 125), SKIN, 9)
    if c.get("bald"):
        for sg in (-1, 1):  # grey side hair above the ears
            d.ellipse((cx + sg * 118 - 26, hy - 40, cx + sg * 118 + 26, hy + 40), fill=c["hair"], outline=INK, width=6)
        d.arc((cx - 70, hy - 105, cx - 10, hy - 55), 200, 290, fill=(220, 220, 230), width=8)  # head shine
    else:
        hair = [(cx - 110, hy - 60), (cx - 80, hy - 120), (cx - 20, hy - 140), (cx + 50, hy - 130), (cx + 105, hy - 75)]
        pts = []
        for i, (x, y) in enumerate(hair):
            pts.append((x, y)); pts.append((x + 25, y - 25 - mess * (40 + 25 * (i % 2))))
        d.polygon([(cx - 115, hy - 40)] + pts + [(cx + 115, hy - 40), (cx, hy - 95)], fill=c["hair"], outline=INK)
    shocked = expr in ("shocked", "panic")
    for sg in (-1, 1):
        ex = cx + sg * 52 + s * 6
        if c["glasses"]: d.ellipse((ex - 42, hy - 30, ex + 42, hy + 50), outline=INK, width=8)
        if pose == "sleep" or expr == "tired" and int(t * 2) % 4 == 0:
            d.line([(ex - 20, hy + 12), (ex + 20, hy + 12)], fill=INK, width=8)
        elif expr == "happy":
            d.arc((ex - 20, hy, ex + 20, hy + 30), 200, 340, fill=INK, width=8)
        else:
            r = 30 if shocked else 18
            if (t % 3.1) < 0.1 and not shocked: d.line([(ex - 14, hy + 10), (ex + 14, hy + 10)], fill=INK, width=7)
            else: d.ellipse((ex - r / 2, hy + 10 - r / 2, ex + r / 2, hy + 10 + r / 2), fill=INK)
        if expr == "angry": d.line([(ex - 30, hy - 45 - sg * 0), (ex + 30, hy - 30 + (-sg) * -10)], fill=INK, width=9)
        if expr == "tired" or mess > 0.5: d.line([(ex - 30, hy + 52), (ex + 30, hy + 46)], fill=(140, 120, 190), width=6)
    if who == "boss": d.arc((cx - 60, hy + 40, cx + 60, hy + 90), 200, 340, fill=(120, 120, 128), width=14)  # moustache-free beard line
    mo = 10 + 40 * talk
    if pose == "sleep":
        d.ellipse((cx - 14, hy + 80, cx + 14, hy + 100), fill=INK)
        for i in range(3):
            zz = (t * 1.2 + i * 0.33) % 1
            d.text((cx + 120 + zz * 80, hy - 60 - zz * 160), "z", font=font("Inter-Black.otf", 50 + i * 12), fill=(80, 80, 140), anchor="mm")
    elif shocked: d.ellipse((cx - 26, hy + 70, cx + 26, hy + 100 + mo), fill=INK)
    elif expr == "happy": d.chord((cx - 50, hy + 40, cx + 50, hy + 110 + mo * 0.3), 0, 180, fill=INK)
    elif expr in ("sad", "angry"): d.arc((cx - 40, hy + 80, cx + 40, hy + 130), 200, 340, fill=INK, width=8) if talk < 0.2 else d.ellipse((cx - 26, hy + 80, cx + 26, hy + 80 + mo), fill=INK)
    else: d.ellipse((cx - 30, hy + 80 - mo / 4, cx + 30, hy + 80 + mo / 2), fill=INK)
    if expr == "sad" and int(t * 2) % 2: d.ellipse((cx + 70, hy + 40, cx + 86, hy + 64), fill=(120, 180, 255))

# ------------------------------------------------------------------ sets
def sky_color(sky, k):
    D, S, N = (150, 205, 245), (255, 150, 80), (22, 28, 60)
    seq = {"day": [D, D], "sunset": [S, S], "night": [N, N], "day>night": [D, S, N], "day>sunset": [D, S], "night>day": [N, S, D]}[sky]
    if len(seq) == 2: return lc(seq[0], seq[1], k)
    return lc(seq[0], seq[1], k * 2) if k < 0.5 else lc(seq[1], seq[2], (k - 0.5) * 2)

def room(d, b, k, setname):
    w1, w2 = WALLS[setname]
    d.rectangle((0, 0, W, 1320), fill=w1)
    for x in range(0, W, 90): d.rectangle((x, 0, x + 45, 1320), fill=w2)
    d.rectangle((0, 1320, W, H), fill=FLOOR)
    for y in range(1320, H, 90):
        d.line([(0, y), (W, y)], fill=FLOOR2, width=5)
        for x in range((y // 90 % 2) * 120, W, 240): d.line([(x, y), (x, y + 90)], fill=FLOOR2, width=5)
    if b.get("sky") and setname != "meeting":
        sky = sky_color(b["sky"], k)
        orr(d, (90, 420, 470, 860), sky, r=6, w=10)
        d.line([(280, 420), (280, 860)], fill=INK, width=10); d.line([(90, 640), (470, 640)], fill=INK, width=10)
        dark = sum(sky) < 300
        if dark:
            oel(d, (150, 470, 230, 550), (245, 245, 255), 6)
            for sx, sy in ((360, 500), (420, 580), (320, 700)): d.ellipse((sx - 5, sy - 5, sx + 5, sy + 5), fill=WHITE)
        else:
            sy = 500 if sky[0] < 200 else 760
            oel(d, (300, sy - 40, 380, sy + 40), (255, 220, 90), 6)
    if b.get("clock"):
        cx0, cy0 = (720, 440) if setname == "meeting" else (620, 450)
        a, z = (b["clock"] + [b["clock"][0]])[:2] if isinstance(b["clock"], list) else (b["clock"], b["clock"])
        m0, m1 = (int(x[:2]) * 60 + int(x[3:]) for x in (a, z))
        m = int(lerp(m0, m1, k))
        cw = 320 if setname == "meeting" else 360
        orr(d, (cx0, cy0, cx0 + cw, cy0 + 150), (40, 40, 48), r=20, w=10)
        d.text((cx0 + cw / 2, cy0 + 75), f"{m // 60:02d}:{m % 60:02d}", font=font("mono", 80), fill=(255, 90, 90), anchor="mm")
        if b.get("day"): d.text((cx0 + cw / 2, cy0 + 190), b["day"].upper(), font=font("Inter-Black.otf", 40), fill=INK, anchor="mm")
    if setname == "meeting":
        bx1 = 680 if b.get("clock") else 940
        orr(d, (60 if b.get("clock") else 140, 400, bx1, 760), WHITE, r=10, w=10)
        bxc = (60 + bx1) / 2 if b.get("clock") else 540
        for i, ln in enumerate(b.get("board", [])[:4]):
            f = font("Inter-ExtraBold.otf", 52)
            while d.textlength(ln, font=f) > (bx1 - 100) and f.size > 26: f = font("Inter-ExtraBold.otf", f.size - 4)
            d.text((bxc, 470 + i * 80), ln, font=f, fill=(40, 70, 160) if i else RED, anchor="mm")

def desk(d, b, t, k):
    orr(d, (80, 1180, 1000, 1240), (150, 98, 58), r=10)
    d.rectangle((120, 1240, 150, 1500), fill=INK); d.rectangle((930, 1240, 960, 1500), fill=INK)
    cof = b.get("coffee", 0)
    n = int(lerp(cof[0], cof[1], k) + 0.5) if isinstance(cof, list) else cof
    for i in range(n):
        cx, cy = 150 + (i % 3) * 70, 1180 - (i // 3) * 95
        orr(d, (cx - 28, cy - 80, cx + 28, cy), WHITE, r=8, w=6); d.rectangle((cx - 22, cy - 55, cx + 22, cy - 35), fill=(150, 90, 50))

def laptop(d, b, t, x0=650, y0=900, x1=990, y1=1150):
    lp = b.get("laptop", {"mode": "code"})
    col = {"dark": (30, 34, 46), "red": RED if int(t * 4) % 2 else (150, 20, 20), "green": (20, 90, 50), "blue": (40, 80, 170)}[lp.get("color", "dark")]
    orr(d, (x0, y0, x1, y1), col, r=16, w=9)
    d.polygon([(x0 - 30, y1), (x1 + 30, y1), (x1 + 10, y1 + 30), (x0 - 10, y1 + 30)], fill=(170, 175, 185), outline=INK)
    if lp.get("mode") == "code":
        for i in range(6):
            w = 60 + ((i * 37 + int(t * 12)) % 180)
            d.rounded_rectangle((x0 + 30, y0 + 30 + i * 34, x0 + 30 + w, y0 + 48 + i * 34), 6, fill=[(90, 200, 255), (255, 170, 80), (130, 230, 150)][i % 3])
    elif lp.get("mode") == "progress":
        d.text(((x0 + x1) / 2, y0 + 80), lp.get("text", "LOADING"), font=font("Inter-Black.otf", 40), fill=WHITE, anchor="mm")
        p = (t * 0.6) % 1
        d.rounded_rectangle((x0 + 40, y0 + 140, x0 + 40 + (x1 - x0 - 80) * p, y0 + 180), 10, fill=GREEN)
    else:
        txt = lp.get("text", "")
        f = font("Inter-Black.otf", 46)
        while max(d.textlength(l, font=f) for l in txt.split("\n")) > (x1 - x0 - 40) and f.size > 20: f = font("Inter-Black.otf", f.size - 4)
        d.text(((x0 + x1) / 2, (y0 + y1) / 2), txt, font=f, fill=WHITE, anchor="mm", align="center")

def caption(d, cap, t):
    words, hl = cap.get("words", []), cap.get("hl")
    if not words: return
    size = 92
    gapw = lambda fo: fo.getlength(" ") + 0.3 * fo.size  # extra ~0.3 em so word chips never touch
    while sum(d.textlength(w, font=font("Inter-Black.otf", size)) + gapw(font("Inter-Black.otf", size)) for w in words) > 1000 and size > 40: size -= 4
    pop = ease(t / 0.15)
    f = font("Inter-Black.otf", size * (0.85 + 0.15 * pop))
    g = gapw(f); tw = sum(d.textlength(w, font=f) + g for w in words) - g; x = W / 2 - tw / 2; y = 230
    for i, w in enumerate(words):
        ww = d.textlength(w, font=f)
        if i == hl: d.rounded_rectangle((x - 14, y - f.size * 0.68, x + ww + 14, y + f.size * 0.56), 22, fill=YEL, outline=INK, width=7)
        d.text((x, y), w, font=f, fill=INK if i == hl else WHITE, anchor="lm", stroke_width=0 if i == hl else 10, stroke_fill=INK)
        x += ww + g

def plant(d, x, y, t, dead=False):
    """Potted office plant standing on (x, y); dead = brown, drooping."""
    col, dk = ((168, 128, 70), (110, 80, 45)) if dead else ((92, 184, 100), (50, 120, 66))
    sway = math.sin(t * 1.6) * (1 if dead else 5)
    for ang, ln in ((-62, 150), (62, 150), (-32, 215), (32, 215), (0, 245)):
        a = math.radians(ang * (1.5 if dead else 1)); ln = ln * (0.75 if dead else 1)
        bx, by = x, y - 120
        tx = bx + math.sin(a) * ln * 0.62 + sway + (14 if dead and ang == 0 else 0); ty = by - math.cos(a) * ln
        nx, ny = math.cos(a) * 24, math.sin(a) * 24
        mx, my = (bx + tx) / 2, (by + ty) / 2
        pts = [(bx, by), (mx - nx, my - ny), (tx, ty), (mx + nx, my + ny)]
        d.polygon(pts, fill=col); d.line(pts + [pts[0], pts[1]], fill=INK, width=7, joint="curve")
        d.line([(bx, by), (tx, ty)], fill=dk, width=5)
    d.polygon([(x - 62, y - 125), (x + 62, y - 125), (x + 44, y), (x - 44, y)], fill=(206, 104, 66))
    d.line([(x - 62, y - 125), (x - 44, y), (x + 44, y), (x + 62, y - 125)], fill=INK, width=8, joint="curve")
    orr(d, (x - 72, y - 150, x + 72, y - 112), (222, 124, 82), r=8, w=8)

def draw(beat, t, dur, talks, mess_base):
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    k = ease(t / max(0.1, dur * 0.9))
    setname = beat.get("set", "desk")
    room(d, beat, k, setname)
    mess = lerp(*(beat.get("mess", [mess_base, mess_base]) if isinstance(beat.get("mess"), list) else (beat.get("mess", mess_base),) * 2), k)
    cast = beat.get("cast", {"dev": {}})
    if setname == "desk":
        dv = cast.get("dev", {}); visitors = [w for w in cast if w != "dev"]
        dx = 330 if visitors else 470
        character(d, "dev", dx, 780, t, dv.get("pose", "typing"), dv.get("expr", "neutral"), talks.get("dev", 0), mess, True)
        desk(d, beat, t, k)
        laptop(d, beat, t, *((500, 960, 740, 1150) if visitors else (650, 900, 990, 1150)))
        for who in visitors[:1]:  # one visitor stands at the right
            cfg = cast[who]
            character(d, who, 900, 740, t, cfg.get("pose", "idle"), cfg.get("expr", "neutral"), talks.get(who, 0), 0, False, flip=True)
    elif setname == "talk":
        xs = {0: 290, 1: 790}
        for i, (who, cfg) in enumerate(list(cast.items())[:2]):
            character(d, who, xs[i], 720, t, cfg.get("pose", "idle"), cfg.get("expr", "neutral"), talks.get(who, 0), mess if who == "dev" else 0, False, flip=(i == 1))
        if beat.get("plant"): plant(d, 540, 1500, t, beat["plant"] == "dead")
    else:  # meeting
        xs = [180, 540, 900] if len(cast) == 3 else ([300, 780] if len(cast) == 2 else [540])
        for x, (who, cfg) in zip(xs, cast.items()):
            character(d, who, x, 930, t, cfg.get("pose", "idle"), cfg.get("expr", "neutral"), talks.get(who, 0), mess if who == "dev" else 0, True)
        orr(d, (40, 1240, 1040, 1330), (120, 80, 50), r=12)
    caption(d, beat.get("caption", {}), t)
    if beat.get("flash") and int(t * 4) % 2: d.rectangle((0, 0, W, H), outline=RED, width=24)
    return im

# ------------------------------------------------------------------ audio
def sfx_track(beats, starts, total):
    n = int(total * SR) + SR; out = np.zeros(n, np.float32); rng = np.random.default_rng(7); tt = np.arange(n) / SR
    for b, st in zip(beats, starts):
        dur = b["_dur"]
        for name in b.get("sfx", []):
            if name == "typing":
                for c in np.arange(st + 0.1, st + dur - 0.1, 0.09):
                    i = int(c * SR); m = int(0.012 * SR); out[i:i + m] += rng.standard_normal(m).astype(np.float32) * np.exp(-np.linspace(0, 6, m)).astype(np.float32) * 0.16
            elif name == "ding":
                m = (tt >= st + 0.1) & (tt < st + 0.7); out[m] += (0.25 * np.sin(2 * np.pi * 1046 * (tt[m] - st - 0.1)) * np.exp(-6 * (tt[m] - st - 0.1))).astype(np.float32)
            elif name == "alarm":
                for x in np.arange(st, st + dur, 0.5):
                    m = (tt >= x) & (tt < x + 0.22); out[m] += (0.14 * np.sign(np.sin(2 * np.pi * 740 * (tt[m] - x)))).astype(np.float32)
            elif name == "whoosh":
                m = (tt > st) & (tt < st + 0.5); out[m] += (0.12 * rng.standard_normal(m.sum()) * np.sin(np.pi * (tt[m] - st) / 0.5)).astype(np.float32)
            elif name == "phone":
                for x in np.arange(st, st + dur, 1.2):
                    m = (tt >= x) & (tt < x + 0.6); out[m] += (0.12 * np.sin(2 * np.pi * 480 * tt[m]) * (np.sin(2 * np.pi * 20 * tt[m]) > 0)).astype(np.float32)
            elif name == "pop":
                m = (tt >= st) & (tt < st + 0.12); out[m] += (0.3 * np.sin(2 * np.pi * lerp(900, 300, 1) * (tt[m] - st)) * np.exp(-25 * (tt[m] - st))).astype(np.float32)
            elif name == "sad":
                for j, f in enumerate((392, 370, 349, 330)):
                    x = st + 0.1 + j * 0.35; m = (tt >= x) & (tt < x + 0.33); out[m] += (0.12 * np.sign(np.sin(2 * np.pi * f * (tt[m] - x)))).astype(np.float32)
    return out[: int(total * SR)]

def render(spec_path, preview=False):
    from kokoro_onnx import Kokoro
    spec_path = Path(spec_path); spec = json.loads(spec_path.read_text()); out = spec_path.parent
    kk = Kokoro(str(MODELS / "kokoro.onnx"), str(MODELS / "voices.bin"))
    vs = {w: sum(kk.get_voice_style(n) * x for n, x in m.items()).astype(np.float32) for w, m in VOICES.items()}
    beats = spec["beats"]
    for b in beats:  # synthesize lines, set durations
        b["_audio"] = []
        tcur = b.get("lineStart", 0.3)
        for ln in b.get("lines", []):
            a, _ = kk.create(ln["text"], voice=vs[ln.get("who", "dev")], speed=ln.get("speed", 1.1), lang="en-us")
            b["_audio"].append((ln.get("who", "dev"), tcur, a)); tcur += len(a) / SR + 0.25
        b["_dur"] = max(b.get("dur", 1.5), tcur + 0.2)
    starts = list(np.cumsum([0] + [b["_dur"] for b in beats[:-1]])); total = sum(b["_dur"] for b in beats)
    voice = np.zeros(int(total * SR) + SR, np.float32); per_who = {}
    for b, st in zip(beats, starts):
        for who, t0, a in b["_audio"]:
            i = int((st + t0) * SR); voice[i:i + len(a)] += a
            per_who.setdefault(who, np.zeros_like(voice))[i:i + len(a)] += a
    voice = voice[: int(total * SR)]
    hop = SR // FPS; nfr = int(total * FPS)
    env = {w: np.clip(np.array([np.sqrt(np.mean(v[j * hop:(j + 1) * hop] ** 2)) for j in range(nfr)]) / (np.abs(v).max() * 0.35 + 1e-6), 0, 1) for w, v in per_who.items()}
    if preview:
        sheet = Image.new("RGB", (270 * len(beats), 480))
        for i, (b, st) in enumerate(zip(beats, starts)):
            sheet.paste(draw(b, b["_dur"] * 0.7, b["_dur"], {}, 0).resize((270, 480)), (270 * i, 0))
        sheet.save(out / "preview.png"); print("preview", round(total, 1)); return
    mix = np.clip(voice + sfx_track(beats, starts, total) * 1.0, -1, 1)
    sf.write(out / "audio.wav", mix, SR)
    tmp = out / "video.tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", str(out / "audio.wav"), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", str(tmp)], stdin=subprocess.PIPE)
    bi = 0
    for j in range(nfr):
        tg = j / FPS
        while bi + 1 < len(beats) and tg >= starts[bi + 1]: bi += 1
        talks = {w: float(e[j]) for w, e in env.items()}
        p.stdin.write(draw(beats[bi], tg - starts[bi], beats[bi]["_dur"], talks, 0).tobytes())
    p.stdin.close()
    if p.wait() == 0:
        os.replace(tmp, out / "video.mp4"); os.remove(out / "audio.wav"); print("video", out / "video.mp4", round(total, 1), "s")

if __name__ == "__main__":
    a = sys.argv[1:]; render(a[-1], "--preview" in a)
