#!/bin/bash
# like stills.sh but in its own folder, so it can run while a film is being made: ./tstills.sh ep12 1,2,3 -> /tmp/claude-0/st/build/sheet.jpg
set -e; T=/tmp/claude-0/st; mkdir -p $T/build; cp film.mjs sheet.py bungee.woff2 index.html $T/; ln -sfn $PWD/node_modules $T/node_modules
cat kit.js family.js sets.js crowd.js fx.js $(ls episodes/$1_words.js) episodes/$1.js tail.js > $T/scene.js; cd $T; rm -f build/s_*.jpg; node film.mjs still $2; python3 sheet.py build/sheet.jpg $(echo $2 | tr ',' '\n' | sed 's/.*/build\/s_&.jpg/')
