#!/usr/bin/env bash
# One-time setup per fresh session: Python deps + local voice model (~350 MB from GitHub releases).
set -e
pip install -q --break-system-packages kokoro-onnx soundfile pillow numpy scapy dnslib 2>&1 | grep -v -i warning || true
M="${PS_MODELS:-$HOME/ps-models}"; mkdir -p "$M"
[ -s "$M/kokoro.onnx" ] || curl -sL -o "$M/kokoro.onnx" https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
[ -s "$M/voices.bin" ]  || curl -sL -o "$M/voices.bin"  https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
which ffmpeg >/dev/null || { echo "ffmpeg missing"; exit 1; }
echo "setup ok"
