# python3 art.py -> build/boxbux_profile.png and build/boxbux_youtube_banner.png
import subprocess,os
s=open('scene.mjs').read()
s=s.replace("window.ready=1}","window.ready=1;window.art=(w,h,mode)=>{R.setSize(w,h,false);out.width=w;out.height=h;sc.children.forEach(o=>o.visible=!!o.isLight&&o!==lavaL);const c=new T.PerspectiveCamera(30,w/h,1,80);sun.position.set(-5,9,14);sun.target.position.set(0,0,0);const P=mode?[[-4.6,0,.1],[-2.75,0,-.08],[-.92,0,.06],[.92,0,-.06],[2.75,0,.1],[4.6,0,-.1]]:[[0,.45,.08],[-.72,-.75,.12],[.72,-.75,-.1]],I=mode?[0,1,2,3,4,5]:[0,4,5];I.forEach((i,k)=>{const b=boxes[i];b.G.visible=true;b.G.position.set(P[k][0],P[k][1]+(mode?-1.35:0),mode?0:(k?.4:-.3));b.G.rotation.set(0,0,P[k][2]);b.G.scale.setScalar(mode?1.25:k?1.05:1.35);b.f.material.map=b.F.happy;b.f.material.needsUpdate=true});c.position.set(0,.1,mode?19.5:7.9);c.lookAt(0,mode?0:.02,0);R.render(sc,c);g.drawImage(R.domElement,0,0);if(mode){txt('BOXBUX LEAGUE',w/2,h/2-125,150,'#ffdf4d');txt('6 BOXES. LAVA. A NEW RACE EVERY DAY.',w/2,h/2-20,50)}return out.toDataURL('image/png')}}",1)
open('art_tmp.mjs','w').write(s)
f=[('for(const [w,h,m,f] of [[1000,1000,0,"profile"],[2560,1440,1,"youtube_banner"]])fs.writeFileSync("build/boxbux_"+f+".png",Buffer.from((await pg.evaluate(([w,h,m])=>art(w,h,m),[w,h,m])).split(",")[1],"base64"));' if l.startswith("if(mode=='len')") else l) for l in open('film.mjs').read().split('\n') if not l.startswith('else{const e=')]
open('art_film.mjs','w').write('\n'.join(f))
subprocess.run('npx esbuild art_tmp.mjs --bundle --minify --outfile=bundle.js --log-level=error && node art_film.mjs x 0 0 n',shell=True)
os.remove('art_tmp.mjs');os.remove('art_film.mjs')
