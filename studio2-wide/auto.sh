#!/bin/bash
# muxes and pushes every chapter as soon as it is filmed: ./auto.sh "c d e f g"
L='"a","b"'; for k in $1; do while [ ! -f build/done_$k ]; do sleep 4; done; ./mux.sh $k > build/mux_$k.log 2>&1; L="$L,\"$k\""; python3 state.py "{\"chapters_done\":[$L]}"; ./save.sh "Long story: chapter $k done" >> build/mux_$k.log 2>&1; touch build/pushed_$k; done
