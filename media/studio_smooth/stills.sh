#!/bin/bash
# ./stills.sh ep14 0,2,5,... -> build/sheet.jpg. ALWAYS look before filming
set -e; python3 talk.py episodes/$1.json; cat kit.js build/lines.js $(ls episodes/$1.js 2>/dev/null) director.js tail.js > scene.js; rm -f build/s_*.jpg; node film.mjs still $2; python3 sheet.py build/sheet.jpg $(echo $2 | tr ',' '\n' | sed 's/.*/build\/s_&.jpg/')
