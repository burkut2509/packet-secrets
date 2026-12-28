import torch, json, os, sys, gc, soundfile as sf
torch.set_num_threads(2); _l = torch.load
torch.load = lambda *a, **k: _l(*a, **{**k, "map_location": "cpu"})
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
ep = sys.argv[1]; sp = json.load(open(f"{ep}/sp.json"))
redo = json.load(open(f"{ep}/redo.json")) if os.path.exists(f"{ep}/redo.json") else {}
todo = [(int(k), v) for k, v in redo.items()] if redo else [(i, 7) for i in range(len(sp))]
m = C.from_pretrained(device="cpu"); N = 0
for i, seed in todo:
    p = f"{ep}/wav/{i:03d}.wav"
    if os.path.exists(p) and not redo: continue
    N += 1
    if N > 20: sys.exit(3)
    for a in range(4):
        torch.manual_seed(seed + a)
        with torch.inference_mode(): w = m.generate(sp[i], language_id="tr", exaggeration=.5, cfg_weight=.5)
        r = w.shape[-1] / m.sr / max(1, len(sp[i]))
        if .038 < r < .12: break
    sf.write(f"{ep}/wav/tmp.wav", w.squeeze().numpy(), m.sr); os.replace(f"{ep}/wav/tmp.wav", p); gc.collect()
    print(i, round(w.shape[-1] / m.sr, 1), flush=True)
if redo: os.remove(f"{ep}/redo.json")
print("DONE", flush=True)
