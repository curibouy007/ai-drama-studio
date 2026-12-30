#!/bin/bash
# ./stills.sh long01a 0,1.5,3 : LOOK at build/st_long01a/sheet.jpg before filming (safe while a film is being made)
set -e; T=build/st_$1; mkdir -p $T; rm -f $T/*.jpg; ./scene.sh $1 scene_st_$1.js; node film.mjs still $2 $T scene_st_$1.js
python3 sheet.py $T/sheet.jpg $(echo $2 | tr ',' '\n' | sed "s#.*#$T/s_&.jpg#")
