# python3 state.py '{"status":"..."}' : merges into "long_test" in ../log.json, keeps the rest of the file as it is
import json,sys,re
p='../log.json';s=open(p).read();d=json.loads(s);m=re.search(r'\n( +)"',s);ind=len(m[1]) if m else 1
d.setdefault('long_test',{}).update(json.loads(sys.argv[1]));o=json.dumps(d,ensure_ascii=False,indent=ind)
open(p,'w').write(o+('\n' if s.endswith('\n') else ''))
