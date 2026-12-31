#!/bin/bash
# ./race.sh N "mod,mod,.." THEME "HOOK 1" "HOOK 2" LAVA  -> build/raceN.mp4 + build/contact.jpg (about 4 minutes, run with a 10 minute timeout)
set -e; exec 9>/tmp/boxbux.lock; flock -n 9 || { echo 'another race is being filmed'; exit 3; }; N=$1; case "$2" in ring|tiles|dig|rain|split|smash) node games.mjs $N $2 ${TRIES:-200} ${LAYOUT:-0};; *) node sim.mjs $N "$2" 150 ${6:-23};; esac
python3 - <<P
import json
L=json.load(open('log.json'));r=[x for x in L['races'] if x['race']<$N];json.dump({'before':r[-1]['total'] if r else [0]*6},open('season.json','w'))
P
python3 prep.py $N $3 "$4" "$5" "${NEXT:-NEXT: ROUND $((N+1))}" "FOLLOW YOUR BOX!"
./film.sh $N 2>&1 | grep -v 404; cp build/contact.jpg build/contact$N.jpg
