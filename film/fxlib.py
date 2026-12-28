# effects shared by all fights: sleeves, sweat, dust, speed lines, POW bubbles, stars, confetti
def capsule(o,X,Y,p0,p1,r,col):
    dx,dy=p1[0]-p0[0],p1[1]-p0[1];L=np.hypot(dx,dy)+1e-3;ux,uy=dx/L,dy/L;u=(X-p0[0])*ux+(Y-p0[1])*uy;v=-(X-p0[0])*uy+(Y-p0[1])*ux;d=np.hypot(u-cl(u,0,L),v);e=1/max(.3,X[0,1]-X[0,0]);m=cl((r-d)*e+.5);n=cl(1-(v/r)**2)**.5;f=.95+.035*S(u*.16+.9*S(v*.05+u*.02))+.03*S(u*.053+2)-.10*np.exp(-u/26.)*(u>0)
    cc=(col*(.25+.95*(n*.8+.2*cl(.5-v/r*.5))[...,None]))*f[...,None];return o*(1-m[...,None])+cc*m[...,None]
def tex(side):
    x0,x1,y0,y1=CLOTH_[side];p=engine.LAY[side][y0:y1,x0:x1,:3].astype(np.float32);p=np.hstack([p,p[:,::-1]]);p=np.vstack([p,p[::-1]]);m=p.reshape(-1,3).mean(0);return np.clip(m+(p-cv2.GaussianBlur(p,(0,0),18))*globals().get('TEXK',{}).get(side,1.5)+(cv2.GaussianBlur(p,(0,0),18)-m)*.1,0,255)
TX={k:tex(k) for k in('A','B')}
def sleeve(o,X,Y,p0,p1,r0,r1,side,bendy=0.):
    # an arm in the fighter's own cloth, with an elbow; r0 at the shoulder, r1 at the wrist
    p0,p1=np.array(p0,float),np.array(p1,float);d=p1-p0;n=np.array([-d[1],d[0]])/(np.hypot(*d)+1e-3);n=n if n[1]>0 else -n;P=[p0+(d*k)+n*bendy*4*k*(1-k) for k in np.linspace(0,1,9)]
    best=np.full(X.shape,1e9,np.float32);U=np.zeros_like(best);V_=np.zeros_like(best);RR=np.ones_like(best);acc=0.
    for i in range(8):
        a,b=P[i],P[i+1];e=b-a;L=np.hypot(*e)+1e-3;e=e/L;u=(X-a[0])*e[0]+(Y-a[1])*e[1];uc=cl(u,0,L);v=-(X-a[0])*e[1]+(Y-a[1])*e[0];ds=np.hypot(u-uc,v);k=(i+uc/L)/8;rr=mix(r0,r1,k)*(1+.03*S((acc+uc)*.06)+.015*S((acc+uc)*.27+1));q=ds-rr;m=q<best;best=np.where(m,q,best);U=np.where(m,acc+uc,U);V_=np.where(m,np.where(u!=uc,np.sign(v)*ds,v),V_);RR=np.where(m,rr,RR);acc+=L
    e=1/max(.3,X[0,1]-X[0,0]);m=cl(-best*e+.5)*ss(2,46,U);n_=cl(1-(V_/RR)**2)**.5;t=TX[side];c=cv2.remap(t,((U*.9)%(t.shape[1]-1)).astype(np.float32),((V_*.9+400)%(t.shape[0]-1)).astype(np.float32),cv2.INTER_LINEAR)
    fold=1+.05*S(U*.10+1.6*S(V_*.045+U*.012))*n_+.025*S(U*.23+V_*.06);sh=(.34+.78*(n_*.75+.25*cl(.5-V_/RR*.5)))*fold;return o*(1-m[...,None])+cl(c*sh[...,None],0,255)*m[...,None]
def sweat(o,a,x,y,sg,z,n=26):
    if a<0 or a>.75:return o
    u=o.clip(0,255).astype(np.uint8).copy()
    for i in range(n):
        an=-.9+1.9*rnd(i*3);v=(420+900*rnd(i*7))*z/1.8;vx,vy=sg*v*C(an),v*S(an)-260;px=x+vx*a;py=y+vy*a+900*a*a;R0=(3+9*rnd(i*5))*z/1.8*(1-a*.6);sp=np.hypot(vx,vy+1800*a);L=max(1.2,min(3.6,sp/420));ang=np.degrees(np.arctan2(vy+1800*a,vx))
        cv2.ellipse(u,(int(px),int(py)),(max(1,int(R0*L)),max(1,int(R0))),ang,0,360,(255,240,222),-1,cv2.LINE_AA);cv2.circle(u,(int(px-R0*.4),int(py-R0*.4)),max(1,int(R0*.4)),(255,255,255),-1,cv2.LINE_AA)
    return mix(o,u.astype(np.float32),.9*(1-ss(.45,.75,a)))
