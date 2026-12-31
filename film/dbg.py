import sys;ts=[float(x) for x in sys.argv[2].split(',')];sys.argv=['x','none']
src=open('brawl.py').read().split("if __name__=='__main__':\n    cv2.setNum")[0];exec(src)
for t in ts:
    r=[]
    for k in'ABR':p,g,wx,wy,rr,s,wz,fl=pose(k,t,[]);r.append(f'{k} x{wx:.2f} y{wy:.2f} rr{rr:.2f} s{s:.2f} z{wz:.2f}')
    print(t,CUT and cam(t)[0]['ar'],' | '.join(r))
