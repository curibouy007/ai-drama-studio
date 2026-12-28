#!/bin/bash
# SZ=1080,1080 ./stills.sh brand 0,0.034
set -e; rm -f build/s_*; cat kit.js family.js ring.js $(ls episodes/$1_words.js 2>/dev/null) episodes/$1.js tail.js > scene.js; rm -f build/s_*.jpg; node film.mjs still $2; ls build
