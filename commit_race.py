# python3 commit_race.py N : after a race is filmed and checked, write its result into the season (run once per race)
import json,sys
n=int(sys.argv[1]);d=json.load(open(f'races/race{n}.json'));L=json.load(open('log.json'))
assert not any(r['race']==n for r in L['races']),'already in the log'
before=L['races'][-1]['total'] if L['races'] else [0]*6
gain=[0]*6
for p,i in enumerate(d['place']):gain[i]=d['pay'][p]+d['bux'][i]
nm=[c['name'] for c in d['cast']]
L['races'].append(dict(race=n,file=f'race{n}.mp4',mods=d['mods'],format=d.get('fmt') or d.get('mode','lava'),theme=json.load(open('race.json'))['theme'],seed=d['seed'],winner=nm[d['place'][0]],place=[nm[i] for i in d['place']],gain=gain,total=[a+b for a,b in zip(before,gain)],secs=round(len(d['fr'])/30+(0 if d.get('notable') else 2.6),1),lead_changes=d['leadCh'],status='ready',title='',caption='',posts={},metrics={}))
json.dump(L,open('log.json','w'),indent=1);print(dict(zip(nm,L['races'][-1]['total'])))
