# steps: run phase |cos| touches ground at odd quarter cycles
for k in range(0,12):
    t=(k+.5)/7
    if t<1.5:add(fx,step(150+20*(k%2)),t,.5*(1-.3*t),-.3+.3*t)
add(fx,whoosh(.25,300,1500),.78,.35);add(fx,slam(),1.75,.95)
for a,g,p in[(.55,.28,-.6),(.85,.28,-.5),(1.7,.3,-.5),(2.0,.3,-.4),(1.45,.25,.5),(1.75,.25,.5)]:add(fx,step(95),a,g*1.4,p)
add(fx,slam(),3.0,.35)
for a in(3.1,3.36):add(fx,bp(nz(.16),500,2600)*np.sin(np.pi*T(.16)/.16),a,.22)
add(fx,whoosh(.5,300,1800),7.3,.35)
for a in(8.75,9.35):add(fx,cricket(),a,.35,.3)
for k in range(5):add(fx,pop(300+15*k),9.6+(k+1)*.28,.3,-.4)
for k in range(6):add(fx,rub(),11.06+k*.15,.42,-.3+.15*(k%2))
add(fx,squeak(.16,500,1100),12.25,.25,-.3);add(fx,boing(),12.85,.55,-.2)
add(fx,squeak(),13.86,.4,-.3)
add(fx,whoosh(.3,500,3500),15.3,.45)
add(fx,whoosh(.35),16.42,.5,.5)
for k in range(12):add(fx,pop([262,294,330,349,392,440,494,523,587,659,698,784][k]),16.75+k*.265+.05,.62,[-.3,0,.3][k%3])
for k in range(24):add(fx,step(160),16.6+k*.14,.16)
for k in range(5):add(fx,rub(),20.32+k*.112,.3,.3)
add(fx,squeak(.28,850,1600),21.86,.4,-.2);add(fx,click(),23.75,.9,-.2)
for a,p in((25.0,-.6),(25.2,.6),(25.45,-.6)):add(fx,step(70),a,.8,p);add(fx,np.sin(6.283*np.cumsum(75+12*np.sin(6.283*9*T(.4)))/sr)*np.sin(np.pi*T(.4)/.4)+bp(nz(.4),90,260)*np.sin(np.pi*T(.4)/.4)*.7,a,.3,p)
add(fx,squeak(.2,300,700),25.86,.3,.1);add(fx,whoosh(.35),26.12,.7,.5)
for k in range(7):add(fx,step(150+20*(k%2)),26.4+(k+.3)/7,.42,-.6)
# night bed
amb=lp(nz(D),500)*.02;out=np.ones(N)
tt=np.arange(N)/sr;env=np.where((tt>3)&(tt<7),.3,1);add(fx,amb*env,0,1)
for a in np.arange(.3,3,1.1):add(fx,cricket(),a,.06,.5)
# music
sn_b=[45,0,52,0,45,0,51,50,43,0,50,0,43,0,47,49];sn_m=[0,0,69,72,0,71,0,0,0,0,67,71,0,69,68,0]
seq(0,1.7,150,sn_b,[69,72,76,72]*4,.9)
seq(3.5,7.0,112,[48,0,55,0,52,0,55,0,53,0,57,0,55,0,59,0],[72,76,79,0,76,0,72,74,77,81,0,77,74,0,79,0],.8) # smug; stops dead as the wall is revealed
seq(9.6,13.5,112,sn_b,sn_m,.85)
seq(16.42,20.05,170,[48,55,48,55,53,60,53,60,55,62,55,62,48,55,60,0],[72,76,79,84,77,81,84,81,79,83,86,83,84,88,91,0],.95)
for m in(60,64,67,72):add(mu,pl(m,.9),20.12,.35)
for i,m in enumerate((57,56,55,54)):add(mu,pl(m-12,1.2,1),24.4+i*.4,.55)
seq(26.4,27.2,150,sn_b,[69,72,76,72]*4,.9)
v('safest',3.8,.85);v('easy',20.95,.85);v('scream',15.45,1.0,1.12,45)
