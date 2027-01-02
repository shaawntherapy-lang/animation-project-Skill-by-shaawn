// Bevira sitesinin içinde çalışır: film saniyesinden (T) sitenin o andaki hâlini kurar. Her kare yalnız T'den hesaplanır.
(()=>{const kis=(x,a=0,b=1)=>x<a?a:x>b?b:x,yum=x=>{x=kis(x);return x*x*x*(x*(6*x-15)+10)},cik=x=>1-Math.pow(1-kis(x),3);
const $=(s,k=document)=>k.querySelector(s),$$=(s,k=document)=>[...k.querySelectorAll(s)];
const MOB=innerWidth<600,UST=MOB?112:96;const hz=window.__hazir,A=hz.adim;
const yer=(s,d=0)=>$(s).getBoundingClientRect().top+scrollY-d;
/* kaydırma: [başlangıç, süre, hedef] */
const K=[];const pen=$('#pencere');
const hedefler=()=>{const w=i=>i*A+1;const im=MOB?yer('#cizim',372):yer('#imbik')+($('#imbik').offsetHeight-innerHeight)/2;
 K.push([2.45,1.15,w(2)],[4.85,.95,w(3)],[7.25,1.25,w(7)],[13.45,1.5,im],[18.6,1.2,yer('#sira .adim',MOB?UST+6:150)],[23.4,1.2,yer('#urunler .katlar',UST+(MOB?30:24))]);
 if(MOB)K.splice(5,0,[20.3,2.6,yer('#sira .adim')+$('#sira .adim').offsetHeight-innerHeight+10])};
hedefler();
const kay=T=>{let y=0;for(const[b,s,h]of K){if(T<b)break;y+=(h-y)*yum((T-b)/s)}return y};
/* imleç: [varış anı, hedef, tık mı, kaydır x, y] */
const ind=i=>`.indeks button[data-git="${i}"]`;
const C=[[0,'ekran',0,.62,.7],[2.4,ind(2),1],[4.8,ind(3),1],[7.2,ind(7),1],[9.6,'incele',1],[11.3,'ekran',0,.66,.62],[13.2,'.kapat',1],[14.9,'#cizim',0,.24,.58],[16.2,'#cizim',0,.53,.55],[17.4,'#cizim',0,.79,.6],[18.6,'ekran',0,.6,.5]];
if(MOB)C.push([21.5,'ekran',0,.66,.55],[23.3,'ekran',0,.6,.62]);else for(let i=0;i<6;i++)C.push([19.95+i*.6,`#sira .adim li:nth-child(${i+1})`,0,.5,.5]);
C.push([25.2,'.katlar button[data-kat="Face Mask"]',1],[27,'.katlar button[data-kat=""]',1],[29,'ekran',0,MOB?.7:.6,.78]);
if(!$(ind(2)))throw Error('indeks yok');
const nokta=c=>{if(c[1]==='ekran')return[c[3]*innerWidth,c[4]*innerHeight];let e=c[1]==='incele'?$('.dunya[data-i="7"] [data-urun]'):$(c[1]);const r=e.getBoundingClientRect();return[r.left+r.width*(c[3]??.5),r.top+r.height*(c[4]??.5)]};
/* sanal saat (imbik çizimi yaylarla çalışır) */
let ts=14.9;const ilerle=T=>{if(T<ts)return;const z=$('#cizim');while(ts<T){ts=Math.min(T,ts+1/60);const i=ts<15?-1:ts<16.2?0:ts<17.4?1:2;if(i!==z._i){z._i=i;const r=z.getBoundingClientRect();const q=i<0?[10,5]:[[110,170],[215,180],[305,190]][i];z.dispatchEvent(new PointerEvent('pointermove',{clientX:r.left+q[0]/400*r.width,clientY:r.top+q[1]/320*r.height,pointerType:'mouse'}))}window.__sanal=5e5+ts*1000;const s=window.__sira;window.__sira=[];s.forEach(f=>f(window.__sanal))}};
const st=document.createElement('style');st.textContent=`*,*::before,*::after{transition:none!important}.indeks{scroll-behavior:auto!important}html{scrollbar-width:none}::-webkit-scrollbar{display:none}dialog::backdrop{opacity:var(--pp,1)}dialog{transition:none}dialog:focus,dialog *:focus,button:focus-visible{outline:none}${MOB?'#ust{padding-top:44px!important}dialog{max-height:82vh!important;margin-top:13vh!important}':''}.indeks button img{transform:scale(var(--b,.8))!important}`;document.head.append(st);
let kat='';const sec=k=>{if(k!==kat){kat=k;$(`.katlar button[data-kat="${k}"]`).click()}};
window.__film=async T=>{const t=T+.87;const ac=T>=9.66&&T<13.5;
 if(ac&&!pen.open)$('.dunya[data-i="7"] [data-urun]').click();if(!ac&&pen.open)pen.close();
 if(ac){await Promise.all($$('img',pen).map(i=>i.decode().catch(()=>{})));const g=cik((T-9.66)/.45)*(1-yum((T-13.25)/.25));pen.style.opacity=g;pen.style.transform=`translateY(${(1-g)*60}px) scale(${.94+.06*g})`;pen.style.setProperty('--pp',g);const top=pen.scrollHeight-pen.clientHeight;const dt=$('details',pen);if(dt)dt.open=T>11.3;pen.scrollTop=Math.min(top,MOB?430:260)*yum((T-10.5)/1.6)}
 sec(T<25.25?'':T<27.05?'Face Mask':'');
 {const b=T<25.25?24.1:T<27.05?25.25:27.05;$$('.izgara li:not([hidden])').forEach((l,i)=>{const g=b<25?1:cik((T-b-i*.07)/.5);l.style.opacity=g;l.style.transform=`translateY(${(1-g)*46}px)`})}
 if(!MOB)$$('#sira .adim li').forEach((l,i)=>{const m=19.95+i*.6,g=yum((T-m+.28)/.36)*(1-(i<5?yum((T-m-.32)/.36):0));l.style.flexGrow=1+.9*g;const n=$('.nasil',l);if(n){n.style.opacity=g;n.style.translate='0'}const im=$('img',l);im.style.transform=`scale(${1-.16*g})`});
 const y=kay(T);await window.__kare(t,y);
 const I=$$('.indeks button'),q=Math.min(9,y/A);I.forEach((b,i)=>{b.style.setProperty('--b',.8+.3*kis(1-Math.abs(i-q)))});
 if(MOB){const S=$('.indeks'),o=i=>I[i].offsetLeft+I[i].offsetWidth/2-S.clientWidth/2,f=Math.floor(q),k=o(f)+(o(Math.min(9,f+1))-o(f))*(q-f),on=yum((T-6.15)/.75)*(1-yum((T-7.3)/1.1));S.scrollLeft=Math.max(0,k)+(o(7)-90-Math.max(0,k))*(T<7.3?on:on*.999)}
 ilerle(T);
 let i=0;while(i<C.length-1&&C[i+1][0]<=T)i++;const a=C[i],b=C[i+1];let p=nokta(a);if(b){const m=Math.min(.95,(b[0]-a[0])*.72),g=yum((T-(b[0]-m))/m);if(g>0){const r=nokta(b);p=[p[0]+(r[0]-p[0])*g,p[1]+(r[1]-p[1])*g-Math.sin(g*Math.PI)*18]}}
 let tik=9;for(const c of C)if(c[2]&&T>=c[0]-.12)tik=T-c[0];
 return{x:p[0]/innerWidth,y:p[1]/innerHeight,tik,s:y/A}};
window.__C=C;window.__K=K})();
