# He needs only one punch. She can fly. In the end it does take only one punch: hers.
TITLE=EN[0]+.05;NEXT=('STORMY','MOSSY');BL={'A':[],'B':[3.,9.]}
r1,r2,r3,b=EN[2]+.05,EN[4]+.05,EN[6]+.05,EN[7]+.08
SH=[(0,'hit','A',dict(pre=.13,big=1,word='SMACK!',hp=.9,wy=400)),(1.0,'swing','B',dict(P=.3)),(c(1),'talk','A',dict(mood='mad')),
(c(2),'round','',dict(line=2,n='ONE')),(r1,'swing','A',dict(md='fly',P=.7,words=['WHIFF!'])),(c(3),'talk','B',dict(mood='smug')),
(c(4),'round','',dict(line=4,n='TWO')),(r2,'swing','A',dict(md='fly',P=.45,words=['MISS!','NOPE!'],land=1)),(r2+.95,'jab','B'),(r2+1.25,'hit','A',dict(word='WHACK!',hp=.55)),(r2+1.85,'swing','B',dict(P=.3,hpk='A',hp=.2)),
(c(5),'dizzy','A'),(c(6),'round','',dict(line=6,n='THREE',dizzy='A')),(r3,'swing','A',dict(md='fly',P=.6,words=['WHOOSH!'])),(c(7),'talk','B',dict(mood='happy')),
(b,'windup','B'),(b+.35,'jab','B'),(b+.68,'hit','A',dict(big=1,word='KA-BOOM!',hp=0)),(b+1.28,'fall','A'),(c(8,.1),'lie','A',dict(line=8)),(wt(8,'SUGAR')-.08,'win','B'),(c(9),'lie','A',dict(open=1,next=1))]
