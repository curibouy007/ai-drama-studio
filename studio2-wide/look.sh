#!/bin/bash
# ./look.sh long01a .5 .9 : stills at these fractions of EVERY shot -> build/st_long01a/sheet.jpg
E=$1; shift; ./scene.sh $E scene_st_$E.js; T=$(node cuts.mjs $E "$@") || exit 1; ./stills.sh $E $T; echo $T
