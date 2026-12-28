#!/bin/bash
# SZ=540,960 ./stills.sh look 0,1,2
set -e; mkdir -p build; rm -f build/s_*; cat hero.js fighters.js arena.js $(ls episodes/$1_words.js 2>/dev/null) episodes/$1.js > scene.js; node film.mjs still $2
