#!/usr/bin/env python3
"""Long-form (16:9, 8-12 min) video builder for Packet Secrets labs and nba1o1 "Efsaneler".

Usage:  python3 longform/engine/build.py <episode_dir> <step> [ids...]
Steps:  tts | qa | prev | film | thumb   (engine v2, script.json has "engine": 2; film = timing + render + music + mux)
        v1 only: frames | asm | all
Episode dir holds script.json:
  {"channel": "packet"|"nba", "title": "...", "thumb": {"kicker","title","sub"},
   "segments": [{"say": "spoken text", "show": "caption (optional)", "card": {"k": ...}}]}
A segment whose card is {"k":"chapter","n":1,"title":"..."} starts a chapter (YouTube chapters are written from them).
Card kinds: title, chapter, big, stats, bullets, term, topo, compare, timeline, player (see page.html).
"""
import json, os, re, subprocess, sys, shutil
from pathlib import Path
import numpy as np, soundfile as sf

ENG = Path(__file__).resolve().parent
MODELS = Path.home() / "ps-models"
FPS = 30
THEMES = {
 "packet": dict(tag="PACKET SECRETS · LAB", chword="PART", grid="grid", vars={
   "bg": "#0A1020", "fg": "#EAF2FF", "acc": "#22D3EE", "acc2": "#A3E635", "muted": "#8FA3BF",
   "panel": "#111A2E", "line": "#1E2A44", "hf": "Inter", "hw": "900", "hls": "-0.02em"}),
 "nba": dict(tag="nba1o1 · EFSANELER", chword="BÖLÜM", grid="court", vars={
   "bg": "#17110D", "fg": "#FFFFFF", "acc": "#F0641E", "acc2": "#FFB37A", "muted": "#C9B8AA",
   "panel": "#241A14", "line": "#3A2D24", "hf": "Anton", "hw": "400", "hls": "0.01em"}),
}

def load(ep):
    S = json.loads((ep / "script.json").read_text())
    return S, S["segments"]

def plan(S, segs):
    """Card dicts for the page: theme, chapter label, progress, caption."""
    th = THEMES[S["channel"]]; nch = sum(1 for s in segs if s["card"]["k"] == "chapter")
    out = []; chap = ""; ich = -1
    for s in segs:
        c = s["card"]
        if c["k"] == "chapter": chap = c["title"].replace("<br>", " "); ich += 1
        cap = s.get("show", s["say"])
        for w in s.get("bold", []): cap = cap.replace(w, f"<b>{w}</b>")
        out.append(dict(theme=th, card=c, chap=chap, cap=cap, nch=nch, ich=max(ich, 0), right=S.get("right", "")))
    return out

# ------------------------------------------------------------------ TTS
VOICE_BLENDS = {"packet": {"am_onyx": 0.5, "am_fenrir": 0.35, "am_michael": 0.15}}

def tts_en(ep, segs, speed=1.0):
    from kokoro_onnx import Kokoro
    k = Kokoro(str(MODELS / "kokoro.onnx"), str(MODELS / "voices.bin"))
    v = sum(k.get_voice_style(n) * w for n, w in VOICE_BLENDS["packet"].items()).astype(np.float32)
    (ep / "wav").mkdir(exist_ok=True)
    for i, s in enumerate(segs):
        p = ep / "wav" / f"{i:03d}.wav"
        if p.exists(): continue
        a, sr = k.create(s["say"], voice=v, speed=speed, lang="en-us")
        sf.write(ep / "wav" / "raw.wav", a, sr)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(ep / "wav" / "raw.wav"), "-af",
                        f"asetrate={int(sr*0.95)},aresample=24000,atempo={1/0.95:.5f}", "-ar", "24000", str(p)], check=True)
        print(i, flush=True)

def tts_tr(ep, segs):
    """Chatterbox Turkish in fresh processes of ~20 clips (it leaks memory on CPU)."""
    sys.path.insert(0, str(ENG)); from tr_norm import spoken
    (ep / "wav").mkdir(exist_ok=True)
    json.dump([spoken(s["say"]) for s in segs], open(ep / "sp.json", "w"), ensure_ascii=False, indent=0)
    while True:
        r = subprocess.run([sys.executable, str(ENG / "tts_tr_worker.py"), str(ep)])
        if r.returncode == 0: break
        if r.returncode != 3: raise SystemExit(f"tts worker failed {r.returncode}")

