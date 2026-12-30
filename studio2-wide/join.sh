#!/bin/bash
# ./join.sh : seven chapters -> build/long01.mp4 (sound levelled over the whole film, picture small enough for GitHub, under 95 MB)
set -e; cd build; : > j.txt; : > js.txt; for k in a b c d e f g; do echo "file long01${k}_v.mp4" >> j.txt; echo "file long01${k}_mix.wav" >> js.txt; done
ffmpeg -v error -y -f concat -safe 0 -i js.txt -c copy all.wav
M=$(ffmpeg -hide_banner -i all.wav -af loudnorm=I=-14.5:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/{/,/}/p'); echo "$M"
F=$(echo "$M" | python3 -c "import json,sys;d=json.load(sys.stdin);print('loudnorm=I=-14.5:TP=-1.5:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true,aresample=192000,alimiter=limit=0.76:attack=4:release=60:level=false,aresample=48000'%(d['input_i'],d['input_tp'],d['input_lra'],d['input_thresh'],d['target_offset']))")
ffmpeg -v error -y -i all.wav -af "$F" -ar 48000 -c:a aac -b:a 192k all.m4a
X="-c:v libx264 -preset slow -b:v 1840k -maxrate 5000k -bufsize 10000k -pix_fmt yuv420p -tune animation -r 24 -g 48"
ffmpeg -v error -y -f concat -safe 0 -i j.txt $X -pass 1 -an -f null /dev/null
ffmpeg -v error -y -f concat -safe 0 -i j.txt -i all.m4a -map 0:v -map 1:a $X -pass 2 -c:a copy -movflags +faststart long01.mp4; ls -la long01.mp4; echo JOINED
