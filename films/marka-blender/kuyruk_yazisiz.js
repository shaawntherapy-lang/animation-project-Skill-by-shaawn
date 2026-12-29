// node kuyruk.js ilkKare sonKare parca toplam : yalnız son bölümü kare kare çeker
const{chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');const D='/home/user/senfoni/film',[A,B,I,M]=process.argv.slice(2).map(Number);fs.mkdirSync('/home/user/senfoni/kf_yazisiz',{recursive:true});
(async()=>{const s=http.createServer((q,r)=>{const f=path.join(D,decodeURIComponent(q.url.split('?')[0]));if(!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':{'.html':'text/html','.js':'text/javascript','.png':'image/png','.jpg':'image/jpeg','.ttf':'font/ttf'}[path.extname(f)]||'application/octet-stream'});fs.createReadStream(f).pipe(r)}).listen(0);
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']}),p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto(`http://localhost:${s.address().port}/index.html`);await p.waitForFunction('window.HAZIR===true',{timeout:90000});
for(let k=A+I;k<=B;k+=M){const f=`/home/user/senfoni/kf_yazisiz/${k}.png`;if(fs.existsSync(f))continue;await p.evaluate(t=>{window.ATLA(t);document.querySelectorAll('.yazi').forEach(e=>e.style.visibility='hidden')},k/60);await p.screenshot({path:f+'.tmp.png'});fs.renameSync(f+'.tmp.png',f)}
await b.close();process.exit()})()