# ------------------------------------------------------------------ QA (Turkish)
def qa(ep, segs, ids=None):
    sys.path.insert(0, str(ENG)); from tr_norm import flat
    import difflib, librosa
    from faster_whisper import WhisperModel
    m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=2)
    sp = json.load(open(ep / "sp.json")); R = json.load(open(ep / "qa.json")) if (ep / "qa.json").exists() else {}
    ids = ids or [i for i in range(len(segs)) if str(i) not in R]
    for i in ids:
        a, _ = librosa.load(ep / "wav" / f"{i:03d}.wav", sr=16000)
        W = [w for s in m.transcribe(a, language="tr", beam_size=3, word_timestamps=True, condition_on_previous_text=False)[0] for w in s.words]
        h = "".join(w.word for w in W)
        R[str(i)] = [round(difflib.SequenceMatcher(None, flat(sp[i]), flat(h), autojunk=False).ratio(), 2),
                     round(len(a) / 16000 / max(1, len(sp[i])) * 100, 1), h]
        json.dump(R, open(ep / "qa.json", "w"), ensure_ascii=False)
    bad = {k: v for k, v in R.items() if v[0] < 0.9 or v[1] > 10.5}
    print("QA bad", len(bad), {k: v[:2] for k, v in bad.items()})
    return bad

# ------------------------------------------------------------------ frames
def page(p):
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    g = b.new_page(viewport=dict(width=1920, height=1080)); g.goto("file://" + str(ENG / "page.html")); g.evaluate("document.fonts.ready")
    return b, g

def nframes(c): return 36 if c["card"]["k"] in ("term", "topo") else 22

def frames(ep, cards, ids=None):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b, g = page(p)
        for i in (ids or range(len(cards))):
            d = ep / "fr" / f"{i:03d}"; n = nframes(cards[i])
            if not ids and d.exists() and len(os.listdir(d)) == n: continue
            d.mkdir(parents=True, exist_ok=True)
            for k in range(n):
                t = (k + 1) / n * 1.4 if k < n - 1 else 9
                g.evaluate("([c,t])=>draw(c,t)", [cards[i], t]); g.screenshot(path=str(d / f"{k:02d}.jpg"), type="jpeg", quality=92)
        b.close()

def prev(ep, cards, ids, v2=False):
    """Final-state stills + overflow check of every card."""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b, g = page(p); over = []
        for i, c in enumerate(cards):
            g.evaluate("([c])=>draw2(c,3.2,5)" if v2 else "([c])=>draw(c,9)", [c])
            if v2 and c["card"]["k"] == "term" and g.evaluate("window.TFS") < 25: over.append((i, "term font < 25px: shorten or wrap lines"))
            if v2 and c["card"]["k"] == "term":  # engine wrap must never cut a word or number across rows (2027-01-01)
                for w in (g.evaluate("window.TWRAP") or []):
                    for q in w["b"]:
                        if w["l"][q - 1].isalnum() and w["l"][q].isalnum(): over.append((i, "term mid-word wrap: " + w["l"][max(0, q - 12):q] + " | " + w["l"][q:q + 12]))
                    if w["cut"]: print("note: card", i, "shows a trimmed token (…):", w["l"][:60])
            o = g.evaluate("""()=>{const r=[];const m=document.querySelector('#mid');if(m){const M=m.getBoundingClientRect();
              for(const e of m.querySelectorAll('*')){const q=e.getBoundingClientRect();if(q.right>M.right+4||q.bottom>M.bottom+4){r.push(e.className||e.tagName);break}}
              const s=document.querySelector('#cap span').getBoundingClientRect();if(s.height>150)r.push('cap'+Math.round(s.height))}
              for(const e of document.querySelectorAll('.term')){if(e.scrollWidth>e.clientWidth+2||e.scrollHeight>e.clientHeight+2)r.push('term')}return r}""")
            if o: over.append((i, o))
            if i in ids: g.screenshot(path=str(ep / f"p{i:03d}.jpg"), type="jpeg", quality=85)
        b.close(); print("OVERFLOW", over); return over

