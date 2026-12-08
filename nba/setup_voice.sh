#!/usr/bin/env bash
# Turkish voice for nba1o1 (Piper, voice "dfki"). Needs huggingface.co / hf.co allowed in Claude settings.
set -e
pip install -q --break-system-packages piper-tts 2>&1 | grep -vi warning || true
M="${PS_MODELS:-$HOME/ps-models}"; mkdir -p "$M"
B=https://huggingface.co/rhasspy/piper-voices/resolve/main/tr/tr_TR/dfki/medium
[ -s "$M/tr_TR-dfki-medium.onnx" ] || curl -sfL -o "$M/tr_TR-dfki-medium.onnx" "$B/tr_TR-dfki-medium.onnx"
[ -s "$M/tr_TR-dfki-medium.onnx.json" ] || curl -sfL -o "$M/tr_TR-dfki-medium.onnx.json" "$B/tr_TR-dfki-medium.onnx.json"
echo "turkish voice ok"
