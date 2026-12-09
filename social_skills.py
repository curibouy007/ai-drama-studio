"""Social Skills for AI Drama Studio.

Twelve skills for planning and writing video content for YouTube, TikTok, Instagram, Facebook,
Rumble and Snapchat Spotlight. Nothing here posts anywhere; every skill only drafts or analyses.

Files: social_skills.py (this file) and skill_texts.py (the instructions).

Credit and licence: adapted from "youtube-agent-skill" by Jake Schincariol
(https://github.com/Jakeschincariol/youtube-agent-skill). MIT License, Copyright (c) 2026 Jake
Schincariol. Permission is granted, free of charge, to use, copy, modify and distribute that software
provided this notice is included. The software is provided "as is", without warranty of any kind.
The checker tools are downloaded from that repo at a pinned commit and verified by SHA-256 before
they run; title.py below is a modified copy that knows per-platform limits.
"""
import hashlib
import os
import subprocess
import sys
import tempfile
import urllib.request

from skill_texts import SKILLS

REPO = "https://raw.githubusercontent.com/Jakeschincariol/youtube-agent-skill"
COMMIT = "a2feb2104981a375ffd4f87ee04f4f5344ac43c6"

# Tool files downloaded from the pinned commit. A file whose hash does not match is never run.
HASHES = {
    "yt-script/hookscore.py":
        "8205dca03de1d5d8e25614e7c0d8d40fd756a99b838320462195b342d5eb0545",
    "yt-script/hooks.json":
        "76c47b4ad410a8856c9d27aa489d7c447b3ebe30a9024f03e2d59fefe267f5cb",
    "yt-edit/deadair.py":
        "61d13cd77e7c31e5e12b6e9e016c7d1ffb92d4a5ec5597dd69b98545c81eb9c3",
    "yt-chapters/chapters.py":
        "f21f17a74f0b2b6719bbf45b16bf404acb4fa639fc765df46b2aec442ab2dcbe",
    "yt-retention/retention.py":
        "2ed29f0bc24e7b65e9661a879692fe954b4f29e486ebf19f3c2c672e21b0a906",
    "yt-viral/swipe.py":
        "8035c0868f66929d8b63dfa4997c8b1abc3ac29a19165ba17487242616cb0d96",
}

# Platform notes injected into every prompt. "(check)" marks facts that were not verified.
PLATFORMS = {
    "YouTube": (
        "Title limit 100 characters and description limit 5,000 (YouTube help pages). Search cuts titles "
        "near 60 characters on desktop and 40 in a mobile feed. Shorts are vertical short clips; long "
        "videos are horizontal. Chapters need a 00:00 first entry, at least 3 entries and 10 seconds "
        "minimum each. Tags are a weak signal."
    ),
    "TikTok": (
        "Caption limit 2,200 characters when posted through a scheduler or the API (the in-app limit is "
        "reported as higher, up to 4,000: check). Hashtags, mentions and emoji count toward it. Use 3-5 "
        "focused hashtags. Search is a main discovery path, so put the searched words in the spoken "
        "line, the on-screen text and the first line of the caption. Declare AI-generated content "
        "when the video is AI-made."
    ),
    "Instagram": (
        "Caption limit 2,200 characters including hashtags. Only about the first 125 characters show "
        "before 'more', so the hook goes first. Hashtags were reported capped at 5 per post or Reel "
        "from December 2025 (older sources say 30: check; use 3-5). Reels are vertical 9:16 video. "
        "Use the AI label when content is AI-generated."
    ),
    "Facebook": (
        "Reels are vertical video; videos can carry a separate title. Caption limits and where the "
        "text truncates were not verified (check). Write the first line for someone who does not "
        "already follow the creator."
    ),
    "Rumble": (
        "Limits for title, description and length were not verified (check Rumble's upload page). In "
        "this app Rumble is uploaded by hand, so list every field to paste: title, description, tags, "
        "category and thumbnail."
    ),
    "Snapchat Spotlight": (
        "Vertical video. Captions are very short, about 80 characters (approximate: check)."
    ),
}

