# STAKES. He has never hit anybody, today he has to. He says sorry for two rounds; one tiny tap sends her into the ceiling lights.
TITLE=EN[1]+.1;NEXT=('CHERRY BOMB','TANGERINE TANK');BL={'A':[7.],'B':[4.6,12.1]}
HOOK=[(0,EN[0]+.08,[('HE HAS NEVER',1290,116,'#ffffff'),('HIT ANYBODY',1425,128,'#ffd23e')]),(EN[0]+.08,EN[1]+.1,[('TODAY',1290,150,'#ffffff'),('HE HAS TO',1440,140,'#ff7a5c')])]
r1,r2,t0=EN[3]+.05,EN[6]+.05,EN[11]+.05
SH=[(0,'freeze','B'),(EN[0]+.05,'swing','A',dict(P=.45,md='miss',words=['WHOOSH!','WHIFF!'])),(c(2),'talk','B',dict(mood='afraid')),
(c(3),'round','',dict(line=3,n='ONE')),(r1,'swing','A',dict(P=.42,md='miss',words=['MISS!','OOPS!','NOPE!'])),(c(4),'talk','B',dict(mood='afraid')),(c(5),'talk','A',dict(mood='mad')),
(c(6),'round','',dict(line=6,n='TWO')),(r2,'windup','A'),(r2+.35,'jab','A'),(r2+.65,'hit','B',dict(word='WHACK!',hp=.45,big=1)),(c(7),'talk','A',dict(mood='mad')),(c(8),'talk','B',dict(mood='ow')),
(c(9),'round','',dict(line=9,n='THREE',dizzy='B')),(c(10),'talk','A',dict(mood='smug')),(c(11),'talk','B',dict(mood='afraid')),
(t0,'hit','A',dict(slow=1,react=0,word='boop',flash=0,wy=560)),(t0+.95,'launch','A',dict(hp=0)),(c(12),'talk','B',dict(mood='afraid')),(EN[12]+.1,'fall','A',dict(drop=1)),
(c(13,.06),'lie','A',dict(line=13)),(wt(13,'MOSSY')-.08,'win','B'),(c(14,.35),'bump','',dict(dizzy='A')),(c(15),'talk','B',dict(mood='happy'))]
