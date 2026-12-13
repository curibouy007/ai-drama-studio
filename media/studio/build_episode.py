#!/usr/bin/env python3
"""Turns an episode script (JSON) into voice audio + a timeline the 3D stage plays.

  python build_episode.py episodes/ep01.json
writes assets/voice.wav and episode.js (window.EP = {...}) next to index.html,
and sets the root duration in index.html.
"""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parent
import glob, os
SKILL = Path(os.environ.get("HF_SKILL") or sorted(glob.glob("/root/.claude/skills/**/hyperframes/scripts/plugin-cli.mjs", recursive=True))[0]).parents[1] if (os.environ.get("HF_SKILL") or glob.glob("/root/.claude/skills/**/hyperframes/scripts/plugin-cli.mjs", recursive=True)) else Path("hyperframes")
CLI = ["node", str(SKILL / "scripts/plugin-cli.mjs")]
VOICES = {"tino": ("am_michael", 1.08), "byte": ("bf_emma", 1.12)}
SR = 24000
FPS = 30
GAP = 0.18


def tts(text, voice, speed, out):
    r = subprocess.run(CLI + ["tts", text, "--voice", voice, "--speed", str(speed), "-o", str(out), "--json"],
                       cwd=HERE, capture_output=True, text=True, timeout=600)
    if r.returncode != 0:
        sys.exit("tts failed: " + r.stdout[-400:] + r.stderr[-400:])


def groups(text, start, dur, size=3):
    words = text.split()
    chunks, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= size or re.search(r"[.?!,]$", w):
            chunks.append(" ".join(cur)); cur = []
    if cur:
        chunks.append(" ".join(cur))
    total = sum(len(c) for c in chunks) or 1
    out, t = [], start
    for c in chunks:
        d = dur * len(c) / total
        out.append({"text": c, "start": round(t, 3), "end": round(t + d, 3)})
        t += d
    return out


def main(path):
    ep = json.loads(Path(path).read_text())
    tmp = HERE / "build"; tmp.mkdir(exist_ok=True)
    t = float(ep.get("hook_seconds", 1.4))
    audio = [np.zeros(int(t * SR), dtype=np.float32)]
    lines, caps, env = [], [], []
    for i, ln in enumerate(ep["lines"]):
        voice, speed = VOICES[ln["who"]]
        wav = tmp / f"l{i}.wav"
        tts(ln["say"], voice, ln.get("speed", speed), wav)
        data, sr = sf.read(wav, dtype="float32")
        if data.ndim > 1:
            data = data.mean(axis=1)
        assert sr == SR, sr
        # trim leading/trailing silence
        idx = np.where(np.abs(data) > 0.01)[0]
        if len(idx):
            data = data[max(0, idx[0] - 600): idx[-1] + 1200]
        d = len(data) / SR
        lines.append({"who": ln["who"], "shot": ln.get("shot", ln["who"]), "mood": ln.get("mood", "normal"),
                      "start": round(t, 3), "end": round(t + d, 3), "screen": ln.get("screen")})
        caps += [dict(g, who=ln["who"]) for g in groups(ln.get("caption", ln["say"]), t + 0.03, d)]
        # mouth envelope at 30 fps
        n = int(np.ceil(d * FPS))
        for k in range(n):
            seg = data[int(k * SR / FPS): int((k + 1) * SR / FPS)]
            env.append([round(t + k / FPS, 3), ln["who"], round(float(np.sqrt(np.mean(seg ** 2))) if len(seg) else 0, 4)])
        audio += [data, np.zeros(int(GAP * SR), dtype=np.float32)]
        t += d + GAP
    tail = float(ep.get("cta_seconds", 2.6))
    audio.append(np.zeros(int(tail * SR), dtype=np.float32))
    total = round(t + tail, 2)
    full = np.concatenate(audio)
    peak = np.max(np.abs(full)) or 1
    full = full / peak * 0.89
    (HERE / "assets").mkdir(exist_ok=True)
    sf.write(HERE / "assets/voice.wav", full, SR)
    mx = max(e[2] for e in env) or 1
    for e in env:
        e[2] = round(min(1.0, e[2] / mx * 1.6), 3)
    out = {"title": ep["title"], "hook": ep["hook"], "cta": ep["cta"], "ctaSub": ep.get("ctaSub", ""), "hook_screen": ep.get("hook_screen"), "hook_shot": ep.get("hook_shot"),
           "duration": total, "lines": lines, "captions": caps, "env": env}
    (HERE / "episode.js").write_text("window.EP = " + json.dumps(out) + ";\n")
    idx = HERE / "index.html"
    if idx.exists():
        s = idx.read_text()
        s = re.sub(r'data-duration="[0-9.]+"(\s+data-width)', f'data-duration="{total}"\\1', s, count=1)
        s = re.sub(r'(id="voice"[^>]*data-duration=")[0-9.]+', f'\\g<1>{total}', s)
        idx.write_text(s)
    print(json.dumps({"duration": total, "lines": len(lines), "captions": len(caps)}))


if __name__ == "__main__":
    main(sys.argv[1])
