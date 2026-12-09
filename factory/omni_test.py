"""One-clip test of Google's video model (Gemini Omni Flash), vertical 9:16, with sound.

Writes factory/out/omni_test.mp4. Costs money only if the Gemini key has billing on.
"""
import base64
import os
import sys
from pathlib import Path

from google import genai
from google.genai import types

MODEL = os.environ.get("OMNI_MODEL", "gemini-omni-1.1-flash")
RES = os.environ.get("OMNI_RES", "720p")
OUT = Path(__file__).resolve().parent / "out"
OUT.mkdir(exist_ok=True)

PROMPT = (
    "Photorealistic cinematic vertical shot, handheld, shallow depth of field, overcast evening "
    "after rain. Outside the steel gate of an industrial chemical plant, two coworkers stand "
    "facing each other: Tendai, 28, short dark hair, navy t-shirt, strong build; and Farai, 35, "
    "flat grey cap, grey work overalls, gloves tucked in his belt. Wet gravel, floodlights "
    "switching on, a warning sign in the background. Farai says anxiously, in a natural "
    "Southern African English accent: \"They look small, but he says each crate is two hundred "
    "pounds. Do not touch them.\" Tendai grins and answers: \"Relax, I have it.\" Subtle "
    "ambient factory hum and footsteps on gravel. No subtitles, no text, no logos."
)

import time

t0 = time.time()
client = genai.Client(
    api_key=os.environ["GEMINI_API_KEY"],
    http_options=types.HttpOptions(
        api_version=os.environ.get("API_VERSION", "v1beta"), timeout=900_000
    ),
)
try:
    print("requesting clip...", flush=True)
    interaction = client.interactions.create(
        model=MODEL,
        input=PROMPT,
        store=False,
        response_format={"type": "video", "aspect_ratio": "9:16", "resolution": RES, "delivery": "uri"},
    )
    print("got response after", int(time.time() - t0), "s", flush=True)
    vid = interaction.output_video
    if getattr(vid, "data", None):
        data = base64.b64decode(vid.data)
        (OUT / "omni_test.mp4").write_bytes(data)
    else:
        name = "files/" + vid.uri.split("/")[-1]
        for _ in range(120):
            info = client.files.get(name=name)
            state = str(getattr(info, "state", "")).upper()
            print("file state", state, flush=True)
            if "ACTIVE" in state:
                break
            if "FAILED" in state:
                raise RuntimeError("file processing failed")
            time.sleep(5)
        client.files.download(file=vid.uri, destination=str(OUT / "omni_test.mp4"))
    print("saved", (OUT / "omni_test.mp4").stat().st_size, "bytes in", int(time.time() - t0), "s")
except Exception as exc:  # noqa: BLE001
    print("OMNI TEST FAILED:", type(exc).__name__, str(exc)[:900], "after", int(time.time() - t0), "s")
    sys.exit(1)
