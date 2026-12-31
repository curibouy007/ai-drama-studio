#!/bin/bash
# once per session: voices, cut-out model, tools
cd "$(dirname "$0")"; pip install -q --break-system-packages kokoro-onnx soundfile numpy scipy opencv-python-headless onnxruntime pillow 2>/dev/null; mkdir -p build
K=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -s kokoro-v1.0.int8.onnx ] || curl -sSL -o kokoro-v1.0.int8.onnx $K/kokoro-v1.0.int8.onnx; [ -s voices-v1.0.bin ] || curl -sSL -o voices-v1.0.bin $K/voices-v1.0.bin
[ -s isnet.onnx ] || curl -sSL -o isnet.onnx https://github.com/danielgatis/rembg/releases/download/v0.0.0/isnet-general-use.onnx; ls -la *.onnx *.bin
# 3D rings (from fight 10): three.js and the browser driver; the six rings are drawn by: cd film/arena && node arena.mjs NAME (about 3 minutes each)
(cd "$(dirname "$0")/arena" && rm -f node_modules && [ -f package.json ] || echo '{"type":"module","private":true}' > "$(dirname "$0")/arena/package.json"; cd "$(dirname "$0")/arena" && [ -d node_modules/three ] || npm i --silent three@0.172 playwright-core)
