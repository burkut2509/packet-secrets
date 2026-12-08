#!/usr/bin/env bash
# Turkish narrator for nba1o1: Chatterbox Multilingual (MIT). Needs huggingface.co + *.hf.co allowed in Claude settings.
# (The earlier Piper tr_TR-dfki voice is CC-BY-NC-SA = no commercial use, so it is NOT used.)
set -e
pip install -q --break-system-packages chatterbox-tts faster-whisper librosa 2>&1 | grep -vi -E "warning|dependency|camelot" || true
python3 -c "from chatterbox.mtl_tts import ChatterboxMultilingualTTS as M; M.from_pretrained(device='cpu')" >/dev/null 2>&1
echo "turkish voice ok"
