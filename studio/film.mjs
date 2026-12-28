import {chromium} from 'playwright-core';import http from 'http';import fs from 'fs';import {spawn} from 'child_process';import path from 'path';
const [,,mode,a,b,o]=process.argv;
const mt={'.html':'text/html','.js':'text/javascript','.woff2':'font/woff2'};
const srv=http.createServer((q,r)=>{const p=path.join(process.cwd(),q.url=='/'?'index.html':q.url);if(!fs.existsSync(p)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':mt[path.extname(p)]||'application/octet-stream'});fs.createReadStream(p).pipe(r)}).listen(0);
const br=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const pg=await br.newPage({viewport:{width:1280,height:1280}});pg.on('console',m=>/error/i.test(m.type())&&console.log(m.text()));pg.on('pageerror',e=>console.log('ERR',e.message));
await pg.addInitScript(s=>{window.SZ=s},(process.env.SZ||'1080,1920').split(',').map(Number));await pg.goto('http://localhost:'+srv.address().port+'/');await pg.waitForFunction('window.ready',null,{timeout:60000});
const shot=async f=>Buffer.from((await pg.evaluate(f=>{draw(f);return document.getElementById('out').toDataURL('image/jpeg',.93)},f)).split(',')[1],'base64');
const T=Date.now();
if(mode=='still'){for(const t of a.split(','))fs.writeFileSync(`build/s_${t}.jpg`,await shot(Math.round(t*30)))}
else{const ff=spawn('ffmpeg',['-y','-v','error','-f','mjpeg','-framerate','30','-i','-','-vf','scale=in_range=full:out_range=tv,format=yuv420p','-c:v','libx264','-crf','20','-preset','veryfast','-threads','1',o+'.tmp.mp4'],{stdio:['pipe','inherit','inherit']});
for(let f=+a;f<+b;f++)if(!ff.stdin.write(await shot(f)))await new Promise(r=>ff.stdin.once('drain',r));ff.stdin.end();const c=await new Promise(r=>ff.on('close',r));if(!c)fs.renameSync(o+'.tmp.mp4',o)}
console.log('done',(Date.now()-T)/1000);await br.close();srv.close();
