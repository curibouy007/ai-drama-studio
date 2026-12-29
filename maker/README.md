# Maker, updated 29 Dec 2026
Work folder: tts.py, render.js, mix.py, build.sh, lib.js, k.onnx, v.bin, `npm i @napi-rs/canvas`; one folder per video with `script.py` and `r/` (scenes.js, the two .ttf files, and lib.js as a symlink to ../../lib.js).
1. `python3 tts.py <dir>`: voice.wav and tl.json. `SPEED=1.08` to `1.15` in script.py gives the tighter Shorts timing.
2. `node render.js <dir> still /tmp/x.jpg id@sec ...` for checks (absolute path), then `node render.js <dir> go 0 1 2 ...`. For Shorts set `VW=1080 VH=1920`; captions are then burnt in at y 1430. Keep drawings between y 100 and 1330 and x 60 to 950.
3. `./build.sh <dir> Out.mp4 <bpm> <transpose> <dark scene ids>`: music, join, loudness. Change bpm and transpose for each video.
Timing here: a 50 s Short renders in about 35 s, an 11 minute long video in about 5 minutes with two processes; the 11 minute voice took about 9 minutes.
The kodak folder was made for the older render.js (no folder argument).
