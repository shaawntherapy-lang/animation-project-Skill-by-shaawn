(async function(){
'use strict';
const $=(s,k=document)=>k.querySelector(s),$$=(s,k=document)=>[...k.querySelectorAll(s)],kok=document.documentElement,{kis,yum,CARP}=Bevira;
const ara=new URLSearchParams(location.search),film=ara.has('film'),az=matchMedia('(prefers-reduced-motion: reduce)').matches&&!film;if(film)kok.classList.add('film');
const D=window.SAHNE.map(d=>({...d,r:d.r.map(Bevira.renk)})),N=D.length;
const dil=()=>kok.dataset.dil==='en'?1:0;
/* ---- dil, menü, çerez ---- */
$('#dil').onclick=()=>{const y=dil()?'tr':'en';kok.dataset.dil=y;kok.lang=y;try{localStorage.setItem('dil',y)}catch(e){}cizIste()};
const ust=$('#ust'),ac=$('#ac');ac.onclick=()=>ac.setAttribute('aria-expanded',ust.classList.toggle('acik'));$('#menu').onclick=()=>{ust.classList.remove('acik');ac.setAttribute('aria-expanded',false)};
addEventListener('keydown',e=>{if(e.key==='Escape'&&ust.classList.contains('acik')){ac.click();ac.focus()}});
const cz=$('#cerez');let gordu=1;try{gordu=localStorage.getItem('cerez')}catch(e){}if(!gordu&&!film)setTimeout(()=>cz.hidden=false,9000);$('#tamam').onclick=()=>{cz.hidden=true;try{localStorage.setItem('cerez',1)}catch(e){}};
/* ---- kategoriler ---- */
const sec=k=>{let n=0;$$('.katlar button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.kat===k));$$('.izgara li').forEach(l=>{l.hidden=!!k&&l.dataset.kat!==k;n+=!l.hidden});$('.bos').hidden=n>0};
$$('.katlar button').forEach(b=>b.onclick=()=>sec(b.dataset.kat));$$('footer [data-kat]').forEach(b=>b.addEventListener('click',()=>sec(b.dataset.kat)));
/* ---- pencere ---- */
const pen=$('#pencere'),icp=$('.icerik',pen);let donus=null;const E=s=>{const d=document.createElement('i');d.textContent=s;return d.innerHTML},iki=t=>t[0]===t[1]?E(t[0]):`<span lang="tr">${E(t[0])}</span><span lang="en">${E(t[1])}</span>`;
function goster(h,o){donus=o;icp.innerHTML=h;pen.showModal();pen.scrollTop=0}
function urun(s,o){const u=VERI[s],f=['g/u/'+u.img+'.webp',...u.foto.map(x=>'g/f/'+x)].map(x=>window.PKT?PKT(x):x);
 goster(`<div class="urunp"><div class="gor r-${s}"><img class="ana" src="${f[0]}" alt="${E(u.ad[dil()])}">${f.length>1?`<div class="kck">${f.map((x,i)=>`<button aria-pressed="${i===0}" aria-label="${i+1}"><img src="${x}" alt=""></button>`).join('')}</div>`:''}</div><div class="bil"><h2>${iki(u.ad)}</h2><p>${iki(u.m)}</p><p class="fiyat"><b>${u.fiyat} TL</b>${u.liste?`<del>${u.liste} TL</del>`:''}</p><div class="is">${u.yok?`<span class="tukendi">${iki(['Tükendi','Sold out'])}</span>`:`<a class="dugme" href="https://bevirabeauty.com/${s}">${iki(['Satın al','Buy'])}</a>`}</div>${u.k?`<div><h3>${iki(['Kullanımı','How to use'])}</h3><p class="kul">${iki(u.k)}</p></div>`:''}${u.h?`<div><h3>${iki(['Hacim','Volume'])}</h3><p>${iki(u.h)}</p></div>`:''}${u.ic?`<details><summary>${iki(['İçindekiler','Ingredients'])}</summary><p>${E(u.ic)}</p></details>`:''}<p class="kunye">${E(u.marka)}, ${E(u.kat)}<br>${iki(['Ürün kodu','Product code'])} ${E(u.kod)}${u.barkod?`<br>${iki(['Barkod','Barcode'])} ${E(u.barkod)}`:''}</p></div></div>`,o);
 $$('.kck button',icp).forEach((b,i)=>b.onclick=()=>{$('.ana',icp).src=f[i];$$('.kck button',icp).forEach(x=>x.setAttribute('aria-pressed',x===b))})}
document.addEventListener('click',e=>{const b=e.target.closest('[data-urun],[data-yasal]');if(!b)return;if(b.dataset.urun)urun(b.dataset.urun,b);else goster('<div class="yazi" lang="tr" style="display:grid">'+$('#y-'+b.dataset.yasal).innerHTML+'</div>',b)});
$('.kapat').onclick=()=>pen.close();pen.addEventListener('click',e=>{if(e.target===pen)pen.close()});pen.addEventListener('close',()=>donus&&donus.focus({preventScroll:true}));
/* ---- formlar: taslakta e-posta programını açar ---- */
const posta=(k,m)=>location.href='mailto:commercial@bevirabeauty.com?subject='+encodeURIComponent(k)+'&body='+encodeURIComponent(m);
$('#mesaj').onsubmit=e=>{e.preventDefault();const f=new FormData(e.target);posta('Web sitesinden mesaj: '+f.get('ad')+' '+f.get('soyad'),f.get('mesaj')+'\n\n'+f.get('ad')+' '+f.get('soyad')+'\n'+f.get('eposta')+'\n'+(f.get('tel')||''));$('.not',e.target).innerHTML=iki(['E-posta programınız açılacak; mesaj oradan gönderilir. Açılmazsa commercial@bevirabeauty.com adresine yazın.','Your email app will open; send the message from there. If it does not, write to commercial@bevirabeauty.com.'])};
$('#bulten').onsubmit=e=>{e.preventDefault();posta('E-bülten aboneliği',new FormData(e.target).get('eposta')+' adresini e-bültene ekleyin. KVKK metnini okudum, kabul ediyorum.');$('.not',e.target).innerHTML=iki(['E-posta programınız açılacak; kayıt oradan gönderdiğinizde tamamlanır. Açılmazsa commercial@bevirabeauty.com adresine yazın.','Your email app will open; send the message there to complete the sign-up. If it does not, write to commercial@bevirabeauty.com.'])};
/* ---- imbik çizimi (Hairline) ---- */
if(window.IMBIK){const k=$('#cizim'),sv=HL.mk('svg',{viewBox:'0 0 400 320','aria-hidden':'true'},k),li=$$('.imb li'),ok={set textContent(v){const i=Math.max(0,['pot','vat','flask'].indexOf(v));li.forEach((l,j)=>l.classList.toggle('sec',i===j))}};IMBIK.mount({stage:k,svg:sv,read:ok},1)}
/* ---- sahne ---- */
const bas=$('#bas'),dun=$$('.dunya'),ind=$$('.indeks button'),tel=Math.min(innerWidth,innerHeight)<700;
const adim=()=>innerHeight*.95;const konum=y=>{const q=kis(y/adim(),0,N-1),i=Math.floor(q);return i+yum((q-i-.30)/.66)};
let S0=null,Y2=null,g2=null;const tv=$('#sahne'),yt=$('#yaprak');let duz=false;
try{S0=new Bevira.Sahne(tv,D,{film,telefon:tel,sicrama:film?'g/su4k/s':'g/su/s'})}catch(e){duz=true;console.warn(e);kok.classList.add('duz')}
/* çözünürlük: ekranın kendisi (en çok 4K). Hız: ekranın tazeleme hızı (60, 120, 144). Yetmezse çözünürlük biraz iner. */
let BH=0,W=0,H=0,o=1;const olc=()=>{W=innerWidth;H=document.documentElement.classList.contains('film')?innerHeight:Math.max(innerHeight,tv.clientHeight||0);o=film?devicePixelRatio:Math.min(devicePixelRatio,tel?2.6:Math.sqrt(3840*2160/(W*H)));o*=kal;BH=bas.offsetHeight;if(S0){S0.o=o;S0.boyut(W,H,o)}if(g2){const p=film?devicePixelRatio:Math.min(o,2,2560/W);yt.width=Math.round(W*p);yt.height=Math.round(H*p)}};
let kal=1,bekle=true;const cizIste=()=>{bekle=true};
const SICRA=[];
if(S0){const atlas=await Bevira.bitmap('g/yaprak.webp').catch(()=>Bevira.resim('g/yaprak.webp'));S0.yap=new Bevira.Yaprak(S0.g,atlas,11);g2=yt.getContext('webgl2',{antialias:false,alpha:true,premultipliedAlpha:true,preserveDrawingBuffer:film});Y2=g2?new Bevira.Yaprak(g2,atlas,29):null;
 await Promise.all([document.fonts.load('800 100px Cinzel','GÜLŞĞİ'),document.fonts.load('400 20px Jost','ğşı')]);
 const ic=i=>Promise.all([...D[i].img.map(m=>S0.yukle('u/'+m)),...[...D[i].u,...(D[i].yz||[])].map(u=>S0.yukle('m/'+u[0]))]);await ic(0);
 if(film||az){await Promise.all(D.map((_,i)=>ic(i)))}else{(async()=>{for(let i=1;i<N;i++){await ic(i);cizIste()}for(let i=0;i<N;i++){await new Promise(c=>(window.requestIdleCallback||setTimeout)(c,{timeout:600}));S0.isin(i)}})();for(let f=8;f<38;f+=2)S0.sicHazir(f).catch(()=>{});const ag=navigator.connection;if(!tel&&innerHeight*devicePixelRatio>1300&&!(ag&&(ag.saveData||ag.downlink<8)))S0.sicBuyuk('g/su2/s')}}
const fare=[0,0],fh=[0,0];if(!tel)addEventListener('pointermove',e=>{fh[0]=e.clientX/innerWidth*2-1;fh[1]=e.clientY/innerHeight*2-1},{passive:true});
let eskiI=-1;const ser=$('.indeks');
function arayuz(t,s,y){const yat=!(H>W*1.05);const gi=az?1:yum((t-CARP-.75)/.8);dun.forEach((el,i)=>{const d=i-s,a=kis(1-(Math.abs(d)-.05)*3.4)*(i===0?gi:1);if(a<=.01){if(el._g!==0){el._g=0;el.style.visibility='hidden'}return}if(el._g!==1){el._g=1;el.style.visibility='visible'}el.style.opacity=a;el.style.transform=`translate3d(${yat?(d*26).toFixed(3):0}vw,${((yat?0:-d*90)+(i===0?(1-gi)*26:0)).toFixed(2)}px,0)`});
 const ix=Math.round(s);ser.style.opacity=gi;ust.style.opacity=az?1:yum((t-CARP-.55)/.7);if(ix!==eskiI){ind.forEach((b,i)=>i===ix?b.setAttribute('aria-current','true'):b.removeAttribute('aria-current'));if(eskiI>=0&&ser.scrollWidth>ser.clientWidth)ser.scrollLeft=ind[ix].offsetLeft-ser.clientWidth/2+ind[ix].offsetWidth/2;eskiI=ix}
 ust.classList.toggle('kagit',y>BH-90);yt.style.zIndex=y>BH-innerHeight?6:1;if(S0&&S0.renk)ust.style.setProperty('--ren','rgb('+S0.renk.su.map(v=>Math.round(v*215)).join()+')')}
function kare(t,y,sh){const s=sh??konum(y),son=BH;arayuz(t,s,y);if(!S0)return;if(y<son)S0.ciz(t,s,y,dil(),fare);tv.style.visibility=y<son?'visible':'hidden';
 if(Y2){const w=yt.width,h=yt.height,e=t-CARP;g2.viewport(0,0,w,h);g2.clearColor(0,0,0,0);g2.clear(g2.COLOR_BUFFER_BIT);Y2.bas();const icte=kis((son-y)/H),yog=e<.8&&y<5?0:S0.yog(s,y)*(icte>0?1:.0)*.62+(1-icte)*.5;const kn=y>son-H*.55;Y2.yagmur(w,h,t,y*w/W,yog*yum((e-.8)/2+(y>5?1:0)),1,tel?(kn?10:30):(kn?40:86),kn,S0.kar_(s,1-icte),H>W*1.05?0:s);Y2.ciz(w,h,S0.renk?S0.renk.par:[1,1,1])}}
olc();addEventListener('resize',()=>{olc();cizIste()});
/* fotoğrafa basınca: aradaki ürünlerin önünden akıp seçilene gider; kullanıcı kaydırırsa bırakır */
let gid=0;const birak=()=>{gid++};for(const k of['wheel','touchstart','keydown'])addEventListener(k,birak,{passive:true});
const git=i=>{const h=i*adim()+1,a=scrollY,n=++gid,s=Math.min(1900,850+150*Math.abs(h-a)/adim());if(az){scrollTo({top:h,behavior:'instant'});return}let z0=0;requestAnimationFrame(function k(z){if(n!==gid)return;z0=z0||z;const q=kis((z-z0)/s);scrollTo({top:a+(h-a)*yum(q),behavior:'instant'});if(q<1)requestAnimationFrame(k)})};
$('.yapis').addEventListener('wheel',e=>{if(Math.abs(e.deltaX)>Math.abs(e.deltaY)){e.preventDefault();scrollBy({top:e.deltaX*1.3,behavior:'instant'})}},{passive:false});ind.forEach((b,i)=>b.onclick=()=>git(i));
addEventListener('keydown',e=>{if(pen.open||scrollY>bas.offsetHeight-innerHeight||/INPUT|TEXTAREA/.test(e.target.tagName))return;const i=Math.round(konum(scrollY));if(e.key==='ArrowRight')git(Math.min(N-1,i+1));if(e.key==='ArrowLeft')git(Math.max(0,i-1))});
let sx=null;$('.yapis').addEventListener('pointerdown',e=>{sx=e.target.closest('button,a')?null:[e.clientX,e.clientY]});addEventListener('pointerup',e=>{if(!sx)return;const dx=e.clientX-sx[0],dy=e.clientY-sx[1];sx=null;if(Math.abs(dx)>60&&Math.abs(dx)>Math.abs(dy)*1.4){const i=Math.round(konum(scrollY));git(kis(i+(dx<0?1:-1),0,N-1))}});
if(film){window.__kare=async(t,y)=>{scrollTo(0,y);const f=S0.sicrama(t);if(f&&y<innerHeight)await S0.sicHazir(f);kare(t,y);S0.g.finish();g2&&g2.finish()};window.__hazir={N,adim:adim(),son:bas.offsetHeight};return}
if(az){const c=()=>{kare(60,scrollY,Math.round(konum(scrollY)))};addEventListener('scroll',()=>requestAnimationFrame(c),{passive:true});setTimeout(c,50);$('#dil').addEventListener('click',()=>setTimeout(c,0));addEventListener('resize',c);c();kok.classList.add('hazir');return}
/* canlı döngü: kaydırma yumuşatılır ama ele geçirilmez; yavaş makinede çözünürlük kendisi düşer */
let t=scrollY>40?CARP+6:0,once=0,ys=scrollY,yavas=0,say=0;
/* ekranın tazeleme süresi boş karelerle ölçülür; sonra bir kare denenir ve çözünürlük ona göre seçilir */
let hedef=await new Promise(c=>{const a=[];let p=0;requestAnimationFrame(function k(z){if(p)a.push(z-p);p=z;a.length<14?requestAnimationFrame(k):c(kis(a.sort((x,y)=>x-y)[4],6.9,16.7))})});const taban=()=>Math.min(1,1.25/(o/kal));
if(S0){const g=S0.g,px=new Uint8Array(4),dene=()=>{let e=1e9;for(let i=0;i<4;i++){const a=performance.now();kare(20+i*.1,innerHeight*1.4);g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,px);g2&&g2.readPixels(0,0,1,1,g2.RGBA,g2.UNSIGNED_BYTE,px);e=Math.min(e,performance.now()-a)}return e};const ms=dene();let k=Math.sqrt(hedef*.72/ms);if(k<taban()){hedef=16.7;k=Math.sqrt(hedef*.72/ms)}if(k<.97){kal=kis(k,.42,1);olc()}window.__olcum={ms,hedef,kal,o};kare(t,ys)}
function dongu(z){requestAnimationFrame(dongu);const dt=once?Math.min(.05,(z-once)/1000):.016;const ham=once?z-once:16;once=z;t+=dt;ys+=(scrollY-ys)*(1-Math.exp(-dt*11));if(Math.abs(scrollY-ys)<.3)ys=scrollY;fare[0]+=(fh[0]-fare[0])*(1-Math.exp(-dt*4));fare[1]+=(fh[1]-fare[1])*(1-Math.exp(-dt*4));
 if(t>3.5){say++;if(ham>hedef*1.45&&ham<200)yavas++;if(say>50){if(yavas>17){if(kal>.45&&(kal>taban()||hedef>16)){kal=Math.max(.42,kal*.84);olc()}else hedef=16.7}say=yavas=0}}
 if(pen.open&&!bekle)return;bekle=false;kare(t,ys)}
requestAnimationFrame(dongu);kok.classList.add('hazir');
})();
