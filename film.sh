#!/bin/bash
# ./film.sh 1 -> build/race1.mp4 from race.json + season.json
set -e; N=$1; npx esbuild scene.mjs --bundle --minify --outfile=bundle.js --log-level=error; L=$(node film.mjs len | tail -1); H=$((L/2)); rm -f build/p?.mp4
node film.mjs film 0 $H build/p1.mp4 & A=$!; node film.mjs film $H 99999 build/p2.mp4 & B=$!; python3 sound.py $L; wait $A; wait $B; printf "file p1.mp4\nfile p2.mp4\n" > build/l.txt
ffmpeg -v error -y -f concat -safe 0 -i build/l.txt -i build/mix.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-15:TP=-1.5:LRA=11" -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart build/race$N.mp4
D=$(python3 -c "print($L/30)"); ffmpeg -v error -y -i build/race$N.mp4 -vf "fps=24/$D,scale=270:-1,tile=8x3" -frames:v 1 build/contact.jpg; ffprobe -v error -show_entries format=duration,size -of csv=p=0 build/race$N.mp4
