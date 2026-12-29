# SECRET. Something is alive in his glove and she does not know. The smallest one in the ring wins the fight with one scream.
TITLE=EN[1]+.1;NEXT=('BIG GINGER','BIG BLINK');BL={'A':[4.8],'B':[9.4]};BIRD=1
HOOK=[(0,EN[0]+.08,[('SOMETHING IS ALIVE',1330,84,'#ffffff'),('IN HIS GLOVE',1440,124,'#ffd23e')]),(EN[0]+.08,EN[1]+.1,[('SHE DOES',1310,130,'#ffffff'),('NOT KNOW',1445,140,'#ff7a5c')])]
r1,r2,g3,o3=EN[2]+.05,EN[5]+.05,EN[9]+.05,EN[10]+.05
SH=[(0,'peek','B',dict(z=3.0,at=[])),(EN[0]+.05,'talk','A',dict(mood='mad')),
(c(2),'round','',dict(line=2,n='ONE')),(r1,'swing','A',dict(P=.3)),(r1+.6,'hit','B',dict(word='POW!',hp=.7)),(c(3),'talk','A',dict(mood='mad')),(c(4),'talk','B',dict(mood='afraid')),
(c(5),'round','',dict(line=5,n='TWO')),(r2,'windup','A'),(r2+.35,'jab','A'),(r2+.67,'hit','B',dict(word='WHACK!',hp=.3,big=1)),(r2+1.3,'peek','B',dict(z=2.8,at=[.18,.5])),(c(6),'talk','A',dict(mood='bored')),(c(7),'talk','B',dict(mood='smug')),
(c(8),'round','',dict(line=8,n='THREE',dizzy='B')),(c(9),'talk','A',dict(mood='mad')),(g3,'peek','B',dict(z=2.7,at=[.3,.75],wig=0)),(c(10),'talk','A',dict(mood='glee')),
(o3,'peek','B',dict(z=3.0,at=[],wig=0)),(o3+.45,'scream','A',dict(hp=0)),(o3+1.4,'fall','A'),(c(11,.08),'lie','A',dict(line=11,bird=1)),(wt(11,'GOGGLES')-.08,'win','B'),
(c(12,.35),'talk','B',dict(mood='happy')),(c(13),'bump','',dict(dizzy='A'))]
def BIRDY(t,n,q,K): # x, y of its feet from the middle of the glove, width, stretch, beak
    up=lambda a,b:mix(70,-38,ss(a,a+.16,q)*(1-ss(b,b+.14,q)))
    if n=='peek':
        if t<3:y=-26+6*S(t*9)-20*ss(.5,.65,q)*(1-ss(.95,1.1,q))+80*ss(1.45,1.6,q);return 4*S(t*5),y,150,.08*S(t*13),0.
        if q>=0 and abs(t-q-(r2+1.3))<.1:return 0,mix(70,-34,ss(.1,.24,q)*(1-ss(.72,.85,q))),150,.1*S(t*15),1. if .16<q<.34 or .48<q<.66 else 0.
        if abs(t-q-g3)<.1:return 0,mix(70,-72,back(cl((q-.12)/.3))),158,.12*S(t*12)*np.exp(-q*3),1. if .28<q<.46 or .73<q<.91 else 0.
        return 3*S(t*30)*K,-72,158+34*K,.25*K,0.
    if n=='scream':return 4*S(t*70),-74,215,.16+.05*S(t*60),1.
    if n=='bump':return -14,-74-10*abs(S(q*7)),165,.12*S(q*14),1. if q>1.0 and (q*2.2)%1<.35 else 0.
    if t>EN[11]-.3 and n=='talk':return 0,-64-5*abs(S(t*6)),160,.05*S(t*12),0.
    return None
