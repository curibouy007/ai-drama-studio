"""Puts the finished episode on the public 'episodes' branch.

The branch is rebuilt from scratch every run (history wiped) and only keeps the
newest KEEP videos, so the repository never grows. Each video is reachable at
https://raw.githubusercontent.com/<repo>/episodes/e/<file>.mp4 and the list of
episodes is in index.json on that branch.
"""
import json
import os
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

KEEP = 30
HERE = Path(__file__).resolve().parent
repo = os.environ["GITHUB_REPOSITORY"]
token = os.environ["GITHUB_TOKEN"]
meta = json.loads((HERE / "out" / "meta.json").read_text())
fname = f"s{meta['series']}e{meta['episode']}.mp4"

work = Path("/tmp/episodes_branch")
shutil.rmtree(work, ignore_errors=True)


def git(*args, check=True):
    return subprocess.run(["git", "-C", str(work), *args], check=check,
                          capture_output=True, text=True)


url = f"https://x-access-token:{token}@github.com/{repo}.git"
r = subprocess.run(["git", "clone", "--depth", "1", "--branch", "episodes", url, str(work)],
                   capture_output=True, text=True)
if r.returncode != 0:  # branch does not exist yet
    work.mkdir(parents=True)
    subprocess.run(["git", "-C", str(work), "init", "-q"], check=True)
    git("remote", "add", "origin", url)

(work / "e").mkdir(exist_ok=True)
shutil.copy(HERE / "out" / "episode.mp4", work / "e" / fname)

idx_path = work / "index.json"
index = json.loads(idx_path.read_text()) if idx_path.exists() else []
index = [e for e in index if e["file"] != fname]
meta["file"] = fname
meta["url"] = f"https://raw.githubusercontent.com/{repo}/episodes/e/{fname}"
meta["created"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
index.append(meta)
index = index[-KEEP:]
keep_files = {e["file"] for e in index}
for f in (work / "e").glob("*.mp4"):
    if f.name not in keep_files:
        f.unlink()
idx_path.write_text(json.dumps(index, indent=2, ensure_ascii=False))

git("config", "user.name", "episode-bot")
git("config", "user.email", "episode-bot@users.noreply.github.com")
git("checkout", "--orphan", "fresh")
git("add", "-A")
git("commit", "-q", "-m", f"episode {meta['tag']}")
out = git("push", "-f", "origin", "fresh:episodes", check=False)
if out.returncode != 0:
    print(out.stderr, file=sys.stderr)
    sys.exit(1)
print("published", meta["url"])