PLATFORM_KEYS = {
    "YouTube": "youtube", "TikTok": "tiktok", "Instagram": "instagram",
    "Facebook": "facebook", "Rumble": "rumble", "Snapchat Spotlight": "snapchat",
}

VOICE_TEMPLATE = r'''# voice.md

Paste a filled-in version of this into the voice box on the page. Every skill reads it. Ten minutes
here is worth more than any prompt you will ever write, because you have to say the words out loud
and a script in the wrong voice is unreadable on camera.

## Who I am talking to

One person. Name them properly - not "creators", but "someone with under a thousand subs who has
made nine videos and cannot work out why none of them break 400 views".

## How I actually talk

Paste the transcript of your best-performing video here, or three of them. Not what you wish you
sounded like.

## Words I never use

The ones that are not mine. Be specific: "unlock", "game-changer", "dive in", "let's get into it".

## Words I do use

Your tics. The phrases that are yours. Keep them.

## What I will not claim

Numbers I cannot show, results that are not mine, tools I have not used. Write them down so the
skills refuse them for you instead of you catching it in the edit.

## My format

Which platforms I post on, length, how a video opens, whether there is an intro, whether you swear, whether you appear on
camera, what the desk looks like.
'''

TITLE_PY = r'''#!/usr/bin/env python3
"""title.py - lint a title or caption opener and its cover text for a chosen platform.

    python3 title.py --title "..." --thumb "AI RAN IT" --platform youtube
    (platforms: youtube, instagram, tiktok, facebook, rumble, snapchat)
    python3 title.py titles.txt            # one per line, ranked
    python3 title.py --title "..." --json

The pairing is the unit, not the title. A title that repeats the thumbnail text wastes half the
click surface, and that is the single most common mistake this checks for.

Length: YouTube truncates around 60 characters on desktop search and around 40 on a mobile home
feed. Both limits are reported because they are different failures - a desktop truncation loses the
tail, a mobile one can lose the subject.
"""
import json, re, sys, os

# platform: (hard limit, visible-before-"more" cut, mobile cut, note). None = not verified/not applicable.
LIMITS = {
    "youtube":   (100, 60, 40, ""),
    "instagram": (2200, 125, None, ""),
    "tiktok":    (2200, None, None, "(scheduler/API limit; the in-app limit is reported higher)"),
    "facebook":  (None, None, None, "(limits not verified: check)"),
    "rumble":    (None, None, None, "(limits not verified: check)"),
    "snapchat":  (80, None, None, "(approximate: check)"),
}
PLATFORM = "youtube"
VAGUE = {"amazing","incredible","insane","crazy","huge","massive","ultimate","best","powerful",
         "secret","revolutionary","mindblowing","epic","perfect","complete","everything"}
STOP = {"the","a","an","of","for","to","in","on","and","or","is","are","with","your","you","my","i",
        "this","that","it","how","what","why"}

def words(t): return re.findall(r"[a-z0-9']+", t.lower())

def check(title, thumb=None):
    t = title.strip()
    n = len(t)
    issues, good = [], []
    hard, vis, mob, note = LIMITS.get(PLATFORM, LIMITS["youtube"])
    if hard and n > hard: issues.append(("length", f"{n} characters - {PLATFORM} limit is {hard} {note}".strip()))
    elif vis and n > vis: issues.append(("length", f"{n} characters - {PLATFORM} cuts near {vis}, so put the hook first"))
    elif vis: good.append(f"{n} characters, inside the {vis}-character visible cut")
    else: good.append(f"{n} characters {note}".strip())
    if mob and n > mob:
        head = t[:mob].rsplit(" ", 1)[0]
        issues.append(("mobile", f'a mobile feed shows about "{head}..." - check the subject survives'))
    caps = [w for w in t.split() if len(w) > 2 and w.isupper()]
    if len(caps) > 2: issues.append(("shouting", f"{len(caps)} all-caps words - two is the ceiling before it reads as spam"))
    elif caps: good.append(f"{len(caps)} all-caps word for emphasis")
    v = [w for w in words(t) if w in VAGUE]
    if v: issues.append(("vague", f"{', '.join(sorted(set(v)))} - swap for a number, a name or a date"))
    nums = re.findall(r"\d[\d,.]*%?", t)
    if nums: good.append(f"carries a concrete figure ({', '.join(nums[:3])})")
    else: issues.append(("no-number", "no number, date or name - the most reliable single fix"))
    if t.endswith("?"): good.append("open question in the title")
    front = [w for w in words(t)[:3] if w not in STOP]
    if not front: issues.append(("front-load", "the first three words are all filler - move the subject forward"))
    if thumb:
        tw, hw = set(words(t)) - STOP, set(words(thumb)) - STOP
        shared = tw & hw
        if shared:
            issues.append(("duplicate", f"thumbnail repeats the title on {', '.join(sorted(shared))} - "
                                        "the thumbnail should say what the title does not"))
        else:
            good.append("thumbnail and title carry different words")
        if len(words(thumb)) > 4:
            issues.append(("thumb-length", f"{len(words(thumb))} words on the thumbnail - three is the ceiling at feed size"))
    score = max(0, min(100, 100 - 14 * len(issues) + 4 * len(good)))
    return {"title": t, "chars": n, "score": score, "issues": issues, "good": good}

def show(r):
    print(f'\n  "{r["title"]}"')
    print(f"  {r['chars']} chars   score {r['score']}/100")
    for k, m in r["issues"]: print(f"    x  {k:<12} {m}")
    for m in r["good"]:      print(f"    ok              {m}")

def main():
    a = sys.argv[1:]
    as_json = "--json" in a; a = [x for x in a if x != "--json"]
    global PLATFORM
    if "--platform" in a:
        PLATFORM = a[a.index("--platform") + 1].lower()
    thumb = a[a.index("--thumb") + 1] if "--thumb" in a else None
    if "--title" in a:
        rows = [check(a[a.index("--title") + 1], thumb)]
    elif a and os.path.exists(a[0]) and a[0] not in ("--platform", "--thumb"):
        rows = [check(l, thumb) for l in open(a[0]).read().splitlines() if l.strip()]
    else:
        print(__doc__); sys.exit(1)
    rows.sort(key=lambda r: -r["score"])
    if as_json: print(json.dumps(rows, indent=1)); return
    print(f"\n  platform: {PLATFORM}")
    for r in rows: show(r)
    print()

if __name__ == "__main__":
    main()
'''


