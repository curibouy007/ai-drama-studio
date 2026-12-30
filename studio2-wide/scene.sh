#!/bin/bash
# ./scene.sh long01a out.js : puts the page script together
cat kit.js family.js sets.js crowd.js long01_set.js episodes/$1_words.js episodes/$1.js tail.js | sed 's/antialias:true/antialias:false/' > $2
