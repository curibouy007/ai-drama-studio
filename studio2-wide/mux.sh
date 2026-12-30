#!/bin/bash
# ./mux.sh a : picture + sound of one chapter -> build/long01a.mp4, then pushes it to branch blockycky-long
k=$1; E=long01$k; D=$(python3 -c "import subprocess;print(float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','build/${E}_v.mp4'])))")
python3 snd.py $E $D && ffmpeg -v error -y -i build/${E}_v.mp4 -i build/${E}_mix.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-15:TP=-1.5:LRA=11" -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart build/$E.mp4
W=/home/claude/long; if [ ! -d $W ]; then git worktree add --detach $W; (cd $W; git checkout --orphan blockycky-long; git rm -rfq --cached . ; git clean -fdq; echo "Chapters and finished film of long01 (see studio2-wide on branch blockycky)" > README.md; git add README.md; git commit -qm "Long story test: chapters"); fi
cp build/$E.mp4 $W/; cd $W; git add $E.mp4; git commit -qm "Chapter $k of long01

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_012XxxNoVby6VedM5XNWdhGA"; git push -u origin blockycky-long 2>&1 | tail -1; ls -la $W
