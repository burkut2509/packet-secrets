"""End cards shared by pipeline/render.py (Packet Secrets) and nba/render.py (nba1o1). Original drawings only.

cta scene field `layout` (see pipeline/SPEC.md):
  classic  mascot on top, button in the middle (the old card)
  side     button on top, big mascot bottom-left pointing at it; `bubble`: short text in its speech bubble (optional)
  teaser   card with the topic of an upcoming Short; `next`: text (required)
  recap    "remember this" card with 1-3 check-marked lines; `recap`: [text, ...] (required)
Without `layout`, Short -02 of a day gets `side`, every other Short `classic`.
All coordinates are pre-lift (the renderer moves the picture up 130 px); text stays at x <= 940 below y = 900.
"""
import json, math, re, sys
from pathlib import Path

LAYOUTS = ("classic", "side", "teaser", "recap")
NEEDS = {"teaser": "next", "recap": "recap"}

def layout_of(spec, ep_id):
    sc = spec["scenes"][-1]
    if sc.get("type") != "cta": return None
    return sc.get("layout") or ("side" if re.fullmatch(r"\d{4}-\d\d-\d\d-02", ep_id) else "classic")

def prepare(spec, spec_path):
    """Resolve and check the end card before rendering. Missing text stops the render; a repeat only warns."""
    ep = Path(spec_path).resolve().parent; lay = layout_of(spec, ep.name)
    if lay is None: return
    sc = spec["scenes"][-1]
    if lay not in LAYOUTS: sys.exit(f"cta.layout '{lay}' unknown, use one of {', '.join(LAYOUTS)}")
    if lay in NEEDS and not sc.get(NEEDS[lay]): sys.exit(f"cta.layout '{lay}' needs the field '{NEEDS[lay]}'")
    sc["layout"] = lay
    if not re.match(r"\d{4}-\d\d-\d\d-", ep.name): return
    prev = sorted(p for p in ep.parent.glob("20??-??-??-*/spec.json") if p.parent.name < ep.name)
    if prev and layout_of(json.loads(prev[-1].read_text()), prev[-1].parent.name) == lay:
        print(f"WARNING: end card '{lay}' is the same as in the previous Short ({prev[-1].parent.name}); change cta.layout")

def make(R):
    """R: dict with the renderer's helpers and theme (W, BG, WHITE, accent, button, btn_text, btn_size, handle, labels...)."""
    W, BG, WHITE, font, rr, ctext = (R[k] for k in ("W", "BG", "WHITE", "font", "rr", "ctext"))
    wrap_text, block_h, draw_block, enter, mascot = (R[k] for k in ("wrap_text", "block_h", "draw_block", "enter", "mascot"))
    acc = R["accent"]
    def button(d, cx, cy, t, s=1.0):
        p = (1 + 0.06 * math.sin(t * 7)) * s; bw, bh = 560 * p, 160 * p
        rr(d, (cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2), int(80 * p), fill=R["button"])
        ctext(d, (cx, cy), R["btn_text"], font("Inter-Black.otf", int(R["btn_size"] * p)), WHITE)
    def handle(d, cx, cy): ctext(d, (cx, cy), R["handle"], font("mono", 46), acc)

    def classic(d, sc, t):
        mascot(d, W / 2, 720, 1.3 + 0.05 * math.sin(t * 5), t, 0)
        button(d, W / 2, 1010, t); handle(d, W / 2, 1170)

    def side(d, sc, t):
        button(d, W / 2, 560, t, 1.2); handle(d, W / 2, 725)
        a = enter(t); k = 1.0 if sc.get("bubble") else 1.2
        mx, my = (320, 1190) if sc.get("bubble") else (400, 1070); my += (1 - a) * 90
        # pointing arm, behind the body
        w = math.sin(t * 6) * 14; sh, hand = (mx + 120 * k, my - 60 * k), (mx + (250 + w) * k, my - (190 + w) * k)
        d.line([sh, hand], fill=acc, width=26)
        d.ellipse((hand[0] - 30, hand[1] - 30, hand[0] + 30, hand[1] + 30), fill=WHITE, outline=acc, width=8)
        mascot(d, mx, my, R["big"] * k, t, 0.5 + 0.5 * math.sin(t * 9) if t < 1.2 else 0)
        if sc.get("bubble"):
            x0, y0, x1, y1 = 130, 800, 1000, 960
            f, ls = wrap_text(d, sc["bubble"], "Inter-ExtraBold.otf", 60, 790, 2, 46)
            d.polygon([(230, y1 - 6), (310, y1 - 6), (250, y1 + 46)], fill=WHITE)
            rr(d, (x0, y0, x1, y1), 44, fill=WHITE)
            draw_block(d, (x0 + x1) / 2 - 15, (y0 + y1) / 2 - block_h(f, ls, 1.1) / 2, f, ls, BG, 1.1)

    def teaser(d, sc, t):
        a = enter(t); x0, y0, x1, y1 = 60, 590 + (1 - a) * 60, 1020, 1000 + (1 - a) * 60
        mascot(d, 800, y0 - 42, 0.85, t, 0)  # peeks over the card
        rr(d, (x0, y0, x1, y1), 44, fill=R["panel"], outline=acc, width=8)
        f = font("Inter-Black.otf", 46); lw = d.textlength(R["next_label"], font=f)
        rr(d, (x0 + 40, y0 - 42, x0 + 100 + lw, y0 + 42), 42, fill=acc)
        ctext(d, (x0 + 70 + lw / 2, y0), R["next_label"], f, BG)
        f, ls = wrap_text(d, sc["next"], "Inter-Black.otf", 96, 800, 3, 52)
        draw_block(d, W / 2, (y0 + y1) / 2 + 14 - block_h(f, ls, 1.14) / 2, f, ls, WHITE, 1.14)
        button(d, W / 2, 1150, t); handle(d, W / 2, 1300)

    def recap(d, sc, t):
        items = sc["recap"] if isinstance(sc["recap"], list) else [sc["recap"]]
        items = items[:3]; n = len(items); x0, y0, x1, y1 = 60, 450, 1020, 1070
        rr(d, (x0, y0, x1, y1), 44, fill=R["panel"], outline=acc, width=6)
        ctext(d, (W / 2, y0 + 72), R["recap_label"], font("Inter-Black.otf", 56), acc)
        top = y0 + 130; gap = (y1 - 25 - top) / n
        for i, it in enumerate(items):
            at = 0.18 * i; a = enter(t, at)
            if a <= 0: continue
            yc = top + gap * (i + 0.5); cx = x0 + 90; r = 40 * a
            d.ellipse((cx - r, yc - r, cx + r, yc + r), fill=R["check"])
            d.line([(cx - 18 * a, yc + 2), (cx - 4 * a, yc + 17 * a), (cx + 20 * a, yc - 15 * a)], fill=BG, width=9, joint="curve")
            f, ls = wrap_text(d, it, "Inter-ExtraBold.otf", 68 if n < 3 else 56, 940 - (x0 + 160), 2, 46)
            draw_block(d, 0, yc - block_h(f, ls, 1.12) / 2, f, ls, WHITE, 1.12, "lm", x0 + 160)
        button(d, 370, 1200, t, 0.95); handle(d, 370, 1335)
        mascot(d, 840, 1250, 0.9, t, 0)

    fns = {"classic": classic, "side": side, "teaser": teaser, "recap": recap}
    return lambda d, sc, t, dur: fns[sc.get("layout") or "classic"](d, sc, t)
