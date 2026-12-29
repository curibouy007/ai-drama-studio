"""Makes ONE episode of the running drama series as a vertical mp4.

Steps: story (Gemini) -> footage (Pexels) -> voice (edge-tts) -> ffmpeg render.
State (series number, episode number, story bible) lives in factory/state.json.

Env vars:
  GEMINI_API_KEY   required (unless DRY_RUN=1)
  IMAGE_MODEL      optional Gemini image model for scene pictures
                   (default gemini-2.5-flash-image); used when no stock key works
  PIXABAY_API_KEY  free stock video key (https://pixabay.com/api/docs/), preferred
  PEXELS_API_KEY   alternative stock video key (Pexels has paused new keys)
                   at least one of the two is needed (unless DRY_RUN=1)
  GEMINI_MODELS    optional, comma separated, default below
  VOICE            optional edge-tts voice, default en-ZA-LeahNeural
  DRY_RUN=1        no network: fake story, generated footage, silent audio
"""
import asyncio
import json
import os
import random
import re
import subprocess
import sys
import textwrap
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
STATE = HERE / "state.json"
OUT = HERE / "out"
WORK = HERE / "work"
EPISODES_PER_SERIES = 35
DRY = os.environ.get("DRY_RUN") == "1"
VOICE = os.environ.get("VOICE", "en-ZA-LeahNeural")
MODELS = [m.strip() for m in os.environ.get(
    "GEMINI_MODELS", "gemini-3.8-flash,gemini-3.5-flash-lite").split(",") if m.strip()]
FONT = os.environ.get("FONT", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError("command failed: " + " ".join(map(str, cmd[:4])) + "\n" + r.stderr[-1500:])
    return r.stdout


# ---------------------------------------------------------------- state
def load_state():
    if STATE.exists():
        return json.loads(STATE.read_text())
    return {"series": 1, "episode": 0, "bible": None, "log": []}


def save_state(st):
    STATE.write_text(json.dumps(st, indent=2, ensure_ascii=False))


# ---------------------------------------------------------------- gemini
def gemini_json(prompt):
    if DRY:
        raise RuntimeError("gemini_json called in DRY_RUN")
    from google import genai
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    errors = []
    for model in MODELS:
        for attempt in range(4):
            try:
                resp = client.models.generate_content(
                    model=model, contents=prompt,
                    config={"response_mime_type": "application/json"})
                text = (resp.text or "").strip()
                text = re.sub(r"^```(?:json)?|```$", "", text).strip()
                return json.loads(text)
            except Exception as exc:  # noqa: BLE001
                msg = str(exc)
                busy = any(k in msg for k in ("503", "UNAVAILABLE", "429"))
                if busy and attempt < 3:
                    time.sleep(5 * (attempt + 1))
                    continue
                errors.append(f"{model}: {msg[:150]}")
                break
    raise RuntimeError("Gemini failed: " + " | ".join(errors))


RULES = (
    "Fictional characters only. No real public figures, real brands, glorified "
    "violence, sexual content, or anything that looks like real news. "
    "Keep names, ages, relationships and facts consistent with the story bible."
)


def make_bible(series):
    return gemini_json(f"""
Create the story bible for an original short-form vertical drama series (Series {series}),
{EPISODES_PER_SERIES} episodes of about 35-45 seconds each. Mix African and international settings
across series; pick a genre (mystery, family secret, romance, revenge, crime...).
{RULES}
Return JSON with keys:
  "title": series title,
  "premise": 2-3 sentences,
  "cast": list of strings "Name, age, role, one visual detail",
  "arc": list of exactly {EPISODES_PER_SERIES} strings, one line per episode, 5 acts of 7 episodes,
         each ending on a cliffhanger, the last one resolves the story.
""")


def make_episode_script(st):
    bible = st["bible"]
    n = st["episode"]
    prev = "\n".join(st["log"][-5:]) or "(none, this is episode 1)"
    return gemini_json(f"""
Write episode {n} of {EPISODES_PER_SERIES} of the series "{bible['title']}".
Premise: {bible['premise']}
Cast: {json.dumps(bible['cast'], ensure_ascii=False)}
This episode's planned beat: {bible['arc'][n - 1]}
Previous episodes:
{prev}
{RULES}
It is a vertical video made from stock footage, big on-screen captions and a narrator voice.
A strong hook in the first 2 seconds, 5 or 6 scenes, total narration about 80-110 words,
ends on a cliffhanger (episode {EPISODES_PER_SERIES} resolves the series).
Return JSON with keys:
  "title": episode title (max 60 chars),
  "scenes": list of objects with
      "caption": on-screen text, max 12 words,
      "narration": spoken line, 1-2 short sentences,
      "query": 2-4 word English search for portrait stock footage that fits the scene
               (generic visuals: people, roads, buses, houses, night, rain...),
  "description": 2 sentences for social posts ending with "Follow for the next episode.",
  "hashtags": list of 4 hashtags without spaces,
  "log_line": one sentence summary of what happened, for continuity.
""")


# ---------------------------------------------------------------- footage
def pexels_clip(query, dest):
    import requests
    key = os.environ["PEXELS_API_KEY"]
    r = requests.get("https://api.pexels.com/videos/search",
                     headers={"Authorization": key},
                     params={"query": query, "orientation": "portrait", "per_page": 8},
                     timeout=30)
    r.raise_for_status()
    vids = r.json().get("videos", [])
    random.shuffle(vids)
    for v in vids:
        files = [f for f in v.get("video_files", [])
                 if f.get("file_type") == "video/mp4" and (f.get("height") or 0) >= 1080]
        files.sort(key=lambda f: f.get("height") or 0)
        if not files:
            continue
        dl = requests.get(files[0]["link"], timeout=120)
        dl.raise_for_status()
        dest.write_bytes(dl.content)
        return True
    return False


def pixabay_clip(query, dest):
    import requests
    key = os.environ["PIXABAY_API_KEY"]
    r = requests.get("https://pixabay.com/api/videos/",
                     params={"key": key, "q": query, "video_type": "film",
                             "per_page": 20, "safesearch": "true"},
                     timeout=30)
    r.raise_for_status()
    hits = r.json().get("hits", [])
    random.shuffle(hits)
    for h in hits:
        vids = h.get("videos", {})
        for size in ("large", "medium", "small"):
            v = vids.get(size) or {}
            if v.get("url") and (v.get("width") or 0) >= 720:
                dl = requests.get(v["url"], timeout=180)
                dl.raise_for_status()
                dest.write_bytes(dl.content)
                return True
    return False


def image_to_clip(png, dest, seconds=6):
    """Slow zoom (Ken Burns) on a still picture -> vertical mp4 clip."""
    vf = ("scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,"
          f"zoompan=z='min(zoom+0.0009,1.2)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
          f"d={seconds * 30}:s=1080x1920:fps=30,format=yuv420p")
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(png), "-vf", vf,
         "-t", str(seconds), "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", str(dest)])


