/* Bevira sahnesi: su, yansıma, dev kelime, ürün halkası, sıçrama ve gül yaprakları. Her kare yalnız (t, s, kaydırma) değerinden hesaplanır. */
(function(){
'use strict';
const kis=(x,a=0,b=1)=>x<a?a:x>b?b:x, yum=x=>{x=kis(x);return x*x*(3-2*x)}, kar=(a,b,k)=>a+(b-a)*k;
const renk=h=>[1,3,5].map(i=>parseInt(h.substr(i,2),16)/255);
function rs(n){let a=n*1831565813|0;return()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const DORT=`#version 300 es
in vec2 p;out vec2 v;void main(){v=p*.5+.5;gl_Position=vec4(p,0,1);}`;
const SU=`#version 300 es
precision highp float;in vec2 v;out vec4 o;uniform vec2 R;uniform float hy,t,cx,mot;uniform vec3 ust,alt,su,par;uniform sampler2D yan;uniform vec4 hal[3];uniform float hg[3];
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
float dal(vec2 p){float a=0.;a+=n(p+vec2(t*.22,t*.13))*.5;a+=n(p*2.1+vec2(-t*.3,t*.21))*.27;a+=n(p*4.3+vec2(t*.4,-t*.33))*.14;return a;}
vec3 gok(float y,float x){vec3 c=mix(ust,alt,smoothstep(0.,1.05,y));float g=exp(-(pow((x-.5)*1.7,2.)+pow((y-.72)*1.25,2.))*3.2);return c+(par-c)*g*.52;}
void main(){vec2 q=vec2(v.x,1.-v.y)*R;float a=R.x/R.y;vec3 c;float y=q.y;
 if(y<hy){c=gok(y/hy,(q.x-cx)/R.y/1.5+.5);}
 else{float k=(y-hy)/(R.y-hy);float z=1./(k*.92+.055);vec2 W=vec2((q.x-cx)/R.y*z*2.,z*1.35);
  float e=.035;float d0=dal(W*1.6),dx=dal(W*1.6+vec2(e,0))-d0,dz=dal(W*1.6+vec2(0,e))-d0;vec2 N=vec2(dx,dz)/e*mot;
  float ring=0.;
  for(int i=0;i<3;i++){if(hg[i]<=0.)continue;vec2 f=(q-hal[i].xy)/hal[i].z;f.y*=3.1;float r=length(f);float yas=hal[i].w;float cep=yas*1.35;float w=.16+yas*.22;float e1=exp(-pow((r-cep)/w,2.))+.5*exp(-pow((r-cep*.62)/(w*.8),2.));float s=sin((r-cep)*26.)*e1*hg[i];N+=normalize(f+1e-4)*s*2.1;ring+=s*e1;}
  float kuc=mix(.10,1.,smoothstep(0.,.35,k));
  vec2 of=vec2(N.x*.018,N.y*.030)*kuc;
  vec2 u=vec2(v.x+of.x/a,v.y-of.y);vec4 yn=vec4(0);float jt=h(q*.37)-.5;for(int i=0;i<7;i++){yn+=texture(yan,u+vec2(.0012,.0034)*(1.+k*3.)*((float(i)+jt)/3.-1.));}yn/=7.;
  vec3 gy=gok(1.-k*.75-of.y*5.,(q.x-cx)/R.y/1.5+.5+of.x*3.);vec3 yr=gy*(1.-yn.a)+yn.rgb;
  float fr=mix(.93,.42,smoothstep(0.,1.,k));c=mix(su*(1.05-.35*k),yr*mix(vec3(1),.72+.55*alt,.5),fr);c=mix(c,su*1.15,smoothstep(.35,1.05,k)*.42);
  float pr=pow(kis(N.y*.5+.30),7.)*exp(-pow((q.x-cx)/R.y*1.5,2.));c+=par*pr*.55*smoothstep(0.,.05,k);c+=par*min(max(ring,0.)*.22,.20);
  float sis=exp(-k*26.);c=mix(c,gok(1.,(q.x-cx)/R.y/1.5+.5),sis*.55);}
 c+=(h(q+fract(t)*91.)-.5)*.012;o=vec4(c,1);}`.replace('void main(){vec2 q=','float kis(float x){return clamp(x,0.,1.);}\nvoid main(){vec2 q=');
const BL=`#version 300 es
precision highp float;in vec2 v;out vec4 o;uniform sampler2D d;uniform float t;float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
void main(){o=vec4(texture(d,v).rgb+(h(gl_FragCoord.xy*.71+fract(t)*91.)-.5)*.010,1);}`;
const KV=`#version 300 es
in vec2 p;out vec2 v;out vec2 w;uniform vec2 R;uniform vec4 k;uniform float don,ters;uniform vec2 kay;void main(){vec2 c=p*.5;v=vec2(p.x*.5+.5,.5+p.y*.5*(ters>.5?-1.:1.));c*=k.zw;float s=sin(don),x=cos(don);c=vec2(c.x*x-c.y*s,c.x*s+c.y*x);vec2 q=k.xy+c+kay;w=q;gl_Position=vec4(q.x/R.x*2.-1.,1.-q.y/R.y*2.,0,1);}`;
const KF=`#version 300 es
precision highp float;in vec2 v,w;out vec4 o;uniform sampler2D d,d2;uniform float al,lod,kar,tek,bul,cam,golge;uniform vec4 ren;uniform vec3 arka;uniform vec2 kes;uniform float kesk;
vec4 al1(vec2 u){vec4 c=texture(d,u,lod);if(kar>.001)c=mix(c,texture(d2,u,lod),kar);return c;}
void main(){if(w.y<kes.x||w.y>kes.y)discard;
 if(golge>.5){float r=length((v-.5)*2.);o=vec4(ren.rgb,1)*ren.a*al*pow(max(0.,1.-r),1.7);return;}
 if(tek>.5){float a=texture(d,v,lod).r*al;o=vec4(ren.rgb*a,a);return;}
 vec4 c=vec4(0);
 if(bul>.0005){float j=fract(sin(dot(w,vec2(12.9,78.2)))*43758.5);for(int i=0;i<22;i++){c+=al1(v+vec2(0,((float(i)+j)/22.-.5)*bul));}c/=22.;}
 else if(lod>.8){float r=exp2(lod)/float(textureSize(d,0).x)*1.1;for(int i=0;i<9;i++){float a=float(i)*2.4,q=sqrt(float(i)/9.)*r*1.6;c+=al1(v+vec2(cos(a),sin(a))*q);}c/=9.;}
 else{c=al1(v);if(kesk>.01){vec2 e=1./vec2(textureSize(d,0));vec4 m=(al1(v+vec2(e.x,0))+al1(v-vec2(e.x,0))+al1(v+vec2(0,e.y))+al1(v-vec2(0,e.y)))*.25;c.rgb=clamp(c.rgb+(c.rgb-m.rgb)*kesk*smoothstep(.9,1.,min(c.a,m.a)),0.,c.a);}}
 if(cam>.01&&c.a>.01){float et=smoothstep(.10,.16,v.x)*smoothstep(.90,.84,v.x)*smoothstep(.245,.275,v.y)*smoothstep(.915,.895,v.y);float g=(1.-et)*smoothstep(.20,.25,v.y);c.rgb=mix(c.rgb,c.rgb*arka*1.45+arka*c.a*.10,g*cam);}
 c.rgb=mix(c.rgb,ren.rgb*c.a,ren.a);o=c*al;}`;
const YV=`#version 300 es
in vec2 p;in vec4 a,b,c;out vec2 v;out float is,ar,bl,al,md;uniform vec2 R;uniform float tip;
mat3 rx(float a){float s=sin(a),c=cos(a);return mat3(1,0,0,0,c,s,0,-s,c);}mat3 ry(float a){float s=sin(a),c=cos(a);return mat3(c,0,-s,0,1,0,s,0,c);}mat3 rz(float a){float s=sin(a),c=cos(a);return mat3(c,s,0,-s,c,0,0,0,1);}
void main(){float kv=b.w;vec3 P=vec3(p,kv*(p.x*p.x*.8+p.y*p.y*.35*sign(kv)));vec3 N=normalize(vec3(-kv*1.6*p.x,-kv*.7*p.y*sign(kv),1));mat3 M=rz(b.z)*rx(b.x)*ry(b.y);P=M*P;N=M*N;
 float pz=1./(1.-P.z*.16);vec2 q=a.xy+P.xy*pz*a.z*.5;float yz=N.z>0.?1.:-1.;ar=yz;N*=yz;is=.90+.26*max(0.,dot(N,normalize(vec3(-.35,-.72,.6))))+.10*pow(max(0.,N.z),2.);
 vec2 h=vec2(mod(c.x,5.),floor(c.x/5.));vec2 u=p*.5+.5;u=.03+u*.94;v=(h+u)/vec2(5,8);bl=c.y;al=c.z;md=c.w;gl_Position=vec4(q.x/R.x*2.-1.,1.-q.y/R.y*2.,0,1);}`;
const YF=`#version 300 es
precision highp float;in vec2 v;in float is,ar,bl,al,md;out vec4 o;uniform sampler2D d;uniform vec3 isik;void main(){vec4 c=texture(d,v,bl);if(c.a<.01)discard;vec3 k=c.rgb/max(c.a,.001);if(md>2.5){o=vec4(k*c.a,c.a*.45)*al;return;}if(md>1.5){o=vec4(mix(k,k*isik,.25)*c.a,c.a)*al;return;}if(md<.5)k=mix(k,pow(k,vec3(.95,1.75,1.45)),ar>0.?.42:.78);k*=is*mix(vec3(1),isik,.10);k=min(k,1.);o=vec4(k*c.a,c.a)*al;}`;
function pr(g,a,b){const p=g.createProgram();for(const[t,s]of[[g.VERTEX_SHADER,a],[g.FRAGMENT_SHADER,b]]){const h=g.createShader(t);g.shaderSource(h,s);g.compileShader(h);if(!g.getShaderParameter(h,g.COMPILE_STATUS))throw Error(g.getShaderInfoLog(h));g.attachShader(p,h)}g.bindAttribLocation(p,0,'p');g.linkProgram(p);if(!g.getProgramParameter(p,g.LINK_STATUS))throw Error(g.getProgramInfoLog(p));const u={};const n=g.getProgramParameter(p,g.ACTIVE_UNIFORMS);for(let i=0;i<n;i++){const k=g.getActiveUniform(p,i).name.replace('[0]','');u[k]=g.getUniformLocation(p,k)}return{p,u}}
function doku(g,kay,tek){const t=g.createTexture();g.bindTexture(g.TEXTURE_2D,t);g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,!tek&&!(window.ImageBitmap&&kay instanceof ImageBitmap));tek?g.texImage2D(g.TEXTURE_2D,0,g.R8,g.RED,g.UNSIGNED_BYTE,kay):g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,kay);g.generateMipmap(g.TEXTURE_2D);for(const[a,b]of[[g.TEXTURE_MIN_FILTER,g.LINEAR_MIPMAP_LINEAR],[g.TEXTURE_MAG_FILTER,g.LINEAR],[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE]])g.texParameteri(g.TEXTURE_2D,a,b);return t}
const resim=u=>new Promise((c,h)=>{const i=new Image;i.decoding='async';i.onload=()=>c(i);i.onerror=()=>h(Error(u));i.src=window.PKT?PKT(u):u});
/* görsel ana iş parçacığını durdurmadan açılır */
const bitmap=async u=>{const b=window.PKB?PKB(u):await fetch(u).then(r=>{if(!r.ok)throw Error(u);return r.blob()});return createImageBitmap(b,{premultiplyAlpha:'premultiply'})};

/* ---- her dünyanın yağmuru. Parça: [atlas hücresi, tür (0 gül, 1 yaprak, 2 saydam, 3 ışık), boy, hız, salınım, dönüş] ---- */
const P=[-1,0,1,1,1,1],CAY=[[20,1,1.15,1,1.2,1],[21,1,1.05,1,1.2,1],[22,1,1,1.05,1.2,1],[20,1,.9,1,1.3,1],[23,1,1.35,.9,.8,.45]],CEN=[[24,1,1.15,.9,1.1,.6],[25,1,1.05,.95,1.1,.6]];
const YAG=[[P],[P,P,[37,2,.5,1.5,.2,0]],[[29,1,.5,1.5,.4,1],[29,1,.42,1.7,.4,1],[28,1,1.5,1,.7,.6],[29,1,.5,1.5,.4,1],[35,3,.7,.6,1,0]],CAY,[...CEN,[26,1,.8,.85,1.2,.5],CEN[0]],[[31,2,.62,2.1,.05,0],[31,2,.5,2.3,.05,0],[30,2,.5,1.5,.3,0],[32,2,.9,.6,1.2,0]],[[36,3,3.6,1.9,.1,0],[35,3,1.7,.8,1,0],[36,3,3,2.3,.1,0],[36,3,2.4,1.7,.1,0],[35,3,1,1,1,0],[36,3,3.2,2,.1,0],[36,3,2,2.2,.1,0],[27,1,.95,.9,.7,.4]],[[34,2,.42,.75,1.3,0],[33,2,.62,.7,1.4,.3],[34,2,.3,.9,1.2,0],[33,2,.45,.8,1.4,.3]],[P,P,[35,3,.75,.7,1.2,0]],[CEN[0],[38,1,1.05,1,.8,.5],[31,2,.5,1.9,.05,0],CEN[1]],[P]];
const YUZ=[[P],[P],0,CAY.slice(0,3),[CEN[0],[26,1,.8,1,1,1]],0,0,0,[P],[CEN[1]],[P]];
/* ---- yapraklar: iki tuvalde de kullanılır ---- */
class Yaprak{
 constructor(g,atlas,tohum){this.g=g;this.P=pr(g,YV,YF);this.d=doku(g,atlas);const n=9,v=[],ix=[];for(let y=0;y<n;y++)for(let x=0;x<n;x++)v.push(x/(n-1)*2-1,y/(n-1)*2-1);for(let y=0;y<n-1;y++)for(let x=0;x<n-1;x++){const i=y*n+x;ix.push(i,i+1,i+n,i+1,i+n+1,i+n)}this.ni=ix.length;
  this.vao=g.createVertexArray();g.bindVertexArray(this.vao);g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array(v),g.STATIC_DRAW);g.enableVertexAttribArray(0);g.vertexAttribPointer(0,2,g.FLOAT,false,0,0);g.bindBuffer(g.ELEMENT_ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ELEMENT_ARRAY_BUFFER,new Uint16Array(ix),g.STATIC_DRAW);
  this.b=g.createBuffer();g.bindBuffer(g.ARRAY_BUFFER,this.b);this.V=new Float32Array(12*520);g.bufferData(g.ARRAY_BUFFER,this.V.byteLength,g.DYNAMIC_DRAW);['a','b','c'].forEach((k,i)=>{const l=g.getAttribLocation(this.P.p,k);if(l<0)return;g.enableVertexAttribArray(l);g.vertexAttribPointer(l,4,g.FLOAT,false,48,i*16);g.vertexAttribDivisor(l,1)});g.bindVertexArray(null);
  const r=rs(tohum);this.T=[...Array(420)].map(()=>[...Array(12)].map(r));this.n=0}
 bas(){this.n=0}
 ek(x,y,b,rx,ry,rz,kv,h,bl,al,md=0){if(this.n>=520||al<=.01)return;this.V.set([x,y,b,0,rx,ry,rz,kv,h,bl,al,md],this.n++*12)}
 /* dünya geçişinde her parça kendi anında küçülüp yenisine dönüşür */
 sec(m,a,b){const f=(m.k-.15-a*.7)*7;return{d:f>0?m.b:m.a,g:kis(Math.abs(f)),q:b}}
 /* yağmur: kat 0 uzak, 1 yakın */
 yagmur(W,H,t,S,yog,kat,say,kenar,m,yan=0){const Hb=Math.min(H,W*1.25);for(let i=0;i<say;i++){const r=this.T[i+(kat?180:0)];const gor=kis((yog-r[0])*9);if(gor<=0)continue;const c=this.sec(m,r[10],0),L=YAG[c.d],[hc,md,bo,hz,sl,dn]=L[Math.floor(r[11]*7919%1*L.length)];if(c.g<=0)continue;const z=kat?.75+r[1]*r[1]*1.5:.28+r[1]*.42;const b=Hb*.082*z*bo;const hiz=(.055+.05*r[2])*z*(kat?1.15:1.5);const Hh=H*1.3+b*2;
   const yol=t*hiz*hz*H+S*(.16+.24*z)*(.8+.4*r[3]);const y=((r[4]*Hh+yol)%Hh)-b-.12*H;const ph=r[5]*6.283;const x=((r[6]*1.24-.12)*W+Math.sin(t*(.5+r[7]*.7)+ph+yol/H*2.3)*H*.045*z*sl+yol*.10*(r[8]-.35)*Math.min(1,sl)-yan*W*(.10+.26*z));const X=((x+.12*W)%(W*1.24)+W*1.24)%(W*1.24)-.12*W;if(kenar&&X>W*.065&&X<W*.935)continue;
   const a=ph+t*(.5+r[9]*.9)+yol/H*3.1;const bl=kat?(z>1.55?2.4+(z-1.55)*2.2:z>1.2?(z-1.2)*5:0):(1-z)*1.5;const dz=ph+t*(r[11]-.5)*.8+yol/H*(r[11]-.5)*3,al=gor*(kenar?1:1-.8*yum((y/H-.74)/.12))*(kat&&z>1.9?.85:1)*(md===3?.62+.38*Math.sin(t*2.1+ph*3):1),B=b*1.35*yum(c.g);if(dn===1)this.ek(X,y,B,a*.9,a*.63+r[10]*6.28,dz,md?.22:.35+.5*r[10]*(r[9]>.5?1:-1),hc<0?Math.floor(r[11]*20):hc,bl,al,md);else this.ek(X,y,B,Math.sin(a)*dn*1.3,Math.sin(a*.7+2)*dn*1.3,dn?dz:0,0,hc,bl,al,md)}}
 /* çarpmada suyla birlikte fırlayanlar */
 patlama(cx,by,H,t,W,on,gl=1){if(t<0||t>7||gl<=0)return;for(let i=0;i<110;i++){if((i%3===0)!==on)continue;const r=this.T[i+300];let q=(r[0]-.5)*2;if(on)q=Math.sign(q)*(.42+.58*Math.abs(q));const ac=-Math.PI/2+q*1.3;const g=(.55+r[1]*1.5)*H;const k=1.5+r[2];const e=(1-Math.exp(-k*t))/k;const x=cx+(on?Math.sign(q)*H*.17:0)+Math.cos(ac)*g*e*1.25+Math.sin(t*2+r[3]*6.28)*H*.02*Math.min(t,1.5);const y=by+Math.sin(ac)*g*e*1.3+H*(.20+.16*r[4])*Math.max(0,t-(1-Math.exp(-2*t))/2);if(y>H*1.1)continue;const z=.55+r[5]*r[5]*1.8;const a=r[6]*6.28+t*(2.2+r[7]*3)*Math.exp(-t*.35)+t;this.ek(x,y,H*.075*z*yum(t*7),a,a*.7+r[8]*6,r[9]*6.28+t*(r[10]-.5)*2,.4+.5*r[8],Math.floor(r[11]*20),z>1.5?(z-1.3)*2.6:0,gl*kis(t*14)*(1-yum((t-5.5)/1.5)))}}
 /* suda yüzenler */
 yuzen(W,H,hy,t,g,cx,m){for(let i=0;i<46;i++){const r=this.T[i+120],c=this.sec(m,r[10],0),L=YUZ[c.d];if(!L||c.g<=0)continue;const[hc,md,bo]=L[Math.floor(r[11]*7919%1*L.length)];const al=kis((g-r[0]*.8)*5);if(al<=0)continue;const k=.03+r[1]*r[1]*.94;const o=.13+k*.95;const y=hy+k*(H-hy)+Math.sin(t*.9+r[2]*6)*H*.003*o;const x=((r[3]*1.2-.1)*W+t*H*.006*o*(r[4]-.5));if(Math.abs(x-cx)<H*.16&&k>.15&&k<.62)continue;this.ek(x,y,H*.064*o*bo*yum(c.g),1.28+Math.sin(t*.8+r[5]*6)*.05,Math.sin(t*.6+r[6]*6)*.10,r[7]*6.28+t*(r[8]-.5)*.10,md?.15:.34,hc<0?Math.floor(r[9]*20):hc,0,al,md)}}
 ciz(W,H,isik){const g=this.g;if(!this.n)return;g.useProgram(this.P.p);g.bindVertexArray(this.vao);g.bindBuffer(g.ARRAY_BUFFER,this.b);g.bufferSubData(g.ARRAY_BUFFER,0,this.V,0,this.n*12);g.uniform2f(this.P.u.R,W,H);g.uniform3fv(this.P.u.isik,isik);g.activeTexture(g.TEXTURE0);g.bindTexture(g.TEXTURE_2D,this.d);g.uniform1i(this.P.u.d,0);g.enable(g.BLEND);g.blendFunc(g.ONE,g.ONE_MINUS_SRC_ALPHA);g.drawElementsInstanced(g.TRIANGLES,this.ni,g.UNSIGNED_SHORT,0,this.n)}
}

