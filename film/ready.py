# python3 ready.py 2 "Big Blink" "trick" "second caption line" : film to branch thumptown-videos, log.json to "ready", both pushed
import json,sys,subprocess as sp,os
T=os.environ.get('TRAILER','');T=f' -m "{T}"' if T else '';n,win,trick,line=int(sys.argv[1]),*sys.argv[2:5];R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));V='/tmp/tt-videos';sh=lambda c,d=R:sp.run(c,shell=True,check=True,cwd=d)
sh(f'git fetch -q origin thumptown-videos && (test -d {V} || git worktree add -q -B thumptown-videos {V} origin/thumptown-videos)');J=json.load(open(R+'/log.json'));f=next(x for x in J['fights'] if x['fight']==n);assert f['state']!='posted'
sh('git pull -q --rebase origin thumptown-videos',V);sh(f"cp {R}/film/build/n{n:02d}.mp4 {V}/{f['file']} && git add {f['file']} && git commit -qm 'Fight {n}'{T} && git push -q origin HEAD:thumptown-videos",V)
sec=float(sp.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{V}/{f["file"]}'],capture_output=True,text=True).stdout)
f.update(winner=win,trick=trick,state='ready',seconds=round(sec,1),caption=f['caption_start']+'\n'+line+'\n\n'+os.environ.get('TAGS','#animation #3danimation #boxing #funny #thumptown'));json.dump(J,open(R+'/log.json','w'),ensure_ascii=False,indent=1)
sh(f"git add -A && git commit -qm 'Fight {n} ready'{T} && git pull -q --rebase origin thumptown && git push -q origin HEAD:thumptown");print('ready',f['at'],f['caption'])
