#!/bin/bash
# EP=n11 ./sh.sh 0 12 .35 : two sheets at once (build/b1.jpg first half, build/b2.jpg second half)
m=$(python3 -c "print(($1+$2)/2)"); python3 brawl.py sheet $3 $1 $m 10 build/b1.jpg & python3 brawl.py sheet $3 $m $2 10 build/b2.jpg & wait
