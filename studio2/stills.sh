#!/bin/bash
# ./stills.sh ep02 0,1.5,3,...   -> build/sheet.jpg (4 per row). ALWAYS look at these before filming
set -e; cat kit.js family.js sets.js crowd.js fx.js $(ls episodes/$1_words.js 2>/dev/null) episodes/$1.js tail.js > scene.js; rm -f build/s_*.jpg; node film.mjs still $2
python3 sheet.py build/sheet.jpg $(echo $2 | tr ',' '\n' | sed 's/.*/build\/s_&.jpg/')
