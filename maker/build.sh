#!/bin/bash
# build.sh <dir> <out.mp4> <bpm> <transpose> <dark scenes> ; scene files must be rendered in <dir>/r
set -e; cd "$(dirname "$0")"; python3 mix.py $1 $3 $4 $5; cd $1
ls r/v[0-9]*.mp4 | sort | sed "s/^/file '/;s/$/'/" > list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy pic.mp4
ffmpeg -y -loglevel error -i pic.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart $2
ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,duration -of compact $2; ffmpeg -i $2 -af ebur128=peak=true -f null - 2>&1 | grep -E '^ +(I|Peak):'
