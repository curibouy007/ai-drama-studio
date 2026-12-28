# She sees the future: every punch is called before it comes. Then she sees the ceiling, and he thinks it is hers.
TITLE=EN[0]+.05;NEXT=('LIL TWIG','TUSK');BL={'A':[],'B':[4.4,11.]}
r2,r3,b=EN[5]+.05,EN[7]+.05,EN[10]+.08;l=wt(4,'LEFT')
SH=[(0,'hit','B',dict(pre=.13,big=1,word='FWUMP!',hp=.9,wy=420)),(1.0,'swing','A',dict(P=.3)),(c(1),'talk','B',dict(mood='mad')),(c(2),'talk','A',dict(mood='smug')),
(c(3),'round','',dict(line=3,n='ONE')),(l-.08,'swing','B',dict(md='miss',P=wt(4,'RIGHT')-l)),(EN[4]+.42,'jab','A'),(EN[4]+.75,'hit','B',dict(word='WHAP!',hp=.62)),
(c(5),'round','',dict(line=5,n='TWO',dizzy='B')),(r2,'stare','A',dict(v='wide',z=2.9)),(r2+.45,'swing','B',dict(md='miss',P=.5,words=['NOPE!','NOPE!'])),(r2+1.05,'swing','A',dict(P=.3,hpk='B',hp=.2)),
(c(6),'talk','B',dict(mood='mad')),(c(7),'round','',dict(line=7,n='THREE',dizzy='B')),(r3,'stare','A',dict(v='strain',z=3.1)),(c(8),'talk','A',dict(mood='afraid')),
(c(9),'talk','B',dict(mood='happy')),(c(10),'talk','A',dict(mood='smug')),(b,'windup','A'),(b+.3,'jab','A'),(b+.62,'hit','B',dict(big=1,word='KA-BOOM!',hp=0)),(b+1.22,'fall','B'),
(c(11,.1),'lie','B',dict(line=11)),(wt(11,'TRIPLE')-.08,'win','A'),(c(12),'lie','B',dict(open=1,next=1))]
