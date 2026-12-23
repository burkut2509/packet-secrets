"""QA: transcribe a rendered nba1o1 video with Whisper and compare with the script.
Usage: python3 nba/check_audio.py nba/episodes/<id>   -> prints word error rate; exit 1 if WER > 0.15"""
import sys, re, json, numpy as np, librosa
from faster_whisper import WhisperModel
ep = sys.argv[1].rstrip("/")
spec = json.load(open(f"{ep}/spec.json"))
ONES = ["", "bir", "iki", "üç", "dört", "beş", "altı", "yedi", "sekiz", "dokuz"]
TENS = ["", "on", "yirmi", "otuz", "kırk", "elli", "altmış", "yetmiş", "seksen", "doksan"]
def tr_num(n):
    """Turkish number words, e.g. 2880 -> 'iki bin sekiz yüz seksen' (Whisper writes digits, the script words)."""
    n = int(n)
    if n == 0: return "sıfır"
    out = []
    if n >= 1000:
        k = n // 1000; out.append("bin" if k == 1 else tr_num(k) + " bin"); n %= 1000
    if n >= 100:
        h = n // 100; out.append("yüz" if h == 1 else ONES[h] + " yüz"); n %= 100
    if n >= 10: out.append(TENS[n // 10]); n %= 10
    if n: out.append(ONES[n])
    return " ".join(out)
# Whisper sometimes writes Turkish basketball words in their English spelling; the voice is right, so map them back.
ASR_SPELLING = {"shoot": "şut", "shot": "şut", "rebound": "ribaund", "reboundunu": "ribaundunu", "ribound": "ribaund",
                "byrd": "bird"}  # "Börd" (Larry Bird) is voiced right; Whisper spells it Byrd
def norm(s):
    s = s.replace("İ", "i").replace("I", "ı").lower()
    s = re.sub(r"(\d+)[.,](\d{3})\b", r"\1\2", s)          # 4.000 -> 4000
    s = re.sub(r"\d+", lambda m: tr_num(m.group(0)), s)
    return [ASR_SPELLING.get(w, w) for w in re.sub(r"[^\wçğıöşü ]", " ", s).split()]
def wer(r, h):
    d = np.zeros((len(r) + 1, len(h) + 1), int); d[:, 0] = range(len(r) + 1); d[0, :] = range(len(h) + 1)
    for i in range(1, len(r) + 1):
        for j in range(1, len(h) + 1):
            d[i, j] = min(d[i - 1, j] + 1, d[i, j - 1] + 1, d[i - 1, j - 1] + (r[i - 1] != h[j - 1]))
    return d[-1, -1] / max(1, len(r))
y, _ = librosa.load(f"{ep}/video.mp4", sr=16000)
segs, _ = WhisperModel("medium", device="cpu", compute_type="int8").transcribe(y, language="tr", beam_size=5)
hyp = " ".join(s.text for s in segs); ref = " ".join(sc.get("show", sc["say"]) for sc in spec["scenes"])  # on-screen spelling = what ASR writes
w = wer(norm(ref), norm(hyp)); print(f"WER {w:.2f}\nASR: {hyp.strip()}")
sys.exit(1 if w > 0.15 else 0)
