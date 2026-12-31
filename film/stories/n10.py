# STORY 1 (31 Dec 2026): a town where everybody is born with boxing gloves on, so nobody has ever held a hand. Lil Twig tells it; the fight is the climax.
STORY=1;TITLE=999;NEXT=('SUGAR WINGS','MOSSY');CAP['n']='#ffd23e';BL={'A':[2.1,8.3,12.2,33.0],'B':[3.4,14.0,36.5]}
HOOK=[(0,EN[0]+.05,[('EVERYBODY HERE IS BORN',1290,60,'#ffffff'),('WEARING',1375,96,'#ffd23e'),('BOXING GLOVES',1480,96,'#ffd23e')])]
S1,N1,H1=dict(bg='street'),dict(bg='night'),dict(bg='home');W1=wt(0,'BORN')
SH=[(0,'stand','',dict(S1,cast='n04',z=1.02,zz=1.1,show='B')),(W1,'talk','B',dict(S1,cast='n04',mood='bored')),
(c(1,.1),'stand','',dict(S1,who=['A'],x=390,z=1.55,zz=1.7,y=880,show='A',hurt={'A':.5},brow={'A':1.},ang={'A':-.9})),
(c(2),'slip','',dict(S1,P=.95)),
(c(3),'round','',dict(line=3,n='ONE!',cast='n04')) if 0 else (c(3),'swing','A',dict(cast='n04',P=.42,md='hit',words=['POW','BIFF','BAM'])),(wt(3,"THATS") if any(w[2]=='THATS' for w in WORDS) else ST[3]+2.4,'swing','B',dict(cast='n04',P=.42,md='miss',words=['WHOOSH!'])),
(c(4),'stand','',dict(S1,cast='n04',z=1.12,zz=1.24,y=930,hurt={'A':.5},brow={'A':1.},ang={'A':-.8,'B':.6})),
(c(5),'stand','',dict(who=['B'],x=800,z=1.0,zz=1.18,y=960,ang={'B':.8},brow={'B':-.2},hurt={'B':.3})),(wt(5,'SEES')-.1,'stare','B',dict(v='narrow',z=2.5)),
(c(6),'talk','B',dict(mood='mad',bars=1)),
(c(7),'swing','A',dict(P=.48,md='miss',words=['MISS!','MISS!'],wy=380,bars=1)),
(c(8),'swing','A',dict(P=.4,md='miss',words=['MISS!','MISS!'],wy=380,bars=1)),(EN[8]-.35,'hit','A',dict(big=1,word='WHACK!',hp=.25,bars=1)),
(c(9),'sad','B',dict(tear=0)),(c(10),'talk','A',dict(mood='afraid') if 0 else {}),
(c(11),'sad','B',dict(z=1.8)),(c(12),'sad','B',dict(z=2.15,tear=0)),
(c(13),'stand','',dict(z=1.05,zz=1.18,y=940,hurt={'B':.6},ang={'B':-.9},brow={'B':1.,'A':.8})),
(c(14),'talk','A',{}),(c(15),'stare','B',dict(v='wide',z=2.3)),(c(16),'talk','A',dict(mood='smug')),(c(17),'talk','B',dict(mood='happy',conf=0)),
(c(18),'stand','',dict(z=1.2,zz=1.34,y=900,brow={'B':1.,'A':.8})),
(ST[19]-.05,'hit','B',dict(word='BOOP!',hp=0,slow=1,react=1,flash=0)),(EN[19]+.55,'fall','B'),
(c(20,.08),'lie','B',dict(line=20)),(wt(20,'LIL')-.08,'win','A'),
(c(21),'stand','',dict(N1,z=1.0,zz=1.1,show='A',brow={'A':.8,'B':.8})),
(c(22),'bump','',dict(N1)),(c(23),'talk','B',dict(N1,mood='happy',conf=0)),(c(24),'talk','A',dict(N1,mood='smug')),(EN[24]+.12,'bump','',dict(N1))]
