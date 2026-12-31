// node arena.mjs NAME [still] -> lay/arena/NAME/000.jpg ... 240.jpg : the ring seen from yaw -30 to +30 degrees (a quarter degree a picture) + front.png (the ropes before the camera)
import {chromium} from 'playwright-core';import http from 'http';import fs from 'fs';import path from 'path';
const[,,n,st]=process.argv,mt={'.html':'text/html','.js':'text/javascript'};
const srv=http.createServer((q,r)=>{let p=path.join(process.cwd(),q.url=='/'?'index.html':q.url);if(q.url=='/bungee.ttf')p='../bungee.ttf';if(!fs.existsSync(p)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':mt[path.extname(p)]||'application/octet-stream'});fs.createReadStream(p).pipe(r)}).listen(0);
const br=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const pg=await br.newPage({viewport:{width:1152,height:2048}});pg.on('console',m=>m.type()=='error'&&console.log(m.text()));pg.on('pageerror',e=>console.log('ERR',e.message));
await pg.goto('http://localhost:'+srv.address().port+'/');await pg.waitForFunction('window.ready',null,{timeout:60000});await pg.evaluate(n=>load(n),n);const T0=Date.now();
const dir='../lay/arena/'+n;fs.mkdirSync(dir,{recursive:true});
for(const i of st?[32,120,208]:[...Array(241).keys()]){const b=Buffer.from((await pg.evaluate(i=>{draw(i/4-30,i*.24);return document.getElementById('out').toDataURL('image/jpeg',.93)},i)).split(',')[1],'base64');fs.writeFileSync(dir+'/'+String(i).padStart(3,'0')+'.jpg',b)}
fs.writeFileSync(dir+'/front.png',Buffer.from((await pg.evaluate(()=>{draw(0,0,1);return document.getElementById('out').toDataURL('image/png')})).split(',')[1],'base64'));console.log(n,(Date.now()-T0)/1000,'s');await br.close();srv.close();