def gemini_image_clip(scene, dest):
    from google import genai
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    model = os.environ.get("IMAGE_MODEL", "gemini-2.5-flash-image")
    prompt = ("Cinematic realistic photograph, vertical 9:16, moody natural light, no text, "
              f"no logos, no watermark. Scene: {scene.get('query', '')}. "
              f"Story moment: {scene.get('narration', '')}")
    resp = client.models.generate_content(model=model, contents=prompt)
    for cand in resp.candidates or []:
        for part in cand.content.parts or []:
            data = getattr(part, "inline_data", None)
            if data and data.data:
                png = dest.with_suffix(".png")
                png.write_bytes(data.data)
                image_to_clip(png, dest)
                return True
    return False


def gradient_clip(dest, seed=0):
    """Last resort: a calm dark moving gradient, so an episode always renders."""
    c0, c1 = random.Random(seed).choice([
        ("0x0f1b2d", "0x3a506b"), ("0x1b1030", "0x5a3d7a"),
        ("0x241214", "0x7a3b3b"), ("0x0e2420", "0x2f6b5e")])
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i",
         f"gradients=s=720x1280:d=6:r=30:c0={c0}:c1={c1}:speed=0.03",
         "-vf", "format=yuv420p", "-c:v", "libx264", str(dest)])


def get_clip(scene, dest):
    """Stock video (Pixabay, Pexels) if a key works, else a Gemini picture."""
    query = scene.get("query", "city night")
    for env, fn in (("PIXABAY_API_KEY", pixabay_clip), ("PEXELS_API_KEY", pexels_clip)):
        if not os.environ.get(env):
            continue
        for q in (query, "night road"):
            try:
                if fn(q, dest):
                    return True
            except Exception as exc:  # noqa: BLE001
                print(f"{env} failed:", str(exc)[:120], file=sys.stderr)
                break
    try:
        if gemini_image_clip(scene, dest):
            return True
    except Exception as exc:  # noqa: BLE001
        print("gemini image failed:", str(exc)[:160], file=sys.stderr)
    return False


def fake_clip(dest, seed):
    colors = ["0x203040", "0x402030", "0x304020", "0x403020", "0x204040", "0x302040"]
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i",
         f"testsrc2=s=720x1280:d=6:r=30", "-vf", "format=yuv420p", "-c:v", "libx264", str(dest)])


