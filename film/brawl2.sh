#!/bin/bash
# EP=n10 ./brawl2.sh : voices > film in two halves > sound > build/EP.mp4 (about 80 s of work per second of film on two cores: start it in the background)
set -e; export EP; python3 talk.py $EP; D=$(python3 brawl.py list | python3 -c "import json,sys;print(round(json.load(sys.stdin)['D'],2))"); N=$(python3 -c "print(int($D*30))"); H=$((N/2))
[ -n "$SOUND" ] || { rm -f build/${EP}_big.mp4 build/${EP}_[12].mp4; python3 brawl.py film 0 $H build/${EP}_1.mp4 & A=$!; python3 brawl.py film $H $N build/${EP}_2.mp4 & B=$!; }
cat soundlib.py sbrawl.py soundend.py > sound.py; python3 sound.py $D; mv mix.wav build/$EP.wav; [ -n "$SOUND" ] || { wait $A; wait $B; }
printf "file ${EP}_1.mp4\nfile ${EP}_2.mp4\n" > build/l_$EP.txt; ffmpeg -v error -y -f concat -safe 0 -i build/l_$EP.txt -i build/$EP.wav -map 0:v -map 1:a -c:v copy -af 'acompressor=threshold=-24dB:ratio=2.6:attack=6:release=160:makeup=4dB,loudnorm=I=-14:TP=-1.5:LRA=8,aresample=48000,alimiter=limit=0.75:level=false:attack=2:release=60' -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart build/$EP.mp4; ls -la build/$EP.mp4