_DIR = None


def _materialize():
    """Download the pinned, hash-checked tool files once and return the folder."""
    global _DIR
    if _DIR and os.path.isdir(_DIR):
        return _DIR
    folder = tempfile.mkdtemp(prefix="social_skills_")
    for rel, want in HASHES.items():
        url = f"{REPO}/{COMMIT}/skills/{rel}"
        with urllib.request.urlopen(url, timeout=20) as resp:
            raw = resp.read()
        if hashlib.sha256(raw).hexdigest() != want:
            raise RuntimeError("Checker file failed its hash check: " + rel)
        path = os.path.join(folder, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "wb") as fh:
            fh.write(raw)
    path = os.path.join(folder, "yt-package", "title.py")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TITLE_PY)
    _DIR = folder
    return _DIR


def skill_names():
    return list(SKILLS.keys())


def skill_label(name):
    return SKILLS[name]["title"]


def skill_description(name):
    return SKILLS[name]["description"]


def platform_names():
    return list(PLATFORMS.keys())


# kind: "lines" = text box, one item per line; "file" = uploaded file
TOOLS = {
    "script": {"script": "yt-script/hookscore.py", "kind": "lines",
               "label": "Hook options to score (one per line)"},
    "package": {"script": "yt-package/title.py", "kind": "lines",
                "label": "Titles or caption openers to check (one per line)", "thumb": True,
                "per_platform": True},
    "edit": {"script": "yt-edit/deadair.py", "kind": "file",
             "label": "Transcript with timestamps", "types": ["srt", "vtt", "json"]},
    "chapters": {"script": "yt-chapters/chapters.py", "kind": "file",
                 "label": "Transcript with timestamps", "types": ["srt", "vtt", "json"]},
    "retention": {"script": "yt-retention/retention.py", "kind": "file",
                  "label": "Retention CSV (position, percent still watching)", "types": ["csv"]},
    "viral": {"script": "yt-viral/swipe.py", "kind": "file",
              "label": "Collected videos (JSON list)", "types": ["json"]},
}


