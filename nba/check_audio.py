"""QA: transcribe a rendered nba1o1 video with Whisper and compare with the script.
Usage: python3 nba/check_audio.py nba/episodes/<id>   -> prints word error rate; exit 1 if WER > 0.15"""
import sys, re, json, numpy as np, librosa
from faster_whisper import WhisperModel
ep = sys.argv[1].rstrip("/")
spec = json.load(open(f"{ep}/spec.json"))
NUM = {"0": "sıfır", "1": "bir", "2": "iki", "3": "üç", "4": "dört", "5": "beş", "6": "altı", "7": "yedi", "8": "sekiz", "9": "dokuz", "10": "on", "24": "yirmi dört", "14": "on dört"}
def norm(s):
    s = s.replace("İ", "i").replace("I", "ı").lower()
    s = re.sub(r"\d+", lambda m: NUM.get(m.group(0), m.group(0)), s)
    return re.sub(r"[^\wçğıöşü ]", " ", s).split()
def wer(r, h):
    d = np.zeros((len(r) + 1, len(h) + 1), int); d[:, 0] = range(len(r) + 1); d[0, :] = range(len(h) + 1)
    for i in range(1, len(r) + 1):
        for j in range(1, len(h) + 1):
            d[i, j] = min(d[i - 1, j] + 1, d[i, j - 1] + 1, d[i - 1, j - 1] + (r[i - 1] != h[j - 1]))
    return d[-1, -1] / max(1, len(r))
y, _ = librosa.load(f"{ep}/video.mp4", sr=16000)
segs, _ = WhisperModel("medium", device="cpu", compute_type="int8").transcribe(y, language="tr", beam_size=5)
hyp = " ".join(s.text for s in segs); ref = " ".join(sc["say"] for sc in spec["scenes"])
w = wer(norm(ref), norm(hyp)); print(f"WER {w:.2f}\nASR: {hyp.strip()}")
sys.exit(1 if w > 0.15 else 0)
