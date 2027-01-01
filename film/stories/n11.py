# FIGHT 11, quarter final: Mossy beats Sugar Wings. ONE RULE: every punch makes his gloves bigger. It never stops: a punch sends them into the next ring. Candy land > frozen lake > haunted castle
BL={'A':[4.3],'B':[3.0],'R':[2.6]};TITLE=0;NEXT=('CHERRY BOMB','GOGGLES')
G9='#ffd23e';Z=-1.15;SFX=[];GROW={'B':[]};CO=[];SIZ=[round(1.16+.125*i,3) for i in range(20)];NUM=[2,3,4,5,6,8,10,12,15,18,22,26,30,35,40,50,60,75,90,99]
def HIT(t,kind,**o): # she hits, his gloves grow
    i=len(CO);P_(t,'A',kind,'hit',dmg=.012,**o);GROW['B'].append((t,SIZ[i]));CO.append((t,'x%d'%NUM[i]));SFX.append((t+.02,'pump'))
for k in'AB':mv(k,'z',(0,Z))
mv('A','x',(0,.10),(1.4,.05));mv('B','x',(0,-.02),(1.4,.02));mv('A','y',(0,.04))
RT=lambda a,n,r:(txt(a,a+.95,n,1290,120,G9),txt(a+.06,a+.95,r,1380,64,'#ffffff'))
# 1. candy land: four punches while the rule is said
a=e_(0)+.12;cut(0,'candy',((600,1000,1.14),(620,960,1.04)),(-12,4),(-3,2),auto=0,ease='lin')
for t_,k_ in((.16,'jab'),(.56,'cross'),(.96,'jab'),(1.36,'hook')):HIT(t_,k_)
txt(0,a,'EVERY PUNCH MAKES',1290,86,G9);txt(.3,a,'HIS GLOVES BIGGER',1390,92,'#8dff7a');face('A',0,a,'mad');face('R',.5,3.,'wide');ref(0,.05,-2.15)
c_=s_(1)-.05;cut(a,'candy',((610,960,1.05),(640,920,1.10)),(4,12),(2,-3),auto=0);HIT(a+.16,'cross');HIT(a+.38,'jab')
cut(c_,'candy',((760,720,1.42),(770,740,1.58)),(10,15),(-2,2),who=['B'],fresh=1);mv('B','z',(c_-.001,Z),(c_,-.25));mv('B','x',(c_-.001,.02),(c_,0));face('B',c_,e_(1)+.1,'glee')
b=e_(1)+.04;mv('B','z',(b-.001,-.25),(b,Z));mv('B','x',(b-.001,0),(b,.05));mv('A','x',(b-.001,.05),(b,-.02),(b+.8,-.06));cut(b,'candy',((620,930,1.05),(620,950,1.0)),(-10,8),(-3,3),whip=1,auto=0);face('A',b,b+1.,'mad')
HIT(b+.24,'hook');HIT(b+.46,'body');HIT(b+.66,'cross')
u=b+1.14;face('B',b+.8,u+.3,'mad') # he swings, she flies up, the referee gets it
P_(u,'B','hook','slip',v=2);mv('A','y',(b,.04),(u-.3,.04),(u-.06,.62),(u+.34,.56),(u+.6,.20));mv('A','knee',(u-.3,0),(u-.05,70),(u+.3,60),(u+.5,0))
txt(u,u+.42,'OOPS!',1120,120,'#ffffff');SFX.append((u,'stomp'));ref(u-.01,.05,-2.15);ref(u+.34,-1.5,-2.15);mv('R','rr',(u-.01,0),(u+.34,-2.4));mv('R','y',(u-.01,0),(u+.16,.35),(u+.34,.2));mv('R','piv',(0,1));face('R',u,u+.6,'pain')
# 2. the punch that sends them to the ice
w=u+.60;P_(w,'A','cross','hit',big=1,dmg=.02,word='BRRR!',wy=-420);GROW['B'].append((w,SIZ[len(CO)]));CO.append((w,'x%d'%NUM[len(CO)]));SFX.append((w+.02,'pump'));v=w+.07
cut(v,'ice',((620,980,1.03),(640,940,1.0)),(-20,6),(4,-3),auto=0,ease='out');RT(v,'ROUND 2','FROZEN LAKE');ref(v-.01,-1.5,-2.15);ref(v,.0,-2.15);mv('R','rr',(v-.01,-2.4),(v,0));mv('R','y',(v-.01,.2),(v,0))
mv('B','x',(w,.05),(w+.55,.38),(w+1.0,.08));mv('B','rr',(w,0),(w+.3,.20),(w+.6,-.12),(w+1.,0));mv('A','y',(w,.20),(w+.5,.08));face('B',v,v+.7,'wide');face('R',v,s_(4)+3,'afraid')
q=s_(2)-.03;cut(q,'ice',((410,700,1.5),(410,690,1.66)),(-6,-10),(3,-1),who=['A'],fresh=1);mv('A','z',(q-.001,Z),(q,-.25));mv('A','x',(q-.001,-.06),(q,0));mv('A','y',(q-.001,.08),(q,.02));face('A',q,e_(2)+.9,'mad')
b=e_(2)+.03;mv('A','z',(b-.001,-.25),(b,Z));mv('A','x',(b-.001,0),(b,-.10));mv('A','y',(b-.001,.02),(b,.06));cut(b,'ice',((630,930,1.03),(630,950,.98)),(14,-8),(-3,4),whip=-1,auto=0)
HIT(b+.20,'jab');HIT(b+.36,'cross');HIT(b+.52,'jab');HIT(b+.68,'hook')
u=b+1.22;face('B',b+.85,u+.2,'glee');P_(u,'B','hook','hit',big=1,slow=1.3,dmg=.3,word='THWACK!',wy=-420,wx=0) # this time he gets her
mv('A','piv',(0,0),(u,0),(u+.001,1));mv('A','rr',(u+.02,0),(u+.62,-6.283));mv('A','x',(u,-.10),(u+.3,-.34),(u+.66,-.14));mv('A','y',(u,.06),(u+.3,.5),(u+.66,.12))
q=s_(3)-.02;cut(q,'ice',((770,760,1.3),(780,770,1.42)),(8,13),(-3,1),who=['B'],fresh=1);mv('B','z',(q-.001,Z),(q,-.25));mv('B','x',(q-.001,.08),(q,0));face('B',q,e_(3)+.1,'glee')
mv('A','rr',(q-.001,-6.283),(q,0));mv('A','piv',(q-.001,1),(q,0))
# 3. the haunted castle
b=e_(3)+.02;mv('B','z',(b-.001,-.25),(b,Z));mv('A','x',(b-.001,-.14),(b,-.14));cut(b,'ice',((630,940,1.0),(630,950,.97)),(-8,4),(3,-3),whip=1,auto=0);HIT(b+.20,'cross');w=b+.48;P_(w,'A','upper','hit',big=1,dmg=.02,word='BOO!',wy=-420);GROW['B'].append((w,SIZ[len(CO)]));CO.append((w,'x%d'%NUM[len(CO)]));SFX.append((w+.02,'pump'));v=w+.07
cut(v,'haunted',((620,980,1.0),(620,930,.96)),(-22,2),(4,-2),auto=0,ease='out');RT(v,'ROUND 3','HAUNTED CASTLE');mv('B','y',(w,0),(w+.22,.24),(w+.5,0));mv('B','x',(b,.10),(w,.10),(w+.5,.12));SFX.append((w+.5,'stomp'))
b=s_(4)+.30;HIT(b,'jab');HIT(b+.22,'cross');HIT(b+.44,'hook');mv('A','x',(b,-.14),(b+.5,-.16));mv('R','arm',(b-.3,0),(b-.1,.9),(b+.6,.9),(b+.8,0))
q=s_(5)-.04;cut(q,'haunted',((740,900,1.12),(740,920,1.2)),(6,12),(-3,3),who=['R','B'],fresh=1,auto=0);mv('B','z',(q-.001,Z),(q,-.55));mv('B','x',(q-.001,.12),(q,.02));face('B',q,e_(5)+.1,'pain');mv('B','lean',(q,0),(q+.2,.10),(q+.4,-.04),(q+.6,.12),(e_(5)+.05,0))
q=s_(6)-.03;cut(q,'haunted',((410,700,1.5),(410,680,1.72)),(-6,-10),(2,-3),who=['A'],fresh=1);mv('A','z',(q-.001,Z),(q,-.25));mv('A','x',(q-.001,-.16),(q,0));face('A',q,e_(6),'smug')
# the last one: too much
b=e_(6)+.03;FIN=b+1.55;ZF=-1.5;cut(b,'haunted',((580,960,.94),(620,940,1.02)),(-12,4),(-4,2),auto=0,ease='in',who=['R','A','B'],fresh=1)
for k in'AB':mv(k,'z',(b-.001,-.25 if k=='A' else -.55),(b,ZF))
mv('A','x',(b-.001,0),(b,-.20),(b+.9,-.24),(FIN-.06,-.10));mv('A','y',(b-.001,.06),(b,.20),(b+.8,.42),(FIN,.10));mv('B','x',(b-.001,.02),(b,.12));mv('A','lean',(b,0),(b+.9,-.10),(FIN-.1,.08),(FIN+.2,0));face('A',b,FIN,'mad');face('B',b,FIN,'wide');ref(b-.01,0,-2.15);ref(b,.28,-2.15);mv('R','arm',(b,0),(b+.2,.9),(FIN,.9),(FIN+.3,0))
P_(FIN,'A','cross','hit',big=1,slow=2.2,dmg=.03)
v=s_(7)-.03 # everything stops for a moment: the gloves tremble
GROW['B']+=[(FIN+.03,3.75),(FIN+.50,3.95),(FIN+.95,9.5)];CO+=[(FIN,'x100'),(FIN+.5,'x500'),(FIN+.95,'x1000000')];SFX+=[(FIN+.03,'pump'),(FIN+.5,'pump'),(FIN+.95,'grow'),(FIN+1.12,'stomp')]
m=FIN+.34;cut(m,'haunted',((610,930,.97),(610,910,.94)),(4,-3),(2,-4),auto=0,shake=12,who=['R','A','B'],fresh=1);face('A',m,m+2.,'afraid');mv('A','x',(FIN,-.10),(m,-.12),(FIN+.95,-.14),(FIN+1.35,-1.7));mv('A','y',(FIN+.95,.10),(FIN+1.35,1.1));mv('A','piv',(m-.001,0),(m,1));mv('A','rr',(FIN+.95,0),(FIN+1.35,-3.))
# the count, the winner, the itch
c=s_(8)-.04;cut(c,'haunted',((640,860,1.05),(640,840,1.12)),(3,-6),(2,-2),who=['A','R'],auto=0,fresh=1,nobars=0);ref(c-.01,.28,-2.15);ref(c,.12,-.5);face('R',c+.0,s_(9),'afraid');face('R',wt(8,'WHERE'),s_(9),'wide')
mv('A','z',(c-.001,ZF),(c,0));mv('A','s',(0,1),(c-.001,1),(c,.10));mv('A','x',(c-.001,-1.7),(c,-.35),(e_(8)+.1,.75));mv('A','y',(c-.001,1.1),(c,.62),(e_(8)+.1,1.0));mv('A','rr',(c-.001,-3.),(c,0),(e_(8)+.1,-9))
for w_ in('ONE','TWO'):q=wt(8,w_);mv('R','arm',(q-.12,.95),(q+.03,.45))
mv('R','arm',(q+.3,.45),(q+.5,0))
w=s_(9)-.06;GROW['B']+=[(w-.01,3.3)];cut(w,'haunted',((620,960,.95),(620,940,.99)),(-12,8),(-3,3),who=['R','B'],nobars=1,auto=0,fresh=1);ref(w-.01,.12,-.5);ref(w,-.75,-2.1);mv('B','z',(w-.001,ZF),(w,-.9));mv('B','x',(w-.001,.12),(w,.06));mv('B','y',(w,0),(w+.3,.1),(w+.6,0));face('B',w,s_(10)-.05,'glee');fx('confetti',w,D);txt(w+.05,s_(10)-.1,'WINNER!',330,160,G9)
z_=s_(10)-.05;cut(z_,'haunted',((740,760,1.3),(750,740,1.45)),(6,10),(2,-2),who=['B'],nobars=1,fresh=1);mv('B','z',(z_-.001,-.9),(z_,-.3));mv('B','x',(z_-.001,.06),(z_,0));face('B',z_,D,'bored');mv('B','lean',(z_,0),(z_+.3,.05),(z_+.6,-.05),(z_+.9,.05),(D,0))
txt(z_+.45,D,'WHAT GROWS NEXT?',1290,92,G9);txt(z_+.65,D,'HAIR  EARS  FEET',1385,68,'#ffffff')
COUNT=[(0,FIN+1.5,sorted(CO))];GROW['B'].sort()
