"""Puts factory/out/omni_test.mp4 on the public 'episodes' branch under test/ (keeps the rest)."""
import os, shutil, subprocess, sys
from pathlib import Path

repo = os.environ["GITHUB_REPOSITORY"]; token = os.environ["GITHUB_TOKEN"]
src = Path(__file__).resolve().parent / "out" / "omni_test.mp4"
work = Path("/tmp/episodes_branch"); shutil.rmtree(work, ignore_errors=True)
url = f"https://x-access-token:{token}@github.com/{repo}.git"
def git(*a, check=True):
    return subprocess.run(["git", "-C", str(work), *a], check=check, capture_output=True, text=True)
r = subprocess.run(["git", "clone", "--depth", "1", "--branch", "episodes", url, str(work)], capture_output=True, text=True)
if r.returncode != 0:
    work.mkdir(parents=True); subprocess.run(["git", "-C", str(work), "init", "-q"], check=True); git("remote", "add", "origin", url)
(work / "test").mkdir(exist_ok=True); shutil.copy(src, work / "test" / "omni_test.mp4")
git("config", "user.name", "episode-bot"); git("config", "user.email", "episode-bot@users.noreply.github.com")
git("checkout", "--orphan", "fresh"); git("add", "-A"); git("commit", "-q", "-m", "omni test clip")
o = git("push", "-f", "origin", "fresh:episodes", check=False)
if o.returncode: print(o.stderr, file=sys.stderr); sys.exit(1)
print("published test clip")
