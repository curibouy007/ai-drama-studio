#!/bin/bash
# ./film.sh f01   -> build/f01.mp4 (records voices, films in two halves, mixes the sound)
set -e; E=$1; python3 talk.py $E; D=$(python3 -c "import re;s=open('episodes/${E}_words.js').read();print(round(float(re.search(r'NEND=([\d.]+)',s)[1]),1))")
cat kit.js family.js ring.js episodes/${E}_words.js episodes/$E.js tail.js > scene.js; rm -f build/p?.mp4; N=$(python3 -c "print(round($D*30))"); H=$((N/2))
node film.mjs film 0 $H build/p1.mp4 & A=$!; node film.mjs film $H $N build/p2.mp4 & B=$!
cat soundlib.py episodes/${E}_sound.py soundend.py > sound.py; python3 sound.py $D; wait $A; wait $B; printf "file p1.mp4\nfile p2.mp4\n" > build/l.txt
ffmpeg -v error -y -f concat -safe 0 -i build/l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-15:TP=-1.5:LRA=11,alimiter=limit=0.75:level=false" -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart build/$E.mp4; ls -la build/$E.mp4
