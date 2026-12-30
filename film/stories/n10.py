# STAKES, quarter final. She sees the future and saw that she loses. She dodges and hits perfectly, always ten seconds ahead, and forgets to look at now.
TITLE=EN[0]+.05;NEXT=('SUGAR WINGS','MOSSY');BL={'A':[7.4],'B':[]};t2=wt(0,'TODAY')
HOOK=[(0,t2-.04,[('SHE SEES',1290,130,'#ffffff'),('THE FUTURE',1430,132,'#ffd23e')]),(t2-.04,EN[0]+.05,[('TODAY',1290,150,'#ffffff'),('SHE LOSES',1440,140,'#ff7a5c')])]
r1,r2,n=EN[2]+.05,EN[4]+.05,EN[10]+.04
SH=[(0,'freeze','B'),(c(1,.08),'talk','B',dict(mood='mad')),
(c(2),'round','',dict(line=2,n='ONE')),(r1,'swing','A',dict(P=.42,md='miss',words=['NOPE!','NOT TODAY!','NOPE!'],wy=345)),(c(3),'talk','B',dict(mood='smug')),
(c(4),'round','',dict(line=4,n='TWO')),(r2,'stare','B',dict(v='wide',z=2.9)),(r2+.4,'swing','A',dict(P=.4,md='miss',words=['NOPE!'],wy=345)),(r2+.8,'hit','A',dict(big=1,word='WHACK!',hp=.25)),(c(5),'talk','A',dict(mood='ow')),(c(6),'talk','B',dict(mood='smug')),
(c(7),'round','',dict(line=7,n='THREE',dizzy='A')),(c(8),'talk','B',dict(mood='smug')),(c(9),'talk','A',dict(mood='smug')),(c(10,.1),'stare','B',dict(v='wide',z=2.6)),
(n,'hit','B',dict(big=1,word='NOW!',hp=0)),(n+.75,'fall','B'),
(c(11,.08),'lie','B',dict(line=11)),(wt(11,'LIL')-.08,'win','A'),(c(12,.25),'bump','',dict(dizzy='B',arm='B'))]
