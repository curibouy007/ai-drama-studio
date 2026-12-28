# Never blink. She hits him every time his only eye closes; in round three it is a staring contest, and she blinks first.
TITLE=EN[0]+.05;NEXT=('TRIPLE VISION','MANE EVENT');BL={'A':[4.1],'B':[]}
r1,r2,r3,b=EN[3]+.05,EN[4]+.05,EN[6]+.05,EN[7]+.08
SH=[(0,'hit','B',dict(pre=.13,big=1,word='BONK!',hp=.92,wy=420)),(1.0,'swing','A',dict(P=.3)),(c(1),'talk','B',dict(mood='ow')),(c(2),'talk','A',dict(mood='smug')),
(c(3),'round','',dict(line=3,n='ONE')),(r1,'stare','B',dict(v='wide',blink=.5)),(r1+.72,'hit','B',dict(word='WHACK!',hp=.7)),(r1+1.35,'swing','A',dict(P=.3,hpk='B',hp=.5)),
(c(4),'round','',dict(line=4,n='TWO',dizzy='B')),(r2,'swing','B',dict(md='miss',P=.55)),(r2+.6,'stare','B',dict(blink=.2)),(r2+.95,'jab','A'),(r2+1.25,'hit','B',dict(big=1,word='KA-BONK!',hp=.14)),
(c(5),'talk','B',dict(mood='mad')),(c(6),'round','',dict(line=6,n='THREE',dizzy='B')),(r3,'stare','B',dict(v='wide')),(r3+.6,'stare','A',dict(v='narrow')),(r3+1.1,'stare','B',dict(v='strain',z=3.)),(r3+1.65,'stare','A',dict(v='strain',blink=.42,z=3.)),
(c(7,.05),'talk','B',dict(mood='smug')),(b,'windup','B'),(b+.4,'jab','B'),(b+.75,'hit','A',dict(big=1,word='KA-BOOM!',hp=0)),(b+1.35,'fall','A'),(c(8,.1),'lie','A',dict(line=8)),(wt(8,'BIG')-.08,'win','B'),(c(9),'lie','A',dict(open=1,next=1))]