const DUS=.95, CARP=1.38; /* düşme başlangıcı, çarpma anı (sn) */
const BOY={'yagli-gul-suyu':1,'saf-gul-yagi':.74,'atalik-akkunduz-unu':.86,'ecobe-jeju-kopuk':.94,'ecobe-toner':.98,'ecobe-hyaluronik-ampul':.86,'ecobe-c-vitamini-serum':.92,'ecobe-seramid-krem':.50,'ecobe-peptit-goz-kremi':.96,'ecobe-maske-aloe':.66,'ecobe-maske-cica':.66,'ecobe-maske-collagen':.66,'ecobe-maske-hyaluronik':.66};
class Sahne{
 constructor(tv,D,ayar){this.D=D;this.ay=ayar;const g=this.g=tv.getContext('webgl2',{antialias:false,alpha:false,powerPreference:'high-performance',preserveDrawingBuffer:!!ayar.film});if(!g)throw Error('webgl2 yok');this.tv=tv;this.T={};this.hk={};
  this.Ps=pr(g,DORT,SU);this.Pk=pr(g,KV,KF);this.vao=g.createVertexArray();g.bindVertexArray(this.vao);g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),g.STATIC_DRAW);g.enableVertexAttribArray(0);g.vertexAttribPointer(0,2,g.FLOAT,false,0,0);g.bindVertexArray(null);
  this.Pb=pr(g,DORT,BL);this.fb=g.createFramebuffer();this.ft=g.createTexture();this.sf=g.createFramebuffer();this.st=g.createTexture();this.kare=new Map;this.buyuk=new Map;this.sd=[g.createTexture(),g.createTexture()];this.sdk=[-1,-1];this.oran={}}
 async yukle(ad){if(this.T[ad])return;const i=await bitmap('g/'+ad+'.webp').catch(()=>resim('g/'+ad+'.webp'));if(this.T[ad])return;this.oran[ad]=i.width/i.height;this.T[ad]=doku(this.g,i);i.close&&i.close()}
 harf(ch){if(this.hk[ch])return this.hk[ch];const F=this.hF||720,c=document.createElement('canvas'),x=c.getContext('2d');x.font=`800 ${F}px Cinzel`;const w=x.measureText(ch).width;c.width=Math.ceil(w+F*.2);c.height=Math.ceil(F*1.35);x.font=`800 ${F}px Cinzel`;x.fillStyle='#000';x.fillRect(0,0,c.width,c.height);x.fillStyle='#fff';x.fillText(ch,F*.1,F*1.08);return this.hk[ch]={t:doku(this.g,c,1),w:c.width/F,h:c.height/F,ad:w/F}}
 kelime(k){const c=this._kc||(this._kc=document.createElement('canvas').getContext('2d'));c.font='800 200px Cinzel';const o=[];for(let i=0;i<k.length;i++)o.push(c.measureText(k.slice(0,i)).width/200);return{h:[...k].map(x=>this.harf(x)),x:o,w:c.measureText(k).width/200}}
 boyut(W,H,o){const g=this.g;this.W=Math.round(W*o);this.H=Math.round(H*o);if(this.tv.width!==this.W||this.tv.height!==this.H){this.tv.width=this.W;this.tv.height=this.H}const rk=Math.min(.5,this.ay.film?.5:1100/Math.max(this.W,this.H)),w=this.rw=Math.max(2,Math.round(this.W*rk)),h=this.rh=Math.max(2,Math.round(this.H*rk));const tuval=(t,f,w,h)=>{g.bindTexture(g.TEXTURE_2D,t);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,w,h,0,g.RGBA,g.UNSIGNED_BYTE,null);for(const[a,b]of[[g.TEXTURE_MIN_FILTER,g.LINEAR],[g.TEXTURE_MAG_FILTER,g.LINEAR],[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE]])g.texParameteri(g.TEXTURE_2D,a,b);g.bindFramebuffer(g.FRAMEBUFFER,f);g.framebufferTexture2D(g.FRAMEBUFFER,g.COLOR_ATTACHMENT0,g.TEXTURE_2D,t,0);g.bindFramebuffer(g.FRAMEBUFFER,null)};tuval(this.ft,this.fb,w,h);
  const dik=H>W*1.05;this.dik=dik;const hF=kis(Math.ceil((dik?Math.min(.343*this.H,.5*this.W):.58*this.H)/160)*160,320,1280);if(hF>(this.hF||0)){this.hF=hF;for(const k in this.hk)g.deleteTexture(this.hk[k].t);this.hk={}}
  /* su yumuşak bir yüzey: en çok ~2 milyon nokta hesaplanır, ürün ve yazı tam çözünürlükte kalır */const sk=this.sk=Math.min(1,Math.sqrt((this.ay.film?1e9:this.ay.telefon?1.1e6:2.1e6)/(this.W*this.H)));if(sk<1){this.sw=Math.round(this.W*sk);this.sh=Math.round(this.H*sk);tuval(this.st,this.sf,this.sw,this.sh)}
  this.hy=(dik?.395:.575)*this.H;this.by=(dik?.545:.815)*this.H;this.bh=(dik?Math.min(.44*this.H,this.W*.98):.70*this.H)}
 q(x,y,w,h,o={}){const g=this.g,u=this.Pk.u;g.uniform4f(u.k,x,y,w,h);g.uniform1f(u.don,o.don||0);g.uniform1f(u.ters,o.ters?1:0);g.uniform1f(u.al,o.al??1);g.uniform1f(u.lod,o.lod||0);g.uniform1f(u.kar,o.kar||0);g.uniform1f(u.tek,o.tek?1:0);g.uniform1f(u.bul,o.bul||0);g.uniform1f(u.cam,o.cam||0);g.uniform1f(u.golge,o.golge?1:0);g.uniform1f(u.kesk,o.kesk||0);g.uniform4fv(u.ren,o.ren||[0,0,0,0]);const k=o.kes||[-1e5,1e5];g.uniform2f(u.kes,k[0],k[1]);if(o.d){g.activeTexture(g.TEXTURE0);g.bindTexture(g.TEXTURE_2D,o.d)}if(o.d2){g.activeTexture(g.TEXTURE1);g.bindTexture(g.TEXTURE_2D,o.d2);g.activeTexture(g.TEXTURE0)}g.drawArrays(g.TRIANGLE_STRIP,0,4)}
 /* giriş hareketleri: şişenin yüksekliği, bulanıklığı */
 giris(t){const H=this.H;if(t<DUS)return{y:-1.5*H,v:0,var:0};if(t<CARP){const k=(t-DUS)/(CARP-DUS);return{y:-(1-k*k)*1.25*H,v:2*k*1.25*H/(CARP-DUS),var:1}}const e=t-CARP;return{y:Math.sin(e*9)*Math.exp(-e*3.1)*.022*H,v:0,var:1,don:Math.sin(e*7.3)*Math.exp(-e*2.6)*.020}}
 sicrama(t){const e=(t-CARP);if(e<0)return null;if(e>1.35)return null;return 8+28.5*(1-Math.exp(-e*2.5))}
 async sicHazir(f){const a=Math.floor(f),n=this.ay.sicrama;for(const i of[a,a+1]){const k=kis(i,8,38);if(!this.kare.has(k))this.kare.set(k,(window.PKB?Promise.resolve(PKB(`${n}${String(k).padStart(3,'0')}.webp`)):fetch(`${n}${String(k).padStart(3,'0')}.webp`).then(r=>r.blob())).then(b=>createImageBitmap(b,{premultiplyAlpha:'premultiply'})));const v=await this.kare.get(k);this.kare.set(k,v)}}
 async sicBuyuk(yol){if(window.PKEK)await PKEK();for(let k=8;k<=38;k++){const b=await bitmap(`${yol}${String(k).padStart(3,'0')}.webp`).catch(()=>0);if(!b)return;this.buyuk.set(k,b)}}
 /* ısınma: harf ve dokular kaydırmadan önce hazırlanır */
 isin(i){for(const k of Object.values(this.D[i].k))this.kelime(k)}
 sicDoku(f){const g=this.g,a=Math.floor(f);const o=[];for(let j=0;j<2;j++){const k=kis(a+j,8,38),y=k%2;const b=this.buyuk.get(k)||this.kare.get(k);if(!b||b.then)return null;if(this.sdk[y]!==b){g.bindTexture(g.TEXTURE_2D,this.sd[y]);g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,b);for(const[p,q]of[[g.TEXTURE_MIN_FILTER,g.LINEAR],[g.TEXTURE_MAG_FILTER,g.LINEAR],[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE]])g.texParameteri(g.TEXTURE_2D,p,q);this.sdk[y]=b}o.push(this.sd[y])}return{a:o[0],b:o[1],k:f-a}}
 /* t: saat, s: dünya konumu (0..N-1), S: kaydırma (px), fare: [-1..1] */
 ciz(t,s,S,dil,fare=[0,0]){const g=this.g,{W,H,hy,by,bh,dik,D}=this,N=D.length,cx0=W/2;
  const i0=Math.floor(kis(s,0,N-1)),i1=Math.min(N-1,i0+1),kk=yum((s-i0-.22)/.56);const R=j=>D[i0].r[j].map((a,i)=>kar(a,D[i1].r[j][i],kk));const ust=R(0),alt=R(1),su=R(2),par=R(3);this.renk={ust,alt,su,par};
  const gi=this.giris(t),e=t-CARP,sar=e>0?Math.exp(-e*6.5):0;const cx=cx0+Math.sin(e*71)*sar*.010*H,kyy=Math.sin(e*57+1)*sar*.018*H;
  const fx=fare[0]*H*.016,fy=fare[1]*H*.010;
  /* ürün listesi */
  /* bilgisayar: yan yana kayan sıra. telefon: yeni ürün gökten iner, eskisi suya gömülür. */const U=[];for(let i=0;i<N;i++){const d=i-s,m=Math.abs(d);if(m>(dik?1:1.6))continue;const der=dik?0:kis(m)*.42+Math.max(0,m-1)*.3;const ol=1-der;const inis=!dik?0:d>0?-Math.pow(d,1.25)*(by+.05*H):Math.pow(-d,1.15);const ilk=i>0&&s<.9?yum((e-1.1)/1.1):1;const x=cx+(dik?0:d*W*.56)+fx*ol*.6+(1-ilk)*W*.12;const y=kar(by,hy+.035*H,kis(der*1.25));const al=(dik?1:1-yum((m-1.25)/.3))*ilk;const sis=dik?0:kis(der*.72);
    D[i].img.forEach((m,j)=>{const n=D[i].img.length,f=j-(n-1)/2;const h=bh*BOY[m]*ol*(n>1?(dik?.62:.64):1);const w=h*this.oran['u/'+m];const yel=n>1?(dik?1:kis(1-Math.abs(d)*1.1)):1;U.push({m,d,x:x+f*w*(n>1?kar(.25,dik?.60:.98,yel):0),y:y-(n>1?(Math.abs(f)*.018+(dik?0:.055*yel))*H*ol:0),w,h,al,sis,ol,inis:inis>0?inis*h*1.12:inis,z:der+Math.abs(f)*.01,bir:i===0})})}
  U.sort((a,b)=>b.z-a.z);
  const ren=D[i0].r,harfler=[];for(let i=0;i<N;i++){const d=i-s;if(Math.abs(d)>.8)continue;const k=this.kelime(D[i].k[dil]);const bas=.70;const ph=Math.min((dik?.20:.405)*H/bas,(dik?.94:.90)*W/k.w);const fs=Math.min(ph,(dik?.24:.405)*H/bas);const n=k.h.length;
    k.h.forEach((h,j)=>{const o=Math.abs(j-(n-1)/2)/n;let p=1-yum((Math.abs(d)*2.35-o*.35)/.95);let ek=0;if(i===0){const z=e-.05-o*.22;if(z<0)p=0;else{const w=1-Math.exp(-z*5.2)*Math.cos(z*8.5);ek=(w-1)*fs*.78}}const x0=cx+(dik?0:d*W*.55)+fx*.25-k.w*fs/2+k.x[j]*fs-.1*fs;harfler.push({h,x:x0+h.w*fs/2,fs,y:hy+(1-p)*fs*.86-ek,p})})}
  const ciz=(yan)=>{/* yan=1: yansıma (suya ters) */
   const ry=(y,ta)=>yan?2*ta-y:y;
   for(const l of harfler){if(l.p<=0)continue;const h=l.h.h*l.fs,yc=l.y+.012*H-l.fs*1.08+h/2;this.q(l.x,ry(yc,hy),l.h.w*l.fs,h,{d:l.h.t,tek:1,ters:yan,ren:[...par,1],al:yan?.85:1,kes:yan?[hy,1e5]:[-1e5,hy+.006*H]})}
   if(!yan)this.ucan(-1,s,t,cx,fx,fy);
   if(!yan&&this.yap){this.yap.bas();this.yap.yagmur(W,H,t,S*this.o,this.yog(s,S),0,dik?90:180,0,this.kar_(s),dik?0:s);this.yap.patlama(cx,by-.03*H,H,e,W,false,1-kis(s*1.6));this.yap.ciz(W,H,par);this.hazir()}
   /* suda yüzen kaplar: [görsel, bilgisayar x, su çizgisi, genişlik (boya göre), telefon x, su çizgisi, genişlik (ene göre)] */
   for(let i=0;i<N;i++){const d=i-s;if(!D[i].yz||Math.abs(d)>1)continue;D[i].yz.forEach((v,j)=>{const a='m/'+v[0];if(!this.T[a])return;const w=dik?v[6]*W:v[3]*H,h=w/this.oran[a],su_=v[dik?5:2]*H,al=dik?1:1-yum((Math.abs(d)-.75)/.25);
     const dal=Math.sin(t*.9+j*2.4)*.018*h,dy=dal+h*.05+(!dik?0:d>0?-Math.pow(d,1.25)*(su_+.05*H):Math.pow(-d,1.15)*h*1.2),x=v[dik?4:1]*W+(dik?0:d*W*.5)+fx*.5,y=su_+dy,don=Math.sin(t*.7+j*2)*.012;
     if(!yan)this.q(x,su_,w*1.15,w*.17,{golge:1,ren:[...su.map(c=>c*.3),.7*al*kis(1-Math.abs(dy)/h)]});
     this.q(x,ry(y-h/2,su_),w,h,{d:this.T[a],ters:yan,al:al*(yan?.8:1),don:yan?-don:don,kes:yan?[su_,1e5]:[-1e5,su_]})})}
   for(const u of U){let dy=0,bl=0,don=0;if(u.bir){dy=gi.y*u.ol;bl=gi.v/120*1.1/u.h;don=gi.don||0;if(!gi.var)continue}dy+=u.inis;const gom=u.inis>0;const y=u.y+dy;const yc=y-u.h/2+u.h*.006;
     if(!yan){const g2=kis(1+dy/(H*.9))*u.al*(gom?kis(1-dy/u.h*1.4):1);this.q(u.x,u.y,u.w*1.55,u.w*.30,{golge:1,ren:[...su.map(v=>v*.35),.62*g2]})}
     this.q(u.x,ry(yc,u.y),u.w,u.h,{d:this.T['u/'+u.m],ters:yan,kes:gom?(yan?[u.y,1e5]:[-1e5,u.y+u.h*.006]):null,al:u.al*(yan?.80:1),don:yan?-don:don,bul:bl,cam:u.m==='yagli-gul-suyu'?.62:0,ren:[...alt.map((v,i)=>kar(v,ust[i],.4)),u.sis*.42],lod:yan?1:u.sis*1.6,kesk:yan?0:kis(u.h/900-.6,0,.4)})}
   const f=this.sicrama(t);if(f&&s<.9){const sd=this.sicDoku(f);if(sd){const bi=bh*.366,w=bi*5.9,h=w*.62;const in2=Math.max(0,e-.42),al=(1-yum((e-.50)/.80))*(1-kis(s*3)),kay=in2*in2*.42*H,gen=1+in2*.10;const xx=cx,yc=by-1.25*bi;this.q(xx,ry(yc+kay,by),w*gen,h*(1-in2*.12),{kes:yan?null:[-1e5,by+.055*H],d:sd.a,d2:sd.b,kar:sd.k,ters:yan,al:al*(yan?.55:1)})}}};
  g.disable(g.DEPTH_TEST);
  this.hazir=()=>{g.useProgram(this.Pk.p);g.bindVertexArray(this.vao);g.uniform2f(this.Pk.u.R,W,H);g.uniform2f(this.Pk.u.kay,0,this._ky||0);g.uniform1i(this.Pk.u.d,0);g.uniform1i(this.Pk.u.d2,1);g.uniform3fv(this.Pk.u.arka,alt.map((v,i)=>kar(v,ust[i],.55)));g.enable(g.BLEND);g.blendFunc(g.ONE,g.ONE_MINUS_SRC_ALPHA)};
  /* 1 yansıma */
  g.bindFramebuffer(g.FRAMEBUFFER,this.fb);g.viewport(0,0,this.rw,this.rh);g.clearColor(0,0,0,0);g.clear(g.COLOR_BUFFER_BIT);this._ky=0;this.hazir();ciz(1);
  /* 2 gök ve su */
  const sk=this.sk,kuc=sk<1;g.bindFramebuffer(g.FRAMEBUFFER,kuc?this.sf:null);if(kuc)g.viewport(0,0,this.sw,this.sh);else g.viewport(0,0,W,H);g.disable(g.BLEND);g.useProgram(this.Ps.p);g.bindVertexArray(this.vao);const u=this.Ps.u;g.uniform2f(u.R,W*sk,H*sk);g.uniform1f(u.hy,(hy+kyy*.3)*sk);g.uniform1f(u.t,t);g.uniform1f(u.cx,cx*sk);g.uniform1f(u.mot,1);g.uniform3fv(u.ust,ust);g.uniform3fv(u.alt,alt);g.uniform3fv(u.su,su);g.uniform3fv(u.par,par);g.activeTexture(g.TEXTURE0);g.bindTexture(g.TEXTURE_2D,this.ft);g.uniform1i(u.yan,0);
  const hl=[],hg=[];hl.push(cx,by,H*.42,Math.max(0,e*.9));hg.push(e>0?Math.exp(-e*.75)*1.5*(1-kis(s*2)):0);const sy=s-Math.round(s),gec=1-Math.min(1,Math.abs(sy)*2);hl.push(cx,by,H*.34,(t*.42)%1.6);hg.push(.16*Math.exp(-((t*.42)%1.6)*1.5)*(e>1||s>.1?1:0));hl.push(cx,by,H*.40,1.5*(1-Math.abs(sy)*2));hg.push(.9*Math.abs(sy)*2*kis(3-Math.abs(sy)*6)*(s>.02?1:0));g.uniform4fv(u.hal,hl.map((v,i)=>i%4<3?v*sk:v));g.uniform1fv(u.hg,hg);g.drawArrays(g.TRIANGLE_STRIP,0,4);
  if(kuc){g.bindFramebuffer(g.FRAMEBUFFER,null);g.viewport(0,0,W,H);g.useProgram(this.Pb.p);g.bindTexture(g.TEXTURE_2D,this.st);g.uniform1i(this.Pb.u.d,0);g.uniform1f(this.Pb.u.t,t);g.drawArrays(g.TRIANGLE_STRIP,0,4)}
  /* 3 öndekiler */
  this._ky=kyy;this.hazir();
  if(this.yap){this.yap.bas();this.yap.yuzen(W,H,hy,t,kis((e-1.2)/3)*(1-.4*kis(s-.7)),cx,this.kar_(s));this.yap.ciz(W,H,par);this.hazir()}
  ciz(0);this.ucan(1,s,t,cx,fx,fy);
  if(this.yap&&e>0&&e<7){this.yap.bas();this.yap.patlama(cx,by-.02*H,H,e,W,true,1-kis(s*1.6));this.yap.ciz(W,H,par)}
 }
 /* yağmur karışımı: son: hikâye bölümüne inerken gül yaprağına döner */
 kar_(s,son=0){const N=this.D.length,i=Math.floor(kis(s,0,N-1));return son>0?{a:N-1,b:N,k:son}:{a:i,b:Math.min(N-1,i+1),k:kis((s-i-.06)/.88)}}
 yog(s,S){const k=kis(S/260),f=s-Math.floor(s);return kar(kar(.16,1,k),.62+.38*Math.sin(f*Math.PI)+.3*kis(1-Math.abs(s-6)),kis(s-.3))}
 ucan(yon,s,t,cx,fx,fy){const{W,H,dik,D}=this,e=t-CARP;const kx=dik?W/H*1.02:Math.min(1.08,W/H/1.78*1.04);for(let i=0;i<D.length;i++){const d=i-s;if(Math.abs(d)>.95)continue;D[i].u.forEach((v,j)=>{let[m,x,y,b,z,a]=v;if(Math.abs(x)>.44&&y<.18)y-=.13;if((z>=.0?1:-1)!==yon||!this.T['m/'+m])return;const ar=Math.sign(d)*Math.pow(kis(Math.abs(d)-.10,0,1),1.25);const gx=dik?0:ar*(1.05+z*.55)*W;let gy=d&&dik?-ar*(1.25+z*.9)*H:0,bb=1,al=1-yum((Math.abs(d)-.7)/.2);if(i===0&&s<.5){const q=e-.25-j*.13;if(q<0)return;const w=1-Math.exp(-q*3.4)*Math.cos(q*3.1);gy+=(1-w)*H*.62;bb=.55+.45*w;al*=kis(q*6)}
   const X=cx+gx+x*H*kx+fx*(z*3.2)+Math.sin(t*.6+j*2+i)*H*.006,Y=(dik?.30:.45)*H+y*H*(dik?.62:1)+gy+fy*(z*3)+Math.sin(t*.8+j*1.7)*H*.010;const o=this.oran['m/'+m],B=b*H*bb*(dik?.56:1);const w=o>1?B:B*o,h=o>1?B/o:B;const lod=z>=.5?2.3:z<-.2?1.9:0;this.q(X,Y,w,h,{d:this.T['m/'+m],don:(a*Math.PI/180)+Math.sin(t*.5+j)*.05+ar*.9,lod,al})})}}
}
window.Bevira={Sahne,Yaprak,resim,bitmap,kis,yum,kar,renk,CARP,DUS};
})();