def _run(args):
    try:
        done = subprocess.run(args, capture_output=True, text=True, timeout=30)
    except Exception as exc:
        return f"Tool failed to run: {exc}"
    out = (done.stdout or "").strip()
    err = (done.stderr or "").strip()
    return out if out else (err or "The tool printed nothing.")


def run_tool(name, text=None, data=None, suffix=".txt", thumb=None, transcript=None, platforms=None):
    """Run a skill's checker tool. Returns its printed output (or an error message)."""
    cfg = TOOLS.get(name)
    if not cfg:
        return ""
    try:
        root = _materialize()
    except Exception as exc:
        return f"Could not load the checker tools: {exc}"
    script = os.path.join(root, cfg["script"])
    work = tempfile.mkdtemp(prefix="social_in_")
    base = [sys.executable, script]
    if cfg["kind"] == "lines":
        lines = [l for l in (text or "").splitlines() if l.strip()]
        if not lines:
            return "No input given."
        if len(lines) == 1 and name == "script":
            base += ["--hook", lines[0]]
        elif len(lines) == 1 and name == "package":
            base += ["--title", lines[0]]
        else:
            path = os.path.join(work, "input.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write("\n".join(lines))
            base.append(path)
        if thumb:
            base += ["--thumb", thumb]
        if cfg.get("per_platform"):
            keys = [PLATFORM_KEYS[p] for p in (platforms or ["YouTube"]) if p in PLATFORM_KEYS]
            return "\n".join(_run(base + ["--platform", k]) for k in (keys or ["youtube"]))
        return _run(base)
    if not data:
        return "No file uploaded."
    path = os.path.join(work, "input" + suffix)
    with open(path, "wb") as fh:
        fh.write(data)
    args = base + [path]
    if transcript:
        tpath = os.path.join(work, "transcript.srt")
        with open(tpath, "wb") as fh:
            fh.write(transcript)
        args += ["--transcript", tpath]
    return _run(args)


def build_prompt(name, request, voice="", tool_output="", platforms=None):
    """Turn a skill into a prompt for Gemini (or any model that has no file access)."""
    platforms = [p for p in (platforms or []) if p in PLATFORMS]
    parts = [
        "You are running the skill below inside a web app. You cannot read files or run code "
        "yourself; the app has already run any checker tools and their output is given to you. "
        "Nothing is published automatically: draft only, and end by asking whether to ship it or "
        "change it.",
        "=== SKILL: " + name + " ===\n" + SKILLS[name]["body"],
    ]
    if platforms:
        notes = "\n".join(f"- {p}: {PLATFORMS[p]}" for p in platforms)
        parts.append("=== PLATFORM NOTES (selected platforms) ===\n" + notes)
    else:
        parts.append("=== PLATFORM NOTES ===\nNo platform selected. Ask which platforms the creator "
                     "posts on, or write platform-neutral text and say so.")
    if voice and voice.strip():
        parts.append("=== CREATOR VOICE PROFILE ===\n" + voice.strip())
    else:
        parts.append("=== CREATOR VOICE PROFILE ===\nNone provided. Write in a plain, spoken, "
                     "beginner-friendly voice and say that a voice profile would improve the result.")
    if tool_output and tool_output.strip():
        parts.append("=== TOOL OUTPUT (already run by the app; use it, do not recompute) ===\n"
                     + tool_output.strip())
    parts.append("=== USER REQUEST ===\n" + (request.strip() or "(none given, use the tool output)"))
    return "\n\n".join(parts)
