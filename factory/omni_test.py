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

client = genai.Client(
    api_key=os.environ["GEMINI_API_KEY"],
    http_options=types.HttpOptions(api_version=os.environ.get("API_VERSION", "v1beta")),
)
try:
    interaction = client.interactions.create(
        model=MODEL,
        input=PROMPT,
        response_format={"type": "video", "aspect_ratio": "9:16", "resolution": RES},
    )
    data = base64.b64decode(interaction.output_video.data)
    (OUT / "omni_test.mp4").write_bytes(data)
    print("saved", len(data), "bytes")
except Exception as exc:  # noqa: BLE001
    print("OMNI TEST FAILED:", type(exc).__name__, str(exc)[:900])
    sys.exit(1)
