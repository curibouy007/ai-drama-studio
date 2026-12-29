# STRANGE RULE. Every punch makes you say one true thing. The last truth is: and now I fall over.
TITLE=EN[0]+.1;NEXT=('SCALES','GOGGLES');BL={'A':[8.6],'B':[6.1]}
w_=wt(0,'MAKES')-.05
HOOK=[(0,w_,[('EVERY PUNCH',1300,124,'#ffffff')]),(w_,EN[0]+.1,[('MAKES YOU SAY',1230,108,'#ffffff'),('ONE TRUE',1360,140,'#ffd23e'),('THING',1490,140,'#ffd23e')])]
r1,r2,r3,f=EN[1]+.05,EN[5]+.05,EN[9]+.05,EN[12]+.05
SH=[(0,'hit','B',dict(slow=1,big=1,pre=.08,flash=0,word='POW!',wy=430)),(w_,'talk','A',dict(mood='smug')),
(c(1),'round','',dict(line=1,n='ONE')),(r1,'swing','A',dict(P=.3)),(r1+.6,'hit','B',dict(word='POW!',hp=.6)),(c(2,.05),'talk','B',dict(mood='ow')),(c(3),'talk','A',dict(mood='glee')),(c(4),'talk','B',dict(mood='bored')),
(c(5),'round','',dict(line=5,n='TWO')),(r2,'windup','B'),(r2+.4,'jab','B'),(r2+.75,'hit','A',dict(word='WHACK!',hp=.5,big=1)),(c(6,.05),'talk','A',dict(mood='afraid')),(c(7),'stare','B',dict(v='wide',z=2.0)),(c(8),'talk','A',dict(mood='mad')),
(c(9),'round','',dict(line=9,n='THREE')),(r3,'windup','A'),(r3+.45,'jab','A'),(r3+.8,'hit','B',dict(word='KA-BONK!',hp=0,big=1)),(c(10,.05),'talk','B',dict(mood='ow')),(c(11),'stare','A',dict(v='wide',z=2.0)),(c(12),'dizzy','B'),
(f,'fall','B'),(c(13,.08),'lie','B',dict(line=13)),(wt(13,'CHERRY')-.08,'win','A'),(c(14,.35),'bump','',dict(dizzy='B')),(c(15),'talk','B',dict(mood='happy'))]
