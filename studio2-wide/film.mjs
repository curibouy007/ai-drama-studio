// node film.mjs still 1,2.5,4 OUTDIR SCENE.js   |   node film.mjs film FROM TO out.mp4 SCENE.js   (frames; 24 fps, 1920x1080)
import {chromium} from 'playwright-core';import http from 'http';import fs from 'fs';import {spawn} from 'child_process';import path from 'path';
const [,,mode,a,b,o,sc]=process.argv,FPS=24,SCN=(mode=='still'?o:sc)||'scene.js';
const mt={'.html':'text/html','.js':'text/javascript','.woff2':'font/woff2'};
const srv=http.createServer((q,r)=>{let u=q.url=='/'?'index.html':q.url;if(u=='/scene.js')u=SCN;const p=path.join(process.cwd(),u);if(!fs.existsSync(p)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':mt[path.extname(p)]||'application/octet-stream'});fs.createReadStream(p).pipe(r)}).listen(0);
const br=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const pg=await br.newPage({viewport:{width:1920,height:1080}});let bad=0;pg.on('console',m=>{if(/error/i.test(m.type())&&!/404/.test(m.text())||/^LOG/.test(m.text()))console.log(m.text())});pg.on('pageerror',e=>{bad=1;console.log('ERR',e.message,(e.stack||'').split('\n').slice(1,4).join(' '))});
await pg.goto('http://localhost:'+srv.address().port+'/');
await Promise.race([pg.waitForFunction('window.ready',null,{timeout:120000}),(async()=>{while(!bad)await new Promise(r=>setTimeout(r,200));process.exit(1)})()]);
const shot=async f=>Buffer.from((await pg.evaluate(f=>{draw(f);return document.getElementById('out').toDataURL('image/jpeg',.93)},f)).split(',')[1],'base64');
const T=Date.now();
if(mode=='still'){for(const t of a.split(','))fs.writeFileSync(`${b||'build'}/s_${t}.jpg`,await shot(Math.round(t*FPS)))}
else{const ff=spawn('ffmpeg',['-y','-v','error','-f','mjpeg','-framerate',String(FPS),'-i','-','-vf','scale=in_range=full:out_range=tv,format=yuv420p','-c:v','libx264','-crf','19','-preset','veryfast','-threads','1',o+'.tmp.mp4'],{stdio:['pipe','inherit','inherit']});
for(let f=+a;f<+b;f++)if(!ff.stdin.write(await shot(f)))await new Promise(r=>ff.stdin.once('drain',r));ff.stdin.end();const c=await new Promise(r=>ff.on('close',r));if(!c)fs.renameSync(o+'.tmp.mp4',o)}
console.log('done',(Date.now()-T)/1000);await br.close();srv.close();process.exit(0);
