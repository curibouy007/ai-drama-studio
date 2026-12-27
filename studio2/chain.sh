#!/bin/bash
# ./chain.sh FIRST SECOND: waits for FIRST to be finished, keeps its contact sheet, then films SECOND
while pgrep -f "film.sh $1" >/dev/null; do sleep 5; done
cp build/contact.png build/contact_$1.png
./film.sh $2 $(python3 -c "import re;s=open('episodes/$2_words.js').read();print(round(float(re.search(r'NEND=([\d.]+)',s)[1])+$3,1))") > build/film_$2.log 2>&1; cp build/contact.png build/contact_$2.png; touch build/done_$2
