# STAKES, quarter final. Best friends who must hit each other: they miss on purpose, he falls over by himself, and then a friendly fist bump knocks him out. The loser gives his dream to the winner (story goes on in fight 13).
TITLE=EN[0]+.05;NEXT=('TRIPLE VISION','LIL TWIG');BL={'A':[7.],'B':[5.2]}
HOOK=[(0,EN[0]+.05,[('HE HAS TO HIT',1290,112,'#ffffff'),('HIS BEST FRIEND',1425,104,'#ffd23e')])]
r1,r2,b=EN[4]+.05,EN[5]+.02,EN[10]+.02
SH=[(0,'freeze','B'),(c(1,.08),'talk','A',dict(mood='afraid')),
(c(2),'round','',dict(line=2,n='ONE')),(c(3),'talk','B',dict(mood='happy',conf=0)),(c(4),'talk','A',dict(mood='happy',conf=0)),(r1,'swing','A',dict(P=.45,md='miss',words=['OOPS!','MISSED!'],wy=345)),(r1+.9,'swing','B',dict(P=.45,md='miss',words=['SORRY!','SO CLOSE!'],wy=345)),
(c(5),'round','',dict(line=5,n='TWO')),(r2,'fall','B',dict(hp=.5)),(c(6,.06),'lie','B',dict(open=1)),(c(7,.08),'talk','A',dict(mood='mad')),
(c(8),'round','',dict(line=8,n='THREE')),(c(9),'talk','B',dict(mood='happy',conf=0)),(c(10,.1),'bump',''),
(b+.25,'hit','B',dict(big=1,pre=.12,word='OOPS!',hp=0)),(b+1.0,'fall','B'),
(c(11,.08),'lie','B',dict(line=11)),(wt(11,'BIG')-.08,'win','A'),(c(12,.2),'lie','B',dict(open=1)),(c(13,.08),'talk','A',dict(mood='happy'))]
