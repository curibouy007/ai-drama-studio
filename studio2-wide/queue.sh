#!/bin/bash
# films chapters one after the other; a chapter starts when build/ready_X exists
for k in $1; do while [ ! -f build/ready_$k ]; do sleep 3; done; ./film.sh long01$k > build/film_$k.log 2>&1; touch build/done_$k; done
