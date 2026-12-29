"""Original background bed + sound effects, synthesised here (no samples, no licences needed). Kept far under the voice."""
import numpy as np
N = lambda m: 440 * 2 ** ((m - 69) / 12)
PROG = {"nba": [[45,57,60,64,67],[41,53,57,60,64],[48,55,60,64,71],[43,55,59,62,69]], "packet": [[38,50,57,60,65],[46,53,58,62,69],[41,53,57,60,67],[43,55,58,62,69]]}
def _lp(x, sr, fc):
    n = len(x); X = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / sr); return np.fft.irfft(X / (1 + (f / fc) ** 4), n)
def _env(n, a, r):
    e = np.ones(n); a = min(a, n // 2); r = min(r, n // 2); e[:a] = np.linspace(0, 1, a) ** 1.5; e[-r:] = np.linspace(1, 0, r) ** 1.5; return e
def loop(ch, sr, seed):
    rg = np.random.default_rng(seed); bpm = 82 if ch == "nba" else 92; beat = 60 / bpm; bar = 4 * beat; L = int(16 * bar * sr); out = np.zeros(L + sr * 3)
    P = PROG[ch]; tr = [0, 2, -2, 3][seed % 4]
    def put(x, t): i = int(t * sr); out[i:i + len(x)] += x[:len(out) - i]
    for b in range(16):
        c = P[(b // 2) % 4]; n = int((bar + .7) * sr); t = np.arange(n) / sr; pad = np.zeros(n)
        for m in c[1:]:
            for dt in (-.12, .11): f = N(m + tr + dt * .5); pad += np.sin(2*np.pi*f*t) + .33*np.sin(4*np.pi*f*t) + .12*np.sin(6*np.pi*f*t)
        put(pad * _env(n, int(.6*sr), int(.8*sr)) * .035 * (1 + .15*np.sin(2*np.pi*.23*t)), b * bar)
        for q in ((0, 2.5) if ch == "nba" else (0, 1.5, 3)):  # soft bass
            k = int(1.3 * beat * sr); u = np.arange(k) / sr; put(np.sin(2*np.pi*N(c[0]+tr-0)*u) * np.exp(-u*2.2) * _env(k, 200, 2000) * .17, b*bar + q*beat)
        for q in range(8):  # gentle plucks
            if rg.random() < (.42 if ch == "nba" else .6):
                k = int(.9 * sr); u = np.arange(k) / sr; f = N(rg.choice(c[1:]) + tr + 12); put((np.sin(2*np.pi*f*u) + .25*np.sin(4*np.pi*f*u)) * np.exp(-u*5) * _env(k, 90, 900) * .035, b*bar + q*beat/2)
        if b >= 2:
            for q in ((0, 2) if ch == "nba" else (0, 1, 2, 3)):
                k = int(.32 * sr); u = np.arange(k) / sr; put(np.sin(2*np.pi*(48*u + 26*(1-np.exp(-u*26))/8)) * np.exp(-u*13) * (.23 if ch == "nba" else .14), b*bar + q*beat)
            for q in (1, 3) if ch == "nba" else (): k = int(.16*sr); x = rg.standard_normal(k); put((x - _lp(x, sr, 1800)) * np.exp(-np.arange(k)/sr*26) * .035, b*bar + q*beat)
            for q in range(8): k = int(.05*sr); x = rg.standard_normal(k); put((x - _lp(x, sr, 6000)) * np.exp(-np.arange(k)/sr*90) * (.016 if q % 2 else .009), b*bar + q*beat/2 + (.02 if q % 2 else 0))
    out[:len(out) - L] += out[L:]; o = _lp(out[:L], sr, 5200); return o / np.sqrt(np.mean(o ** 2))
def whoosh(sr, d=.75):
    n = int(d*sr); x = np.random.default_rng(3).standard_normal(n); lo, hi = _lp(x, sr, 500), _lp(x, sr, 3500); w = np.linspace(0, 1, n); return ((1-w)*lo*1.6 + w*hi*.8) * np.sin(np.pi*w**1.6) ** 2 * .16
def swish(sr):
    n = int(.34*sr); x = np.random.default_rng(5).standard_normal(n); return (_lp(x, sr, 5200) - _lp(x, sr, 1300)) * np.exp(-np.arange(n)/sr*11) * _env(n, 300, 1500) * .22
def boom(sr):
    u = np.arange(int(1.1*sr))/sr; return np.sin(2*np.pi*(44*u + 3.2*(1-np.exp(-u*14)))) * np.exp(-u*4.2) * .34
def tick(sr, f=1250): u = np.arange(int(.06*sr))/sr; return np.sin(2*np.pi*f*u) * np.exp(-u*75) * .10
def bed(ch, n, sr, cards, seed=1):
    l = loop(ch, sr, seed); m = np.tile(l, n // len(l) + 1)[:n] * .0115  # voice RMS ~.1 -> music ~ -19 dB
    g = np.ones(n); out = np.zeros(n + 3 * sr)
    def put(x, t): i = max(0, int(t*sr)); out[i:i+len(x)] += x[:max(0, len(out)-i)]
    for t, D, c in cards:
        k = c["k"]
        if k in ("title", "chapter"):
            put(whoosh(sr), t - .1); put(boom(sr), t + .12); a, b = int(t*sr), min(n, int((t+D)*sr)); g[a:b] = 1.7
        if k == "shot": rel = c.get("rel", max(.9, D*.38)); put(swish(sr) if not c.get("miss") else boom(sr)*.4, t + rel + 1.05)
        if k == "dunk": put(boom(sr)*.7, t + 1.68)
        if k == "bat": put(tick(sr, 700)*2.2, t + 1.45)
        if k == "trophies": put(tick(sr, 1760)*1.2, t + .55); put(tick(sr, 2217), t + .67)
        if k == "seq":
            on = c.get("on")
            for i, q in enumerate(c["msgs"][:on]):
                if on and i < on - 1: continue
                put(tick(sr, 420 if q.get("drop") else 1250), t + (.3 if on else .3 + i*max(.7, (D-1.6)/len(c["msgs"]))) + .8)
    w = int(.5*sr); g = np.convolve(np.pad(g, w, mode="edge"), np.ones(w)/w, "same")[w:-w]; m = m * g; f = min(n // 3, 3*sr); m[-f:] *= np.linspace(1, 0, f); m[:sr] *= np.linspace(0, 1, sr)
    return (m + out[:n]).astype(np.float32)
