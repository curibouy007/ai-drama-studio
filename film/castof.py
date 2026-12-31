# tables of another pair (n04 = Lil Twig and Tusk) for one shot of a story: called by fight2.cast()
import os,sys,pickle
e,f=sys.argv[1:3];me=os.environ['EP']
import shutil
tmp=f'episodes/{e}_words.js';made=not os.path.exists(tmp)
if made:shutil.copy(f'episodes/{me}_words.js',tmp)
os.environ['EP']=e;sys.argv=['x'];src=open('fight2.py').read()
from engine import *
import engine
exec(open('fxlib.py').read());FC={k:F[k]['face'][:2] for k in F}
SHOU={'A2':(GC['A2'][0]+3,GC['A2'][1]+85),'A1':(GC['A1'][0]-72,GC['A1'][1]+88),'B1':(GC['B1'][0]-22,GC['B1'][1]+85),'B2':(GC['B2'][0]+75,GC['B2'][1]+82)};SHOU.update(globals().get('SHO',{}))
LX={k:(lambda c:(float(c.min()),float(c.max())))(np.where((LAY[k][...,3]>128).any(0))[0]) for k in('A1','A2','B1','B2')}
pickle.dump(dict(LAY=dict(LAY),F=dict(F),SHUT=dict(SHUT),GC=dict(GC),FC=FC,SHOU=SHOU,LX=LX,TX=dict(TX),STR={'A':(-120,30)} if e=='n04' else {}),open(f,'wb'))
if made:os.remove(tmp)
