#!/bin/bash
# ./shots.sh ep17 .6 [0,5,9]: one still of every shot (or only these) in its own folder -> /tmp/claude-0/sh_ep17/build/sheet1.jpg, sheet2.jpg ... (12 each)
set -e; T=/tmp/claude-0/sh_$1; mkdir -p $T/build; cp shots.mjs bungee.woff2 index.html $T/; ln -sfn $PWD/node_modules $T/node_modules
cat kit.js family.js sets.js crowd.js fx.js episodes/$1_words.js episodes/$1.js tail.js > $T/scene.js; P=$PWD; cd $T; rm -f build/*.jpg; node shots.mjs $2 $3; n=1; cat build/list.txt | tr ' ' '\n' | xargs -n 12 | while read l; do python3 $P/sheet.py build/sheet$n.jpg $l; n=$((n+1)); done