def ringdust(o,a,x,y,z):
    if a<0 or a>.7:return o
    R0=(60+700*ss(0,1,a/.5)**.6)*z;d=np.hypot((uu-x)/R0,(vv-y)/(R0*.22));return mix(o,np.array([215,205,220.]),(np.exp(-((d-1)/.32)**2)*.5*(1-a/.7))[...,None])
def fistside(o,X,Y,side,gx,gy,blur=0):
    # a glove on a sleeve coming in from the left (A) or right (B)
    if side=='A':o=sleeve(o,X,Y,(gx-760,gy+150),(gx-96,gy+8),92,58,'A',46);px,py=rot((X-gx)*.92,(Y-gy)*.92,0,0,.72);q=samp(LAY['A1'],px+262,py+812)
    else:o=sleeve(o,X,Y,(gx+760,gy+150),(gx+98,gy+10),100,64,'B',46);px,py=rot((X-gx)*.96,(Y-gy)*.96,0,0,-.62);q=samp(LAY['B2'],px+935,py+848)
    if blur:q=cv2.blur(q,(blur,1))
    return over(o,q)
def lines(o,fi,cx,cy,k=.55,r0=430):
    a=np.arctan2(vv-cy,uu-cx);r=np.hypot(uu-540,(vv-900)*.62);w=S(a*37+fi*1.9)*S(a*23-fi*2.7);return mix(o,255.,(cl((w-.62)*4)*cl((r-r0)/260)*k)[...,None])
def pow_(o,q,s_,x,y,sz=92,col=(40,60,235),tc='#ffd23e'):
    if not 0<=q<.62:return o
    s=float(back(cl(q/.12)));al=1-cl((q-.5)/.12);n=len(s_);pts=np.array([[x+(1 if j%2 else 1.45+.25*rnd(j))*(24*n+22)*s*sz/92*C(j*np.pi/14)*1.3,y+(1 if j%2 else 1.45+.25*rnd(j))*105*s*sz/92*S(j*np.pi/14)] for j in range(28)]);u=o.clip(0,255).astype(np.uint8).copy();pi=(pts*16).astype(np.int32);cv2.fillPoly(u,[pi],col,cv2.LINE_AA,4);cv2.polylines(u,[pi],True,(20,14,18),14,cv2.LINE_AA,4);return mix(o,text(u.astype(np.float32),s_,x,y,sz,tc,max(.2,s)),al)
def stars(o,t,sx0,sy0,rx,ry,z,n=5):
    u=o.clip(0,255).astype(np.uint8).copy()
    for i in range(n):
        a=t*4.4+i*6.2832/n;x,y=sx0+rx*C(a),sy0+ry*S(a);sz=(26+9*S(a))*z/1.6;pts=np.array([[x+sz*(1 if j%2==0 else .46)*S(j*np.pi/5+t*2+i),y-sz*(1 if j%2==0 else .46)*C(j*np.pi/5+t*2+i)] for j in range(10)]);pi=(pts*16).astype(np.int32);cv2.fillPoly(u,[pi],(60,205,255),cv2.LINE_AA,4);cv2.polylines(u,[pi],True,(20,90,190),3,cv2.LINE_AA,4)
    return u.astype(np.float32)
def confetti(o,q):
    u=o.clip(0,255).astype(np.uint8).copy();cc=[(62,210,255),(190,110,255),(255,190,80),(120,235,140),(70,90,250)]
    for i in range(90):
        x=(rnd(i)*1080+60*S(q*3+i));y=-80+(q*(420+330*rnd(i*3))-500*rnd(i*7)+200)
        if 0<y<1920:r=cv2.boxPoints(((float(x),float(y)),(12+14*rnd(i*5),float(8+16*abs(S(q*6+i)))),float(q*200+i*40)));cv2.fillPoly(u,[r.astype(np.int32)],cc[i%5],cv2.LINE_AA)
    return u.astype(np.float32)
