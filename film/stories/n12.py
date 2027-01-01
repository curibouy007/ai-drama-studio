# FIGHT 12, quarter final: Cherry Bomb beats Goggles. She explodes in 15 seconds: a fuse and a clock from the first second. At zero the rain puts it out, then his own chick lights it again. Under the sea > toy box > rooftop. Referee: Tusk
BL={'A':[2.6,9.2],'B':[2.9,9.0],'R':[2.5,8.9,14.2]};TITLE=s_(1)-.02;NEXT=('BIG GINGER','LIL TWIG')
G9='#ffd23e';RD='#ff5a4a';FU=dict(x=200,y=275,len=235,a=.75,z=e_(7));ZERO=e_(7);TIMER=(ZERO-15.,ZERO,15,e_(9)+.1,(s_(7)-.04,ZERO));SFX=[]
mv('A','hot',(0,0),(.28,0),(.5,.75),(1.9,.55),(3.7,.5),(3.85,.6),(6.0,.6),(6.4,.72),(10.0,.6),(10.9,.75),(13.7,.8),(15.2,1.),(ZERO+.1,1.),(ZERO+.7,.45),(s_(9),.5),(e_(9)+.1,1.),(e_(9)+.2,0))
# 0. one shot: a punch, her face goes red, the fuse burns
cut(0,'sea',((576,890,1.12),(470,700,1.24)),(-10,6),(-3,2),nobars=1,auto=0,ease='io')
mv('A','x',(0,-.02),(2.,.02));mv('B','x',(0,.02),(2.,.03));P_(.24,'B','hook','hit',noh=1,word='BOOP!',wy=150);face('A',.62,s_(1),'mad');face('B',.5,s_(1),'afraid')
fx('fuse',.75,ZERO+.05,k='A',**FU);fx('smoke',.5,s_(1),k='A',x=440,y=470)
txt(0,s_(1)-.04,'SHE EXPLODES IN',1330,92,G9);txt(.35,s_(1)-.04,'15 SECONDS',1440,120,RD)
# 1. under the sea
a=s_(1)-.02;cut(a,'sea',((576,945,.93),(576,900,.99)),(-24,-8),(0,0),thru=.4,ease='out',fresh=1);ref(0,.0,-1.25);txt(a,a+1.25,'ROUND 1',1290,140,G9);txt(a+.1,a+1.25,'UNDER THE SEA',1390,70,'#ffffff')
mv('A','x',(a-.001,.02),(a,-.05));mv('B','x',(a-.001,.03),(a,.05));face('R',a,s_(2)+.5,'afraid');face('A',a,s_(2),'mad');mv('R','arm',(a+.7,0),(a+.95,.8),(s_(2)-.1,.8),(s_(2)+.1,0))
b=s_(2)-.10;cut(b,'sea',((570,820,1.08),(580,790,1.13)),(-8,14),(-2,3));P_(b+.12,'B','jab','hit',dmg=.06);face('B',b+.2,e_(2)+.05,'afraid');face('A',b+.5,e_(2)+.3,'mad')
c_=wt(2,'SORRY');P_(c_+.05,'B','cross','hit',dmg=.06)
b=e_(2)+.02;cut(b,'sea',((570,820,1.06),(570,790,1.12)),(16,-12),(3,-3),whip=1);mv('A','x',(b,-.05),(b+.2,.0));mv('B','x',(b,.05),(b+.2,.02))
P_(b+.20,'A','jab','hit',dmg=.08);P_(b+.40,'A','cross','block');P_(b+.60,'B','jab','slip',v=1);P_(b+.80,'A','hook','hit',dmg=.12,word='BLUB!');P_(b+1.0,'B','cross','hit',dmg=.08,word='BONK!')
c_=s_(3)-.05;cut(c_,'sea',((390,480,1.42),(390,470,1.56)),(6,11),(-3,1),who=['B','A'],fresh=1);face('A',c_,e_(3)+.1,'wide');fx('smoke',c_,e_(3)+.1,k='A')
b=e_(3)+.02;h=b+.62;cut(b,'sea',((576,880,1.06),(600,700,.96)),(-14,8),(-3,4),auto=0,whip=-1,fresh=1);P_(b+.22,'A','jab','hit',dmg=.06);P_(b+.40,'B','hook','block');P_(h,'A','upper','hit',big=1,slow=2.0,dmg=.18,word='SPLASH!')
mv('B','y',(h,0),(h+.35,.36),(h+.85,.44));mv('B','rr',(h+.05,0),(h+.85,.5));fx('smoke',b,s_(4)-.03,k='A')
# 2. the toy box
a=s_(4)-.03;cut(a,'toys',((576,945,.93),(576,900,.99)),(25,8),(0,0),thru=.4,ease='out',fresh=1);mv('B','y',(a-.001,.44),(a,0));mv('B','rr',(a-.001,.5),(a,0));mv('A','x',(a-.001,.0),(a,-.05));mv('B','x',(a-.001,.02),(a,.05));ref(a,0,-1.25);txt(a,a+1.15,'ROUND 2',1290,140,G9);txt(a+.1,a+1.15,'THE TOY BOX',1390,70,'#ffffff')
face('R',a,s_(5),'afraid');mv('R','arm',(a+.3,0),(a+.5,.9),(e_(4)-.1,.9),(e_(4)+.1,0));face('A',a+.7,s_(5),'bored')
b=e_(4)-.10;cut(b,'toys',((590,820,1.02),(560,790,1.08)),(-10,8),(-2,3),fresh=1);j=b+.62;GL=(700,880);HD=(455,540)
fx('chick',b+.05,s_(5),rocket=1,path=[(b+.05,*GL,150,0),(b+.25,760,330,190,-.8),(b+.42,560,250,200,-1.4),(j,*HD,200,-1.9),(j+.18,620,330,200,.6),(j+.34,700,360,200,0)],open=1);P_(j,'B','chick','hit',dmg=.06,word='CHEEP!');face('B',b,j+.4,'wide')
c_=s_(5)-.03;cut(c_,'toys',((775,560,1.5),(775,550,1.65)),(8,14),(3,-1),who=['A','B'],fresh=1);face('B',c_,e_(5)+.1,'afraid')
q1=wt(5,'SORRY');b=q1-.12;cut(b,'toys',((560,820,1.05),(560,790,1.1)),(12,-6),(-2,2),whip=1,fresh=1);q2=q1+.42
fx('chick',b,e_(5)+.25,rocket=1,open=1,path=[(b,900,300,200,-1.2),(q1,455,520,210,-1.7),(q1+.2,180,330,200,1.2),(q2,330,560,210,1.8),(q2+.22,640,180,200,-.4),(q2+.5,800,60,190,0)]);P_(q1,'B','chick','hit',dmg=.06,word='CHEEP!');P_(q2,'B','chick','hit',dmg=.06,word='CHEEP!');face('A',q2+.3,e_(5)+1.4,'mad');fx('smoke',b,s_(6)-.04,k='A')
b=e_(5)+.06;cut(b,'toys',((570,830,1.06),(570,800,1.12)),(-14,10),(3,-4),whip=-1,fresh=1);mv('A','x',(b,-.05),(b+.2,.03));mv('B','x',(b,.05),(b+.2,.03))
P_(b+.20,'A','jab','hit',dmg=.05);P_(b+.36,'A','cross','hit',dmg=.05,word='BIFF!');P_(b+.52,'A','body','hit',dmg=.05);P_(b+.68,'A','hook','hit',dmg=.05,word='BAFF!');h=b+1.02;P_(h,'A','cross','hit',big=1,slow=1.3,dmg=.14,word='KA-POW!')
# 3. the rooftop in the rain
a=s_(6)-.04;cut(a,'rooftop',((576,945,.93),(576,900,.99)),(-26,-8),(0,0),thru=.4,ease='out',fresh=1);mv('A','x',(a-.001,.03),(a,-.05));mv('B','x',(a-.001,.03),(a,.05));txt(a,e_(6)+.05,'ROUND 3',1290,140,G9);txt(a+.1,e_(6)+.05,'ROOFTOP',1390,70,'#ffffff')
q=wt(6,'QUIT')-.1;ref(q,0,-1.25);ref(q+.55,1.9,-1.25);mv('R','rr',(q,0),(q+.2,.2),(q+.55,.25),(ZERO,.25),(ZERO+.01,0));face('R',a,ZERO,'afraid');face('B',a+.5,s_(7),'afraid');fx('smoke',a,s_(7)-.05,k='A')
c3,c2,c1=s_(7)-.04,wt(7,'TWO')-.04,wt(7,'ONE')-.04
cut(c3,'rooftop',((390,480,1.4),(390,470,1.5)),(4,8),(3,2),who=['A'],fresh=1,shake=4);face('A',c3,c2,'mad');fx('smoke',c3,c2,k='A')
cut(c2,'rooftop',((775,560,1.5),(775,550,1.65)),(8,12),(-3,-2),who=['B'],fresh=1,shake=5);face('B',c2,ZERO+.5,'afraid')
cut(c1,'rooftop',((576,900,1.08),(576,870,1.0)),(-6,2),(3,0),who=['A','B'],fresh=1,shake=7);face('A',c1,ZERO,'pain')
# zero: nothing
o_=ZERO+.05;cut(o_,'rooftop',((430,560,1.2),(430,540,1.26)),(2,4),(0,0),who=['B','A'],fresh=1,auto=0);fx('fuse',o_,e_(8)+.60,k='A',**{**FU,'a':-18.,'z':o_+6,'wet':1});fx('smoke',o_,s_(8)-.05,k='A',x=330,y=130);face('A',o_,o_+.42,'wide');face('A',o_+.42,s_(8)+.4,'bored');txt(o_+.05,s_(8)-.1,'PFFT...',1330,130,'#ffffff')
b=s_(8)-.05;cut(b,'rooftop',((740,640,1.32),(700,660,1.2)),(10,2),(-3,2),who=['A','B'],fresh=1,auto=0);face('B',b,e_(8)+.1,'glee');mv('B','y',(b,0),(b+.2,.07),(b+.4,0),(b+.6,.07),(b+.8,0))
m=e_(8)+.04;L_=m+.42;cut(m,'rooftop',((400,350,1.55),(400,370,1.75)),(0,3),(3,-2),who=['B','A'],fresh=1,auto=0);fx('chick',m,s_(9)-.04,match=1,path=[(m,900,60,260,-.3),(m+.36,505,190,260,0),(s_(9),495,190,260,.05)]);fx('fuse',L_+.18,e_(9)+.12,k='A',**{**FU,'a':-6.,'z':e_(9)+.6});face('B',m,e_(9)+.2,'wide')
w=s_(9)-.04;cut(w,'rooftop',((560,800,1.0),(540,720,1.12)),(-4,4),(-2,3),who=['B','A'],fresh=1,auto=0);face('A',w,e_(9)+.15,'glee');fx('chick',w,e_(9)+.10,match=1,path=[(w,560,170,190,0),(w+.3,700,60,190,.5),(w+.5,1100,-200,190,1.2)])
X=e_(9)+.12;HEAL=[(X,'B',-.6)];cut(X,'rooftop',((560,780,.98),(576,760,.90)),(6,-10),(4,-2),who=['B','A'],auto=0,fresh=1,shake=26,ease='out',nobars=1);fx('boom',X,X+1.05,k='A');mv('A','soot',(X-.001,0),(X,.9),(s_(12),.8));mv('B','soot',(X-.001,0),(X,.85))
mv('B','piv',(0,0),(X-.001,0),(X,1));mv('B','rr',(X,0),(X+.9,9.4));mv('B','y',(X,0),(X+.9,2.7));mv('B','x',(X,.05),(X+.9,.35));mv('B','z',(X-.001,0),(X,0))
r_=X+1.0;cut(r_,'rooftop',((420,640,1.28),(420,650,1.36)),(3,8),(2,-1),who=['A'],fresh=1,auto=0,nobars=1);face('A',r_,r_+.5,'wide');face('A',r_+.5,D,'glee');fx('smoke',r_,D,k='A')
# he comes down again; the referee is black too
v=s_(10)-.05;cut(v,'rooftop',((660,1000,.98),(660,960,1.04)),(-6,4),(-2,2),who=['R','B'],fresh=1,auto=0,shake=9);mv('B','piv',(v-.001,1),(v,0));mv('B','rr',(v-.001,9.4),(v,1.46));mv('B','x',(v-.001,.35),(v,-1.15));mv('B','y',(v-.001,2.7),(v,.35),(v+.10,0),(v+.2,.05),(v+.3,0));mv('B','z',(v-.001,0),(v,-1.5));fx('dust',v+.08,v+.7,x=560);SFX.append((v+.08,'stomp'));face('B',v,s_(12)-.05,'out')
ref(v-.01,1.9,-1.25);ref(v,-.12,-1.9);face('R',v,s_(11),'bored');mv('R','arm',(v+.3,0),(v+.5,.9),(s_(11)-.1,.9),(s_(11),0));fx('smoke',v,s_(11),k='R')
w=s_(11)-.05;cut(w,'rooftop',((420,790,1.14),(420,760,1.24)),(-10,8),(-3,3),who=['A'],nobars=1,auto=0,fresh=1);mv('A','arm',(w,0),(w+.2,1),(s_(12)-.06,1),(s_(12)-.05,0));mv('A','y',(w,0),(w+.3,.1),(w+.7,0),(w+1.,.08),(w+1.3,0));fx('confetti',w,D);txt(w+.05,s_(12)-.1,'WINNER!',1330,165,G9)
z_=s_(12)-.05;cut(z_,'rooftop',((700,1130,1.02),(760,1160,1.12)),(6,-4),(-2,2),who=['A','B'],nobars=1,ease='lin',fresh=1,auto=0);mv('A','z',(z_-.001,0),(z_,-2.6));mv('A','x',(z_-.001,-.05),(z_,.05));face('B',z_,D,'dizzy');fx('stars',z_,D,k='B')
fx('chick',z_,D,match=1,path=[(z_,700,1290,190,0),(D,700,1290,190,.1)]);txt(z_+.2,D,'WHICH RING NEXT?',1610,88,G9);txt(z_+.4,D,'JUNGLE  TRAIN  CLOUDS',1700,60,'#ffffff')