# ------------------------------------------------------------------ assembly
def voice(ep, S, segs):
    import librosa
    SR = 24000; au = []; T = []; t = 0; lst = []
    (ep / "mp").mkdir(exist_ok=True)
    for i, s in enumerate(segs):
        a, sr = sf.read(ep / "wav" / f"{i:03d}.wav", dtype="float32")
        if a.ndim > 1: a = a.mean(1)
        if sr != SR: a = librosa.resample(a, orig_sr=sr, target_sr=SR)
        _, ix = librosa.effects.trim(a, top_db=38, frame_length=1024, hop_length=256)
        a = a[max(0, ix[0] - int(.05 * SR)):ix[1] + int(.08 * SR)].copy()
        if S.get("squeeze"):  # cap pauses inside a sentence
            iv = librosa.effects.split(a, top_db=35, frame_length=1024, hop_length=256); mg = int(S["squeeze"] * SR); parts = []
            for j, (b, e) in enumerate(iv):
                parts.append(a[b:e])
                if j + 1 < len(iv): g = a[e:iv[j + 1][0]]; parts.append(g[:mg // 2] if len(g) <= mg else np.concatenate([g[:mg // 2], g[-(mg - mg // 2):]]))
            a = np.concatenate([a[:iv[0][0]]] + parts + [a[iv[-1][1]:]])
        if S.get("tempo", 1) != 1:
            import tempfile
            with tempfile.TemporaryDirectory() as td:
                sf.write(td + "/i.wav", a, SR); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", td + "/i.wav", "-af", f"atempo={S['tempo']}", td + "/o.wav"], check=True)
                a, _ = sf.read(td + "/o.wav", dtype="float32")
        r = np.sqrt(np.mean(a[np.abs(a) > .01] ** 2)) if np.any(np.abs(a) > .01) else 1; a *= .1 / r; a = np.tanh(a * 1.1) / 1.1
        n = int(.02 * SR); a[:n] *= np.linspace(0, 1, n); a[-2 * n:] *= np.linspace(1, 0, 2 * n)
        k = s["card"]["k"]; pre, post = {"chapter": (.5, .8), "title": (.4, .9)}.get(k, tuple(S.get("gap", (.15, .35))))
        if S.get("gap") and k == "chapter": pre, post = .3, .55
        if s.get("hold"): post += s["hold"]
        if i == len(segs) - 1: post = 2.5
        f = round((pre + len(a) / SR + post) * FPS); buf = np.zeros(round(f * SR / FPS), dtype="float32"); p = int(pre * SR)
        buf[p:p + len(a)] = a[:len(buf) - p]; au.append(buf); T.append(dict(i=i, t=t / FPS, f=f, k=k)); t += f
        lst.append(f"file 'mp/{i:03d}.mp4'")
    sf.write(ep / "voice.wav", np.concatenate(au), SR); (ep / "list.txt").write_text("\n".join(lst))
    json.dump(T, open(ep / "time.json", "w")); return T, t

def chapters(ep, S, segs, T, t):
    ch = []
    for x, s in zip(T, segs):
        if s["card"]["k"] in ("chapter",) or x["i"] == 0:
            ts = 0 if x["i"] == 0 else int(x["t"]); title = S["title"] if x["i"] == 0 else s["card"]["title"].replace("<br>", " ")
            if x["i"] == 0: title = S.get("intro_chapter", "Intro")
            ch.append(f"{ts//60}:{ts%60:02d} {title}")
    (ep / "chapters.txt").write_text("\n".join(ch) + "\n"); json.dump(T, open(ep / "time.json", "w"))
    print("DURATION", round(t / FPS / 60, 2), "min"); print("\n".join(ch))

def asm(ep, S, segs, cards):
    T, t = voice(ep, S, segs)
    for x in T:
        o = ep / "mp" / f"{x['i']:03d}.mp4"
        if o.exists():
            c = subprocess.check_output(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries",
                                         "stream=nb_read_packets", "-of", "csv=p=0", str(o)]).decode().strip().strip(",")
            if int(c) == x["f"]: continue
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", str(ep / "fr" / f"{x['i']:03d}" / "%02d.jpg"), "-vf",
                        "scale=in_range=pc:out_range=tv,format=yuv420p,tpad=stop_mode=clone:stop_duration=600", "-frames:v", str(x["f"]),
                        "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-g", "60", str(ep / "mp" / "tmp.mp4")], check=True)
        os.replace(ep / "mp" / "tmp.mp4", o)
    subprocess.run(f"ffmpeg -v error -y -f concat -i list.txt -i voice.wav -map 0:v -map 1:a -c:v copy "
                   f"-af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 -c:a aac -b:a 192k -movflags +faststart video.tmp.mp4",
                   shell=True, check=True, cwd=ep)
    os.replace(ep / "video.tmp.mp4", ep / "video.mp4")
    chapters(ep, S, segs, T, t)

