import json,sys
n,theme,h1,h2,n1,n2=sys.argv[1:7]
d=json.load(open(f'races/race{n}.json'));d.update(theme=theme,hook=[h1,h2],next=[n1,n2]);json.dump(d,open('race.json','w'));print('ok')