# ---------------------------------------------------------------- voice
async def _tts(text, dest):
    import edge_tts
    await edge_tts.Communicate(text, VOICE).save(str(dest))


def make_voice(text, dest):
    """Returns path to an audio file, or None if no voice could be made."""
    if DRY:
        return None
    for attempt in range(3):
        try:
            asyncio.run(_tts(text, dest))
            if dest.exists() and dest.stat().st_size > 1000:
                return dest
        except Exception as exc:  # noqa: BLE001
            print("tts failed:", str(exc)[:120], file=sys.stderr)
        time.sleep(3)
    return None


def duration(path):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                      "-of", "default=nw=1:nk=1", str(path)]).strip())


# ---------------------------------------------------------------- render
def render_scene(i, scene, clip, voice, dest):
    dur = 4.0
    if voice:
        dur = max(3.5, duration(voice) + 0.5)
    lines = textwrap.wrap(scene["caption"].strip(), 20) or [" "]
    draws = []
    for k, line in enumerate(lines[:6]):
        lf = WORK / f"cap{i}_{k}.txt"
        lf.write_text(line)  # one line per file: no newline characters at all
        draws.append(
            f"drawtext=fontfile={FONT}:textfile={lf}:fontsize=70:fontcolor=white:"
            f"borderw=5:bordercolor=black:x=(w-text_w)/2:y=h*0.58+{k * 92}")
    vf = (
        "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,"
        "drawbox=x=0:y=0:w=iw:h=ih:color=black@0.28:t=fill,"
        + ",".join(draws) + ",format=yuv420p"
    )
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-stream_loop", "-1", "-i", str(clip)]
    if voice:
        cmd += ["-i", str(voice)]
    else:
        cmd += ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo"]
    cmd += ["-t", f"{dur:.2f}", "-vf", vf, "-af", "apad", "-ar", "44100", "-ac", "2",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-c:a", "aac",
            "-b:a", "128k", "-movflags", "+faststart", str(dest)]
    run(cmd)
    return dur


def main():
    WORK.mkdir(exist_ok=True)
    OUT.mkdir(exist_ok=True)
    st = load_state()

    st["episode"] += 1
    if st["episode"] > EPISODES_PER_SERIES:
        st["series"] += 1
        st["episode"] = 1
        st["bible"] = None
        st["log"] = []

    if DRY:
        st["bible"] = st["bible"] or {
            "title": "Dry Run Series", "premise": "x", "cast": [],
            "arc": ["beat"] * EPISODES_PER_SERIES}
        script = {
            "title": "The Test Episode",
            "scenes": [{"caption": f"Scene {k} caption for the dry run test",
                        "narration": "x", "query": "test"} for k in range(1, 6)],
            "description": "A dry run. Follow for the next episode.",
            "hashtags": ["#aidrama", "#shortdrama", "#test", "#series"],
            "log_line": "Dry run.",
        }
    else:
        if not st["bible"]:
            st["bible"] = make_bible(st["series"])
        script = make_episode_script(st)

    scenes = script["scenes"][:7]
    if len(scenes) < 3:
        raise RuntimeError("script has too few scenes")

    parts = []
    total = 0.0
    for i, sc in enumerate(scenes):
        clip = WORK / f"clip{i}.mp4"
        got = False
        if DRY:
            fake_clip(clip, i)
            got = True
        else:
            got = get_clip(sc, clip)
        if not got:
            gradient_clip(clip, i)
        voice = make_voice(sc.get("narration", ""), WORK / f"voice{i}.mp3")
        part = WORK / f"part{i}.mp4"
        total += render_scene(i, sc, clip, voice, part)
        parts.append(part)

    listfile = WORK / "list.txt"
    listfile.write_text("".join(f"file '{p}'\n" for p in parts))
    final = OUT / "episode.mp4"
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0",
         "-i", str(listfile), "-c", "copy", "-movflags", "+faststart", str(final)])

    tag = f"S{st['series']} E{st['episode']}/{EPISODES_PER_SERIES}"
    meta = {
        "series": st["series"],
        "episode": st["episode"],
        "tag": tag,
        "series_title": st["bible"]["title"],
        "title": f"[{tag}] {script['title']}"[:100],
        "description": script["description"],
        "hashtags": script["hashtags"],
        "seconds": round(duration(final), 1),
    }
    (OUT / "meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False))
    st["log"].append(f"E{st['episode']} {script['title']}: {script.get('log_line', '')}")
    if not DRY:
        save_state(st)
    print(json.dumps(meta, ensure_ascii=False))


if __name__ == "__main__":
    main()
