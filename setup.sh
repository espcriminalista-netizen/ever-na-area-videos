#!/bin/sh
# Prepara o estúdio do Ever numa sessão nova. Rodar a partir desta pasta: sh setup.sh
set -e
pip install --break-system-packages -q kokoro-onnx playwright numpy soundfile >/dev/null
python3 -m playwright install chromium >/dev/null 2>&1 || true
mkdir -p /home/claude/tts ~/.fonts narr narrs parts prev
cp fonts/*.ttf ~/.fonts/ && fc-cache -f >/dev/null 2>&1 || true
cd /home/claude/tts
[ -f kokoro-v1.0.onnx ] || curl -sSLO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
[ -f voices-v1.0.bin ] || curl -sSLO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
ls -la /home/claude/tts
echo "Estúdio pronto."
