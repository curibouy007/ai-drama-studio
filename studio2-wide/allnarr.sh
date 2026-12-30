for k in ${1:-a b c d e f g}; do python3 narr.py long01$k v; done > build/narr.log 2>&1; echo ok >> build/narr.log
