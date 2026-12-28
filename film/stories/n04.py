# He is so big that the pain needs three rounds to arrive. Then all of it arrives at once.
TITLE=EN[0]+.05;NEXT=('UNO','SUGAR WINGS');BL={'A':[4.],'B':[]}
r1,r2,o=EN[2]+.05,EN[4]+.05,ST[9];col=(120,120,130)
SH=[(0,'hit','B',dict(pre=.13,big=1,word='POW!',react=0,wy=400)),(.95,'swing','A',dict(P=.3,md='bored')),(c(1),'talk','B',dict(mood='bored')),
(c(2),'round','',dict(line=2,n='ONE')),(r1,'swing','A',dict(P=.24,md='bored')),(r1+1.0,'hit','B',dict(react=0,word='WHACK!')),(r1+1.45,'talk','A',dict(mood='mad')),(c(3),'talk','B',dict(mood='bored')),
(c(4),'round','',dict(line=4,n='TWO')),(r2,'windup','A'),(r2+.4,'jab','A'),(r2+.72,'hit','B',dict(big=1,react=0,word='KA-BONK!')),(c(5),'talk','B',dict(mood='bored')),(c(6),'talk','A',dict(mood='smug')),
(c(7),'round','',dict(line=7,n='THREE')),(c(8),'talk','B',dict(mood='happy2')),(o-.1,'hit','B',dict(ghost=1,word='POW!',hp=.75,flash=0)),(o+.42,'hit','B',dict(ghost=1,word='WHACK!',hp=.5,wx=-150,flash=0)),(o+.92,'hit','B',dict(ghost=1,word='KA-BONK!',hp=.2,wy=700,flash=0)),(o+1.42,'hit','B',dict(ghost=1,big=1,word='KA-BOOM!',hp=0)),(EN[9]+.18,'fall','B'),
(c(10),'talk','A',dict(mood='smug')),(c(11,.1),'lie','B',dict(line=11)),(wt(11,'LIL')-.08,'win','A'),(c(12),'lie','B',dict(open=1,next=1))]
