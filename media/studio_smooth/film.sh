#!/bin/bash
# ./film.sh ep14 [output.mp4]. Slow (about 1 to 2 seconds per frame): run it in the background and wait
set -e; E=$1; python3 talk.py episodes/$E.json; cat kit.js build/lines.js $(ls episodes/$E.js 2>/dev/null) director.js tail.js > scene.js; rm -f build/p?.mp4; D=$(cat build/dur.txt)
N=$(python3 -c "print(round($D*30))"); H=$((N/2)); node film.mjs film 0 $H build/p1.mp4 & A=$!; node film.mjs film $H $N build/p2.mp4 & B=$!
cat soundlib.py $(ls episodes/${E}_sound.py 2>/dev/null || echo sound_default.py) soundend.py > sound.py; python3 sound.py $D; wait $A; wait $B; printf "file p1.mp4\nfile p2.mp4\n" > build/l.txt
ffmpeg -v error -y -f concat -safe 0 -i build/l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-15:TP=-1.5:LRA=11,alimiter=limit=0.75:level=false" -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart ${2:-build/$E.mp4}
ffmpeg -v error -y -i ${2:-build/$E.mp4} -vf "fps=30/17,scale=216:-1,tile=12x5" -frames:v 1 build/contact.png; ls -la ${2:-build/$E.mp4}
