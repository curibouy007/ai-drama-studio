#!/bin/bash
# EP=n02 ./film2.sh : voices > film in two halves > sound > build/EP.mp4. In the background, about 35 s of work per second of film
set -e; export EP; python3 talk.py $EP; D=$(python3 fight2.py list | python3 -c "import json,sys;print(round(json.load(sys.stdin)['D'],2))"); N=$(python3 -c "print(int($D*30))"); H=$((N/2))
python3 fight2.py film 0 $H build/${EP}_1.mp4 & A=$!; python3 fight2.py film $H $N build/${EP}_2.mp4 & B=$!; cat soundlib.py sfight2.py soundend.py > sound.py; python3 sound.py $D; mv mix.wav build/$EP.wav; wait $A; wait $B
printf "file ${EP}_1.mp4\nfile ${EP}_2.mp4\n" > build/l_$EP.txt; ffmpeg -v error -y -f concat -safe 0 -i build/l_$EP.txt -i build/$EP.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-15:TP=-1.5:LRA=11" -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart build/$EP.mp4; ls -la build/$EP.mp4