# ------------------------------------------------------------------ engine v2
def film(ep, S, segs, cards, ids=None):
    """Continuous 30 fps render straight into one mp4 per card (2 workers), then music, effects and mux. Resumable."""
    import hashlib
    T, t = voice(ep, S, segs); eng = (ENG / "scenes.js").read_bytes() + (ENG / "page.html").read_bytes()
    json.dump([hashlib.md5(json.dumps([c, x["f"]], sort_keys=True).encode() + eng).hexdigest() for c, x in zip(cards, T)], open(ep / "hash.json", "w"))
    P = [subprocess.Popen([sys.executable, str(ENG / "build.py"), str(ep), "_work", str(w), "2"]) for w in range(2)]
    if any([p.wait() for p in P]): raise SystemExit("render worker failed")
    (ep / "list.txt").write_text("\n".join(f"file 'mp/{x['i']:03d}.mp4'" for x in T))
    from music import bed
    mix(ep, S, cards, T, bed)
    chapters(ep, S, segs, T, t)

def work(ep, cards, w, n):
    from playwright.sync_api import sync_playwright
    T = json.load(open(ep / "time.json")); H = json.load(open(ep / "hash.json")); (ep / "mp").mkdir(exist_ok=True)
    with sync_playwright() as p:
        b, g = page(p)
        for x in T:
            i = x["i"]; o = ep / "mp" / f"{i:03d}.mp4"; m = ep / "mp" / f"{i:03d}.md5"
            if i % n != w or (o.exists() and m.exists() and m.read_text() == H[i]): continue
            tmp = ep / "mp" / f"tmp{w}.mp4"; D = x["f"] / FPS
            q = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", "30", "-i", "-", "-vf",
                                  "scale=in_range=pc:out_range=tv,format=yuv420p", "-c:v", "libx264", "-crf", "21", "-preset", "faster", "-g", "60", str(tmp)], stdin=subprocess.PIPE)
            for k in range(x["f"]):
                g.evaluate("([c,s,D])=>draw2(c,s,D)", [cards[i], k / FPS, D]); q.stdin.write(g.screenshot(type="jpeg", quality=92))
            q.stdin.close()
            if q.wait(): raise SystemExit("ffmpeg failed")
            os.replace(tmp, o); m.write_text(H[i]); print("card", i, flush=True)
        b.close()

def mix(ep, S, cards, T, bed):
    v, sr = sf.read(ep / "voice.wav", dtype="float32")
    m = bed(S["channel"], len(v), sr, [(x["t"], x["f"] / FPS, c["card"]) for x, c in zip(T, cards)], S.get("seed", 1)) if S.get("music", True) else 0
    sf.write(ep / "mix.wav", v + m, sr)
    subprocess.run("ffmpeg -v error -y -f concat -i list.txt -i mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=9 "
                   "-ar 48000 -c:a aac -b:a 192k -movflags +faststart video.tmp.mp4", shell=True, check=True, cwd=ep)
    os.replace(ep / "video.tmp.mp4", ep / "video.mp4")

VISUAL = {"shot","dunk","dribble","cheer","walk","bench","duel","bat","trophies","bars","route","clock","roster","seq","pkt","topo","term","player","title"}
def variety(cards):
    """Fail loudly when an episode drifts back to a slideshow of words."""
    k = [c["card"]["k"] for c in cards]; pic = [x in VISUAL or bool(c["card"].get("art") or c["card"].get("player")) for x, c in zip(k, cards)]
    n = sum(pic) / len(k); bad = [i for i in range(len(k) - 2) if k[i] == k[i+1] == k[i+2] and k[i] not in ("bullets", "timeline", "term")]
    plain = [i for i in range(len(k) - 1) if not pic[i] and not pic[i+1]]
    print(f"VARIETY pictures {n:.0%} (need 75%+), same kind 3x in a row at {bad}, two plain text cards in a row at {plain}")

