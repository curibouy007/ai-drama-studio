#!/bin/bash
# one-time install per session
npm i --silent three@0.170 playwright-core; pip install -q --break-system-packages kokoro-onnx soundfile numpy scipy opencv-python-headless 2>/dev/null; mkdir -p build
