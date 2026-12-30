// node cek.js kare t1 t2 …  | node cek.js film a b (240 fps alt kare, ffmpeg ortalar)
const {chromium}=require('playwright'),{spawn}=require('child_process');const [,,m,...a]=process.argv;
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']}),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('console',x=>console.log(x.text()));p.on('pageerror',x=>console.log('HATA',x.message));
await p.goto('file:///home/user/ozet/'+(process.env.H||'index.html')+'');await p.evaluate(()=>HAZIR.then(()=>1));const c=await p.context().newCDPSession(p);
const g=async(t,q)=>{await p.evaluate(t=>CIZ(t),t-(+process.env.K||0));return Buffer.from((await c.send('Page.captureScreenshot',{format:'jpeg',quality:q})).data,'base64')};
if(m=='kare'){for(const t of a)require('fs').writeFileSync(`log/k_${(+t).toFixed(2).padStart(5,'0')}.jpg`,await g(+t,90))}
else{const [x,y]=a.map(Number),N=+(process.env.N||4),D=process.env.D||'p',KES=process.env.K?[]:[8,16,17];const f=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r',String(60*N),'-i','-','-vf',`format=gbrp,tmix=frames=${N},select='eq(mod(n\\,${N})\\,${N-1})',setpts=N/60/TB,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p`,'-r','60','-c:v','libx264','-preset','veryfast','-crf','10',`${D}/${String(x).padStart(4,'0')}.mkv`],{stdio:['pipe','inherit','inherit']});
for(let i=x;i<y;i++)for(let k=0;k<N;k++){let q=Math.max(0,(i+((k+.5)/N-.5)*.55)/60);for(const c of KES){if(i>=c*60)q=Math.max(q,c+1e-4);else q=q>=c?c-1e-3:q}const d=await g(q,96);if(!f.stdin.write(d))await new Promise(r=>f.stdin.once('drain',r))}f.stdin.end();await new Promise(r=>f.on('close',r))}
await b.close()})();