def thumb(ep, S):
    from playwright.sync_api import sync_playwright
    th = THEMES[S["channel"]]; T = S["thumb"]; v = th["vars"]
    html = f"""<html><body style="margin:0;width:1280px;height:720px;background:{v['bg']};font-family:Inter;overflow:hidden;position:relative">
    <div style="position:absolute;inset:0;background:linear-gradient(110deg,{v['acc']} 0 46%,transparent 46%)"></div>
    <div style="position:absolute;left:60px;top:60px;width:600px;color:{v['bg']}">
     <div style="font-size:40px;font-weight:900;letter-spacing:.06em">{T['kicker']}</div>
     <div style="font-family:{v['hf']};font-weight:{v['hw']};font-size:{T.get('size',104)}px;line-height:1.02;margin-top:18px">{T['title']}</div></div>
    <div style="position:absolute;right:56px;top:0;bottom:0;width:560px;display:flex;align-items:center;justify-content:center;color:{v['fg']};
      font-family:{T.get('rfont','DejaVu Sans Mono')};font-size:{T.get('rsize',46)}px;font-weight:800;line-height:1.35;text-align:left;white-space:pre">{T['right']}</div>
    <div style="position:absolute;left:60px;bottom:48px;color:{v['bg']};font-size:34px;font-weight:800">{T.get('sub','')}</div></body></html>"""
    (ep / "thumb.html").write_text(html)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"]); g = b.new_page(viewport=dict(width=1280, height=720))
        g.goto("file://" + str(ep / "thumb.html")); g.evaluate("document.fonts.ready"); g.screenshot(path=str(ep / "thumbnail.jpg"), type="jpeg", quality=92); b.close()

def thumb2(ep, S):
    """v2 thumbnail: huge short text (<= 4 words) + one drawn figure or art. thumb = {kicker, title, sub, size, player, pose, art, bg}"""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b, g = page(p); T = S["thumb"]
        g.evaluate("""([th,T])=>{for(const k in th.vars)document.body.style.setProperty('--'+k,th.vars[k]);const nba=th.grid=='court';setBg(T.bg||(nba?'arena':'tech'),0,5,th);
          const f=T.player?svgW(`<circle cx="1440" cy="560" r="470" fill="var(--acc)"/>`+fig(POSE[T.pose||'stand'],{x:1440,y:T.y||650,s:T.s||2.05,back:['stand','cheer'].includes(T.pose||'stand'),...T.player})):T.art?`<svg viewBox="0 0 1920 1080" style="position:absolute;inset:0"><circle cx="1440" cy="540" r="440" fill="var(--acc)" opacity=".16"/></svg>`+artS({...(typeof T.art=='string'?{k:T.art}:T.art),X:1440,Y:540,s:1.75},3):'';
          document.getElementById('root').innerHTML=f+`<div style="position:absolute;left:80px;top:0;bottom:0;width:1050px;display:flex;flex-direction:column;justify-content:center;text-shadow:0 8px 30px #000"><div style="font-size:64px;font-weight:900;color:var(--acc);letter-spacing:.04em;margin-bottom:34px">${T.kicker||''}</div><div class="H" style="font-size:${T.size||230}px;line-height:1.12">${T.title}</div>${T.sub?`<div style="align-self:flex-start;margin-top:26px;padding:12px 30px;border-radius:16px;background:var(--acc);color:var(--bg);font-size:66px;font-weight:900;text-shadow:none">${T.sub}</div>`:''}</div>`}""", [THEMES[S["channel"]], T])
        g.screenshot(path=str(ep / "t.png")); b.close()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(ep / "t.png"), "-vf", "scale=1280:720:flags=lanczos", "-q:v", "2", str(ep / "thumbnail.jpg")], check=True); (ep / "t.png").unlink()

if __name__ == "__main__":
    ep = Path(sys.argv[1]).resolve(); step = sys.argv[2]; ids = list(map(int, sys.argv[3:]))
    S, segs = load(ep); cards = plan(S, segs)
    if step in ("tts", "all"): (tts_tr(ep, segs) if S["channel"] == "nba" else tts_en(ep, segs, S.get("speed", 1.0)))
    if step == "qa": qa(ep, segs, ids or None)
    if step == "prev": prev(ep, cards, ids, S.get("engine") == 2); variety(cards) if S.get("engine") == 2 else None
    if step == "film": film(ep, S, segs, cards)
    if step == "_work": work(ep, cards, *ids)
    if step == "mix": from_music = __import__("music"); mix(ep, S, cards, json.load(open(ep / "time.json")), from_music.bed)
    if step in ("frames", "all"): frames(ep, cards, ids or None)
    if step in ("asm", "all"): asm(ep, S, segs, cards)
    if step in ("thumb", "all"): (thumb2 if S.get("engine") == 2 else thumb)(ep, S)
