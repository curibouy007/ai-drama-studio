#!/bin/bash
# EP=n01 ./film.sh   voices > film in two halves (about 12 minutes for 30 s) > sound > build/EP.mp4. Start it in the background and wait for it.
set -e; export EP; python3 talk.py $EP; D=$(python3 -c "import re;print(round(float(re.search(r'EN=\[.*?([\d.]+)\],WHO',open('episodes/$EP'+'_words.js').read())[1])+1.7,2))"); N=$(python3 -c "print(int($D*30))"); H=$((N/2))
python3 fight.py film 0 $H build/p1.mp4 & A=$!; python3 fight.py film $H $N build/p2.mp4 & B=$!; cat soundlib.py sfight.py soundend.py > sound.py; python3 sound.py $D; wait $A; wait $B
printf "file p1.mp4\nfile p2.mp4\n" > build/l.txt; ffmpeg -v error -y -f concat -safe 0 -i build/l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-15:TP=-1.5:LRA=11" -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart build/$EP.mp4; ls -la build/$EP.mp4
