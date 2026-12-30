#!/bin/bash
# ./film.sh long01a : picture only -> build/long01a_v.mp4 (24 fps). Run it in the background, wait for build/long01a_c.jpg
E=$1; ./scene.sh $E scene_st_$E.js; D=$(node cuts.mjs $E D); cp scene_st_$E.js scene_f_$E.js; N=$(python3 -c "print(round($D*24))"); H=$((N/2)); echo "$E $D s $N frames"
node film.mjs film 0 $H build/${E}_1.mp4 scene_f_$E.js & A=$!; node film.mjs film $H $N build/${E}_2.mp4 scene_f_$E.js & B=$!; wait $A $B
printf "file ${E}_1.mp4\nfile ${E}_2.mp4\n" > build/l_$E.txt; ffmpeg -v error -y -f concat -safe 0 -i build/l_$E.txt -c copy build/${E}_v.mp4
ffmpeg -v error -y -i build/${E}_v.mp4 -vf "fps=1,scale=400:-1,tile=8x8" -frames:v 1 build/${E}_c.jpg; echo FILMED $E
