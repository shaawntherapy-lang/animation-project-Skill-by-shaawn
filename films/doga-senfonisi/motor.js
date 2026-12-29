/* Doğanın Senfonisi – WebGL2 sahne motoru. Her kare yalnız t'den hesaplanır. */
(()=>{
const W=1080,H=1920,cv=document.getElementById('gl'),gl=cv.getContext('webgl2',{preserveDrawingBuffer:true,antialias:false,alpha:false});
gl.getExtension('EXT_color_buffer_float');gl.getExtension('OES_texture_float_linear');gl.getExtension('EXT_color_buffer_half_float');
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),sm=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},mix=(a,b,k)=>a+(b-a)*k,TAU=Math.PI*2;
const eo=x=>1-Math.pow(1-cl(x),3),eio=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const R=i=>{let x=Math.imul(i^0x9E3779B9,0x85ebca6b);x^=x>>>13;x=Math.imul(x,0xc2b2ae35);x^=x>>>16;return(x>>>0)/4294967296};
const V0='#version 300 es\nlayout(location=0)in vec2 a;void main(){gl_Position=vec4(a,0,1);}';
const HD='#version 300 es\nprecision highp float;out vec4 o;const vec2 RS=vec2(1080.,1920.);\n';
function prog(v,f){const p=gl.createProgram();for(const[s,t]of[[v,gl.VERTEX_SHADER],[f,gl.FRAGMENT_SHADER]]){const h=gl.createShader(t);gl.shaderSource(h,s);gl.compileShader(h);if(!gl.getShaderParameter(h,gl.COMPILE_STATUS))throw new Error(gl.getShaderInfoLog(h));gl.attachShader(p,h)}gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw new Error(gl.getProgramInfoLog(p));const u={},n=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);for(let i=0;i<n;i++){const q=gl.getActiveUniform(p,i);u[q.name]=[gl.getUniformLocation(p,q.name),q.type]}
 return{p,set(o){gl.useProgram(p);let k=0;for(const n in u){const[l,t]=u[n],v=o[n];if(t===gl.SAMPLER_2D){gl.activeTexture(gl.TEXTURE0+k);gl.bindTexture(gl.TEXTURE_2D,v);gl.uniform1i(l,k++);continue}if(v===undefined)throw new Error('uniform '+n);t===gl.FLOAT?gl.uniform1f(l,v):t===gl.FLOAT_VEC2?gl.uniform2fv(l,v):t===gl.FLOAT_VEC3?gl.uniform3fv(l,v):gl.uniform4fv(l,v)}}}}
/* ---- plaka: derinlik kabartması, AO, akış haritası, bulut gölgesi, sis, buhar, düzlem yansıma ---- */
const PL=prog(V0,HD+`uniform sampler2D T,D,M,N;uniform vec4 C,P,L,K,X;uniform vec3 G;uniform vec2 VP;uniform float t;
vec4 n4(vec2 p){return texture(N,p);}
void main(){vec2 v=vec2(gl_FragCoord.x/RS.x,1.-gl_FragCoord.y/RS.y);vec2 e=(v-.5)*vec2(.5625,1.);float s=sin(C.w),c=cos(C.w);e=mat2(c,s,-s,c)*e;vec2 q=e/vec2(.5625,1.)/C.z+C.xy,p=q;float d=.4;
for(int i=0;i<6;i++){d=textureLod(D,p,0.).r;p=q+(d-P.w)*(P.xy-(q-VP)*P.z);}
p=clamp(p,.002,.998);vec4 m=texture(M,p);vec2 dt=texture(D,p).rg;d=dt.r;
float gust=n4(p*vec2(.8,1.6)-vec2(t*.09,t*.02)).r;vec2 w=vec2(sin(t*2.6+p.x*22.+p.y*31.+gust*9.),.35*sin(t*2.1+p.x*17.))*m.g*K.w*(.4+1.6*gust)*(.25+d);
vec2 u=p+w;
if(X.x!=0.){vec2 z=(p-vec2(.504,.5005))*vec2(1.,1.77778);float r=length(z),k=1.-smoothstep(.424,.430,r);float cs=cos(X.x),sn=sin(X.x);vec2 y=mat2(cs,sn,-sn,cs)*z;vec3 A=texture(T,p).rgb,B=texture(T,y/vec2(1.,1.77778)+vec2(.504,.5005)).rgb;
 float sh=1.+.22*dot(normalize(z+1e-4),vec2(-.75,-.65))*smoothstep(.05,.4,r);o=vec4(mix(A,B*sh,k),1.);}
else{ if(X.y>0.){vec2 z=(p-vec2(.4,.70))*vec2(1.,1.778);u=vec2(.4,.70)+(z*(1.-X.y*smoothstep(.62,.08,length(z))*(.6+.4*d)))/vec2(1.,1.778);}
 o=vec4(texture(T,u).rgb,1.);}
float sky=m.r*smoothstep(K.x,K.x-.07,p.y)*smoothstep(.07,.2,distance(p*vec2(1,1.778),L.xy*vec2(1,1.778)));
if(sky>.002){vec2 fl=vec2(1.,-.12)+(n4(p*1.3).gb-.5)*1.6;float a=fract(t*.085+.25*n4(p*.7).r),b=fract(a+.5);vec3 A=texture(T,p-fl*a*.045).rgb,B=texture(T,p-fl*b*.045).rgb;o.rgb=mix(o.rgb,mix(A,B,abs(2.*a-1.)),sky);}
float gx=texture(D,p+vec2(.004,0)).r-d,gy=texture(D,p+vec2(0,.00225)).r-d;vec2 ld=normalize(L.xy-p+1e-4);
o.rgb*=1.+clamp(-dot(vec2(gx,gy),ld)*3.2,-.16,.26)*(1.-m.b);
o.rgb*=mix(1.,dt.g,.5);
float land=(1.-m.r)*(1.-m.b);vec2 gp=vec2((p.x-.5)/(.12+d),1./(.15+d));float cs=smoothstep(.38,.62,n4(gp*.09+vec2(t*.028,t*.012)).r);o.rgb*=mix(1.,mix(.58,1.12,cs),X.w*land);
if(m.b>.01&&K.z>0.){vec2 np=vec2((p.x-.5)/(.3+p.y-K.y),1./(.25+p.y-K.y));vec2 rp=(n4(np*.5+vec2(t*.02,t*.05)).rg-.5);float dy=p.y-K.y;vec2 r=vec2(p.x+rp.x*.035,K.y-dy*1.15+rp.y*.05);vec3 rf=textureLod(T,clamp(r,.0,1.),2.5+3.*n4(np*1.7).g).rgb;
 float wet=smoothstep(.3,.7,n4(np*.35).b);float f=K.z*m.b*(.28+.6*exp(-max(dy,0.)*5.))*(.45+.75*wet);o.rgb=mix(o.rgb,o.rgb*.62+rf*.95,clamp(f,0.,.85));}
vec2 fw=n4(p*vec2(1.1,1.9)+vec2(-t*.018,t*.006)).rg-.5;float mi=n4(p*vec2(.7,1.7)+fw*.35+vec2(-t*.03,0.)).r;float band=exp(-pow((p.y-L.w)*7.,2.));o.rgb=mix(o.rgb,G*1.05,clamp(L.z*band*smoothstep(.3,.75,mi)*(1.-smoothstep(.25,.7,d)),0.,.8));
if(X.z>0.){vec2 z=p-vec2(.455,.40);float up=-z.y;float wd=.035+.55*max(up,0.);vec2 f2=n4(p*vec2(1.6,1.)+vec2(0.,t*.10)).rg-.5;float a=fract(t*.16),b=fract(a+.5);float A=n4(p*vec2(1.5,.8)+f2*.22+vec2(.13,a*.35)).r,B=n4(p*vec2(1.5,.8)+f2*.22+vec2(.61,b*.35)).r;float st=mix(A,B,abs(2.*a-1.));
 float ms=exp(-pow((z.x+f2.x*.1-.05*up)/wd,2.))*smoothstep(-.02,.06,up)*(1.-smoothstep(.22,.40,up));float k=X.z*ms*smoothstep(.36,.72,st);o.rgb=o.rgb+(vec3(1.,.93,.84)-o.rgb*.6)*k*.75;}
}`);
/* ---- ürün: 0 ürün, 1 düşen gölge, 2 yansıma, 3 temas gölgesi ---- */
const PQ='#version 300 es\nlayout(location=0)in vec2 a;uniform vec4 Q;uniform vec2 S;out vec2 v;void main(){v=a*.5+.5;vec2 p=Q.xy+vec2((v.x-.5)*Q.z+S.x*(1.-v.y),-(1.-v.y)*Q.w);if(S.y<0.)p=Q.xy+vec2((v.x-.5)*Q.z+S.x*(1.-v.y),(1.-v.y)*Q.w*-S.y);if(S.y>1.)p=Q.xy+(v-.5)*Q.zw;gl_Position=vec4(p/vec2(540.,-960.)+vec2(-1.,1.),0,1);}';
const PR=prog(PQ,HD+`in vec2 v;uniform sampler2D I,N;uniform vec3 G;uniform vec4 U;uniform vec2 L;uniform float t;
void main(){vec2 u=v;
if(U.x<.5){vec4 c=texture(I,u,-.6);float b=textureLod(I,u+vec2(L.x*.03,L.y*.02),4.6).a;float rim=clamp(1.-b,0.,1.)*c.a;vec3 k=c.rgb*mix(vec3(1.),G,.10);k*=1.-.34*exp(-(1.-u.y)*26.);k+=c.a*G*pow(rim,1.6)*U.z;float sw=exp(-pow((u.x+u.y*.35-U.w)*7.,2.));k+=c.a*G*sw*.16;o=vec4(k,c.a)*U.y;}
else if(U.x<1.5){float a=textureLod(I,u,2.2+3.*(1.-u.y)).a;o=vec4(vec3(.02,.015,.02)*a,a)*U.y*pow(u.y,.9);}
else if(U.x<2.5){vec2 r=(texture(N,vec2(gl_FragCoord.x/900.,1./(.35+(1.-u.y)))+vec2(t*.02,t*.06)).rg-.5);vec4 c=textureLod(I,u+r*vec2(.09,.05)*(1.-u.y+.15),1.+3.*(1.-u.y));o=c*U.y*pow(u.y,2.2);}
else{vec2 e=(v-.5)*2.;float a=exp(-dot(e,e)*3.2)*(1.-smoothstep(.7,1.,length(e)));o=vec4(0.,0.,0.,a*U.y);}
}`);
/* ---- yaprak / ışık tozu ---- */
const PV='#version 300 es\nlayout(location=0)in vec2 a;layout(location=1)in vec4 i0;layout(location=2)in vec4 i1;layout(location=3)in vec4 i2;out vec2 v;flat out vec4 f;void main(){v=a;f=i2;vec2 p=i0.xy+mat2(i1.xy,i1.zw)*a;gl_Position=vec4(p/vec2(540.,-960.)+vec2(-1.,1.),0,1);}';
const PE=prog(PV,HD+`in vec2 v;flat in vec4 f;uniform sampler2D I;uniform vec3 G;/* f: hücre, alfa, ışık, lod */
void main(){if(f.x<0.){float d=dot(v,v);float a=exp(-d*5.)-.0067;if(d>1.)discard;o=vec4(G*(a*f.z)*f.y,0.);return;}
vec2 c=vec2(mod(f.x,4.),floor(f.x/4.));vec2 u=(c+v*.5+.5)/vec2(4.,3.);vec4 k=textureLod(I,u,f.w);float tr=(1.-abs(v.y))*.35;k.rgb*=f.z*(1.+tr*G)*(.86+.30*dot(v,vec2(.55,-.6)));o=k*f.y;}`);
/* ---- altın tel ---- */
const PT=prog('#version 300 es\nlayout(location=0)in vec4 a;out vec2 v;void main(){v=a.zw;gl_Position=vec4(a.xy/vec2(540.,-960.)+vec2(-1.,1.),0,1);}',HD+'in vec2 v;void main(){float d=v.x*v.x;o=vec4((vec3(1.,.86,.52)*exp(-d*90.)*2.6+vec3(1.,.62,.2)*exp(-d*7.)*.34*(1.-d))*v.y,0.);}');
/* ---- geçiş ---- */
const PM=prog(V0,HD+`uniform sampler2D A,B,N;uniform float k,md,t;void main(){vec2 g=gl_FragCoord.xy/RS;if(k<=0.){o=texture(A,g);return;}vec2 v=vec2(g.x,1.-g.y);vec4 n=texture(N,v*vec2(.9,1.6)+vec2(t*.02,0));float h=n.r*.40+n.g*.05;float b=md<.5?1.-v.y:md<1.5?length((v-.5)*vec2(.5625,1.))*1.05:md<2.5?v.x:abs(v.y-.54)*1.5;float th=(h+b*.75)/1.28;float x=k*1.60-.30;float m=smoothstep(th-.27,th+.27,x);float e=4.*m*(1.-m);vec2 r=(n.rb-.5)*e*.035;vec3 c=mix(texture(A,g+r).rgb,texture(B,g-r).rgb,m);o=vec4(c+vec3(1.,.88,.66)*pow(e,1.6)*.20,mix(texture(A,g+r).a,texture(B,g-r).a,m));}`);
/* ---- ışıma ---- */
const PB=prog(V0,HD+'uniform sampler2D A;uniform vec2 r;uniform float th;void main(){vec2 g=gl_FragCoord.xy/r,q=1./RS;vec4 c=vec4(0);for(int i=0;i<4;i++){vec2 f=vec2(i&1,i>>1)*2.-1.;c+=min(texture(A,g+f*q),3.);}c*=.25;float l=max(c.r,max(c.g,c.b));o=vec4(c.rgb*smoothstep(th,th+.35,l)*max(c.a*c.a,smoothstep(1.02,1.5,l)),1.);}');
const PG=prog(V0,HD+'uniform sampler2D A;uniform vec2 r,d;void main(){vec2 g=gl_FragCoord.xy/r;vec3 c=texture(A,g).rgb*.196;c+=(texture(A,g+d*1.41).rgb+texture(A,g-d*1.41).rgb)*.297;c+=(texture(A,g+d*3.29).rgb+texture(A,g-d*3.29).rgb)*.094;c+=(texture(A,g+d*5.2).rgb+texture(A,g-d*5.2).rgb)*.011;o=vec4(c,1.);}');
const PS=prog(V0,HD+'uniform sampler2D A;uniform vec2 r,s;void main(){vec2 g=gl_FragCoord.xy/r,z=vec2(s.x,1.-s.y);vec2 d=(z-g)/30.;float j=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));vec3 c=vec3(0);float w=1.;for(int i=0;i<30;i++){vec2 p=g+d*(float(i)+j);c+=min(texture(A,clamp(p,0.,1.)).rgb,1.)*w;w*=.955;}o=vec4(c/16.,1.);}');
const PF=prog(V0,HD+`uniform sampler2D A,B,Bw,Ry;uniform vec4 F;uniform vec3 G;uniform float t;
void main(){vec2 g=gl_FragCoord.xy/RS;vec2 v=vec2(g.x,1.-g.y);vec4 c4=texture(A,g);vec3 c=c4.rgb;float ac=mix(.22,1.,clamp(c4.a,0.,1.));c*=mix(1.,F.x,ac);c+=(texture(B,g).rgb*.40+texture(Bw,g).rgb*.34)*mix(.5,1.,ac)+texture(Ry,g).rgb*G*F.y*ac;
c*=1.-F.z*smoothstep(.40,.27,v.y)*(.62+.38*smoothstep(.95,.35,v.x));
vec2 q=(v-.5)*vec2(.8,1.);c*=1.-.62*pow(dot(q,q)*1.9,1.5);
c=mix(c,1.-exp(-(c-.72)*2.1)*.28-0.*c,step(.72,c)*1.);c=clamp(c,0.,1.);c=mix(c,c*c*(3.-2.*c),.16);
float l=dot(c,vec3(.3,.59,.11));c=mix(vec3(l),c,1.05);c+=mix(vec3(-.004,.002,.010),vec3(.012,.005,-.008),l);
float n=fract(sin(dot(gl_FragCoord.xy+fract(t*7.13)*173.,vec2(12.9898,78.233)))*43758.5453);o=vec4(c*(1.-F.w)+(n-.5)*.022,1.);}`);
/* ---- kaynaklar ---- */
const quad=gl.createBuffer(),va=gl.createVertexArray();gl.bindVertexArray(va);gl.bindBuffer(gl.ARRAY_BUFFER,quad);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);
const vi=gl.createVertexArray(),ib=gl.createBuffer(),MX=1400,ia=new Float32Array(MX*12);gl.bindVertexArray(vi);gl.bindBuffer(gl.ARRAY_BUFFER,quad);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);gl.bindBuffer(gl.ARRAY_BUFFER,ib);gl.bufferData(gl.ARRAY_BUFFER,ia.byteLength,gl.DYNAMIC_DRAW);for(let k=0;k<3;k++){gl.enableVertexAttribArray(k+1);gl.vertexAttribPointer(k+1,4,gl.FLOAT,false,48,k*16);gl.vertexAttribDivisor(k+1,1)}
const vt=gl.createVertexArray(),tb=gl.createBuffer(),TM=60000,ta=new Float32Array(TM*4);gl.bindVertexArray(vt);gl.bindBuffer(gl.ARRAY_BUFFER,tb);gl.bufferData(gl.ARRAY_BUFFER,ta.byteLength,gl.DYNAMIC_DRAW);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,4,gl.FLOAT,false,0,0);
function fbo(w,h){const x=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,x);gl.texStorage2D(gl.TEXTURE_2D,1,gl.RGBA16F,w,h);for(const[k,v]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,k,v);const f=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,f);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,x,0);return{f,x,w,h}}
const FA=fbo(W,H),FB=fbo(W,H),FM=fbo(W,H),B1=fbo(270,480),B2=fbo(270,480),C1=fbo(90,160),C2=fbo(90,160),RY=fbo(270,480);
const TX={};
function load(n,src,o={}){return new Promise((ok,no)=>{const im=new Image();im.onload=()=>{const x=TX[n]=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,x);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,!!o.a);gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL,gl.NONE);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,im);gl.generateMipmap(gl.TEXTURE_2D);const w=o.r?gl.REPEAT:gl.CLAMP_TO_EDGE;gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,w);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,w);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);ok()};im.onerror=()=>no(new Error('yok: '+src));im.src=src})}
const to=(F)=>{gl.bindFramebuffer(gl.FRAMEBUFFER,F?F.f:null);gl.viewport(0,0,F?F.w:W,F?F.h:H)};
const full=(P,o)=>{gl.bindVertexArray(va);P.set(o);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)};
/* ==== SAHNELER ==== her biri u=yerel zaman; ürün: [ad, plaka x, plaka y(taban), yükseklik px, derinlik] */
const S=window.SAHNE,P=window.URUN,ENV=window.ENV;
const env=t=>{const x=cl(t*60,0,ENV.length-1.001),i=x|0;return mix(ENV[i],ENV[i+1],x-i)};
function cam(s,u){const k=s.cam,q=u/s.d,e=q; return{cx:mix(k.x[0],k.x[1],e),cy:mix(k.y[0],k.y[1],e),z:k.z[0]*Math.pow(k.z[1]/k.z[0],e),r:mix(k.r[0],k.r[1],e),px:mix(k.p[0],k.p[1],e),py:mix(k.p[2],k.p[3],e),dl:mix(k.dl[0],k.dl[1],e),f:k.f}}
/* plaka noktası -> ekran px */
function proj(s,c,x,y,d){const g=(d-c.f),qx=(x-g*(c.px+s.vp[0]*c.dl))/(1-g*c.dl),qy=(y-g*(c.py+s.vp[1]*c.dl))/(1-g*c.dl);let ex=(qx-c.cx)*c.z*.5625,ey=(qy-c.cy)*c.z;const co=Math.cos(c.r),si=Math.sin(c.r);return[((co*ex+si*ey)/.5625+.5)*W,(-si*ex+co*ey+.5)*H,c.z/(1-g*c.dl)]}
let N=0;
function sp(x,y,a,b,c,d,cell,al,li,lod){if(N>=MX)return;const o=N++*12;ia[o]=x;ia[o+1]=y;ia[o+2]=0;ia[o+3]=0;ia[o+4]=a;ia[o+5]=b;ia[o+6]=c;ia[o+7]=d;ia[o+8]=cell;ia[o+9]=al;ia[o+10]=li;ia[o+11]=lod}
function flush(G){if(!N)return;gl.bindVertexArray(vi);gl.bindBuffer(gl.ARRAY_BUFFER,ib);gl.bufferSubData(gl.ARRAY_BUFFER,0,ia,0,N*12);PE.set({I:TX.sprite,G});gl.enable(gl.BLEND);gl.blendFuncSeparate(gl.ONE,gl.ONE_MINUS_SRC_ALPHA,gl.ZERO,gl.ONE);gl.drawArraysInstanced(gl.TRIANGLE_STRIP,0,4,N);gl.disable(gl.BLEND);N=0}
/* 3B dönen yaprak: kamera z>0 yakın */
function leaf(i,x,y,z,size,cell,t,al,li=1){const f=1100/Math.max(120,1100-z),s=size*f,a=R(i*7+1)*TAU+t*(R(i*7+2)-.5)*2.4,b=R(i*7+3)*TAU+t*(1.1+R(i*7+4)*1.7),g=R(i*7+5)*TAU+t*(.6+R(i*7+6));
 const ca=Math.cos(a),sa=Math.sin(a),cb=Math.cos(b)*.86+.14,cg=.16+.84*Math.abs(Math.cos(g)),h=.55*Math.sin(b)*.5;const X=540+(x-540)*f,Y=960+(y-960)*f,bl=Math.abs(z)/170;
 sp(X,Y,ca*s*cg,sa*s*cg,(-sa*cb+ca*h)*s,(ca*cb+sa*h)*s,cell,al*cl(1.25-bl*.10,.35,1),li*(.72+.38*Math.abs(Math.cos(b+.6))),cl(bl,0,4.2)+.2)}
/* ---- altın tel yolları: s∈[0,1] -> [x,y,z] (px) ---- */
const wv=(s,t,A)=>A*Math.sin(Math.PI*s)*(Math.sin(s*31+t*21)*.55+Math.sin(s*17-t*27)*.45);
const sar=(q,x0,y0,a,b,h,k)=>{/* arkadan in, tabanda halka */if(q<.3){const g=eio(q/.3);return[mix(x0,a+k*h,g),mix(y0,b-4,g)-60*Math.sin(g*Math.PI),-1+q/.3*.9]}const an=(q-.3)/.7*TAU*1.6;return[a+Math.cos(an)*k*h*(1+.12*(q-.3)),b+8+Math.sin(an)*k*h*.27,Math.sin(an)]};
const YOL={
 dugum(s,t){const a=s*TAU*5.2,w=.35*t;const e=Math.pow(Math.abs(2*s-1),14);let x=Math.sin(a*1.0+.4)*.62+Math.sin(a*2.33+1.1+w)*.36+Math.sin(a*3.9+w*1.3)*.16,y=Math.cos(a*1.27+w*.7)*.55+Math.sin(a*2.9+2.)*.33+Math.cos(a*4.3-w)*.14,z=Math.sin(a*1.7+w);const c=Math.cos(w*.8),n=Math.sin(w*.8);return[mix(500+(x*c-z*.5*n)*330,s<.5?-80:1160,e),mix(1150+y*330,1150,e),(z*c+x*n)]},
 duz(s,t){return[-60+1200*s,1070+wv(s,t,60*env(t)),1]},
 govde(s,t){const k=sm(.0,1,s);return[mix(-60,1140,s),1572+22*Math.sin(s*9+t*1.4)+wv(s,t,26*env(t)),1]},
 imbik(s,t,o){const[a,b,h]=o.sise;if(s<.36){const q=s/.36;return[mix(1130,a+h*.10,eio(q)),mix(505,b-h*.80,q*q*(1.6-.6*q))+wv(q,t,18*env(t))-60*Math.sin(q*Math.PI),mix(1,-1,sm(.56,.68,q))]}return sar((s-.36)/.64,a+h*.10,b-h*.80,a+h*.10,b+6,h,.43)},
 tarla(s,t,o){const[a,b,h]=o.sise;if(s<.4){const q=s/.4;return[mix(-80,a-h*.12,q),mix(930,b-h*.72,eio(q))+46*Math.sin(q*9-t*2)*(1-q*q)+wv(q,t,22*env(t)),mix(1,-1,sm(.62,.74,q))]}return sar((s-.4)/.6,a-h*.12,b-h*.72,a,b+2,h,.52)},
 tas(s,t){const c=proj(S[4],cam(S[4],t-S[4].t),.504,.5005,.75),an=s*TAU*3.2+t*.9,r=74+s*330;return[c[0]+Math.cos(an)*r,c[1]+Math.sin(an)*r,1]},
 cay(s,t,o){const[a,b,h]=o.sise;if(s<.42){const q=s/.42;return[mix(1140,a+h*.06,eio(q)),mix(700,b-h*.6,q)+64*Math.sin(q*7-t*1.3)*(1-q)+wv(q,t,22*env(t)),mix(1,-1,sm(.50,.62,q))]}return sar((s-.42)/.58,a+h*.06,b-h*.6,a,b+4,h,.40)},
 halka(s,t,o){const g=s*TAU*2.4-.5+t*.5,r=mix(505,560,s)+14*Math.sin(s*9+t);return[540+Math.cos(g)*r,mix(1392,1420,s)+Math.sin(g)*r*.27+wv(s,t,10*env(t)),Math.sin(g)]}
};
let TN=0;
function rib(pts,w,I,from,to){/* pts:[x,y,int] */const n=pts.length;for(let i=0;i<n-1;i++){const p=pts[i],q=pts[i+1],a=pts[Math.max(0,i-1)],b=pts[Math.min(n-1,i+2)];let x1=q[0]-a[0],y1=q[1]-a[1],x2=b[0]-p[0],y2=b[1]-p[1],l1=Math.hypot(x1,y1)||1,l2=Math.hypot(x2,y2)||1;x1=-y1/l1*w;const n1y=(q[0]-a[0])/l1*w,n2x=-(b[1]-p[1])/l2*w,n2y=(b[0]-p[0])/l2*w;const A=p[2]*I,B=q[2]*I;if(A+B<.004)continue;if(TN>TM-7)return;
 for(const v of[[p[0]+x1,p[1]+n1y,1,A],[p[0]-x1,p[1]-n1y,-1,A],[q[0]+n2x,q[1]+n2y,1,B],[q[0]+n2x,q[1]+n2y,1,B],[p[0]-x1,p[1]-n1y,-1,A],[q[0]-n2x,q[1]-n2y,-1,B]]){ta.set(v,TN*4);TN++}}}
function drawT(){if(!TN)return;gl.bindVertexArray(vt);gl.bindBuffer(gl.ARRAY_BUFFER,tb);gl.bufferSubData(gl.ARRAY_BUFFER,0,ta,0,TN*4);PT.set({});gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE);gl.drawArrays(gl.TRIANGLES,0,TN);gl.disable(gl.BLEND);TN=0}
const NP=520;
function tel(t,ctx,on){/* on: true ön, false arka */const Y=window.TEL;let i=0;while(i<Y.length-1&&t>=Y[i+1][0])i++;const cur=Y[i],prev=Y[Math.max(0,i-1)],k=i?eio((t-cur[0])/cur[2]):1,out=[],al=mix(prev[3]??1,cur[3]??1,k)*(1-sm(25.6,26.1,t)*.0);
 for(let n=0;n<NP;n++){const s=n/(NP-1),b=YOL[cur[1]](s,t,ctx[cur[1]]||ctx._);let x=b[0],y=b[1],z=b[2];if(k<1){const a=YOL[prev[1]](s,t,ctx[prev[1]]||ctx._);x=mix(a[0],x,k);y=mix(a[1],y,k);z=mix(a[2],z,k)}const fr=sm(-.16,.16,z);const run=.72+.5*Math.pow(.5+.5*Math.sin(s*14-t*5),6);out.push([x,y,(on?fr:1-fr)*run*sm(0,.02,s)*sm(1,.98,s)*cl(cur[4]?(t-cur[4]<0?0:1):1)*sm(0,.05,(s<=eo((t+.6)/1.6)*1.06?1:0))])}
 rib(out,26,al*(.75+.7*env(t)));}
/* ---- fraktal ağaç ---- */
const AG=[];(function dal(x,y,a,l,w,g,t0,id){const T=.30*Math.pow(.88,g),x2=x+Math.cos(a)*l*1.06,y2=y+Math.sin(a)*l;AG.push({x,y,x2,y2,w,g,t0,T,id,uc:g>=8});if(g>=8)return;const n=g<2?2:(R(id*3+5)>.72?3:2);for(let i=0;i<n;i++){const s=(i-(n-1)/2)*(n==2?1.12:.80),q=id*3+i+1;dal(x2,y2,a+s*(.40+.20*R(q*11))+(R(q*13)-.5)*.34-(a+Math.PI/2)*.16,l*(.60+.27*R(q*17)),w*.72,g+1,t0+T*.82,q)}})(0,0,-Math.PI/2,212,1,0,0,1);
function agac(t,t0,ox,oy,al){const u=t-t0;if(u<0)return;const e=env(t);const sw=(x,y)=>{const h=-y/700;return[ox+x+Math.sin(t*1.5+y*.006)*16*h*h*(1+e)+Math.sin(t*3.1+x*.02)*3*h,oy+y]};for(const b of AG){const k=eo((u-b.t0)/b.T);if(k<=0)continue;const a=sw(b.x,b.y),c=sw(mix(b.x,b.x2,k),mix(b.y,b.y2,k)),m=sw(mix(b.x,b.x2,k*.5)+ (R(b.id)-.5)*8,mix(b.y,b.y2,k*.5));rib([[a[0],a[1],1],[m[0],m[1],1],[c[0],c[1],1]],7+20*b.w,al*(.16+.75*b.w)*(.8+.5*e))}
 for(const b of AG)if(b.uc){const q=eo((u-b.t0-b.T)/.5);if(q<=0)continue;const c=sw(b.x2,b.y2),i=b.id;if(R(i*5)<.8)leaf(i,c[0],c[1],0,(13+15*R(i*9))*q,(i%4),t*.35,al,.92);else sp(c[0],c[1],9,0,0,9,-1,al*q*(.5+.5*Math.sin(t*4+i)),1.3,0)}}
/* ---- parçacıklar ---- */
const GOLD=[1,.72,.34];
function toz(t,n,sd,al,box,vy=-14,vx=10,sz=1){for(let i=0;i<n;i++){const a=R(sd+i*5),b=R(sd+i*5+1),c=R(sd+i*5+2),z=R(sd+i*5+3);const L=box[3]-box[1],X=box[2]-box[0];const y=box[1]+(((b*L+t*vy*(.5+z))%L)+L)%L,x=box[0]+(((a*X+t*vx*(.4+z)+24*Math.sin(t*.8+i))%X)+X)%X,s=(3+9*z*z)*sz;sp(x,y,s,0,0,s,-1,al*(.35+.65*Math.pow(.5+.5*Math.sin(t*(1+2*c)+i*2.4),2))*sm(0,60,Math.min(x-box[0],box[2]-x)),.95,0)}}
function patla(t,t0,n,sd,cells,cx,cy,al){const u=t-t0;if(u<0||u>4)return;for(let i=0;i<n;i++){const q=sd+i*9,a=R(q)*TAU,e=.25+.75*R(q+1),v=150+330*R(q+7)+(420+900*R(q+2))*(1-Math.exp(-u*1.7))/1.7,z=-300+(R(q+3)*1150)*(1-Math.exp(-u*1.3))*1.05;const x=cx+Math.cos(a+u*.35)*v*.75*e+60*Math.sin(u*2+i),y=cy+Math.sin(a+u*.35)*v*e+110*u*u*.35-60*u;leaf(q,x,y,z,14+27*R(q+4)*R(q+4)+6*R(q+6),cells[i%cells.length],u,al*sm(0,.12,u)*(1-sm(2.1,3.3,u+R(q+5)*.7)),1.05)}}
function dus(t,n,sd,cells,al,sz=20,vy=95,vx=-35){for(let i=0;i<n;i++){const q=sd+i*9,z=-420+R(q+3)*1000,y=-150+((R(q)*2300+t*vy*(.7+.6*R(q+1)))%2300),x=-150+((((R(q+2)*1400+t*vx*(.6+R(q+4)))%1400)+1400)%1400)+45*Math.sin(t*1.1+i);leaf(q,x,y,z,sz*(.8+.5*R(q+5)),cells[i%cells.length],t,al)}}
function girdap(t,t0,n,sd,al,on){const u=t-t0;if(u<0)return;const g=eo(u/1.6);for(let i=0;i<n;i++){const q=sd+i*9,h=(R(q)+u*(.05+.05*R(q+1)))%1,a=R(q+2)*TAU+u*(1.25-.5*h)+h*5,r=(330+330*R(q+3))*mix(1.7,1,g)*(1-.35*h),x=530+Math.cos(a)*r,z=Math.sin(a),y=1420-h*1000+Math.sin(a)*r*.20+20*Math.sin(u*2+i);if((z>0)!==on)continue;const kut=on?1-sm(60,130,x)*sm(1020,950,x)*sm(820,900,y)*sm(1530,1460,y):1;if(kut<.02)continue;leaf(q,x,y,z*270-(on?0:90),17+13*R(q+4),i%12,t,al*g*kut*sm(0,.08,h)*sm(1,.8,h)*(on?1:.92),on?1.05:.82)}}
/* ---- sahne çizimi ---- */
function ctxOf(t){const c={_:{}};for(const s of S){if(t<s.t-.05||t>s.t+s.d+1.6)continue;const m=cam(s,t-s.t);if(s.urun&&s.tel){const a=s.urun[0],p=proj(s,m,a[1],a[2],a[4]);c[s.tel]={sise:[p[0],p[1],a[3]*p[2]]}}}for(const k of['imbik','tarla','cay'])if(!c[k])c[k]={sise:[540,1420,620]};return c}
function sahne(s,t,F,ctx){const u=t-s.t,c=cam(s,u);to(F);gl.disable(gl.BLEND);full(PL,{T:TX[s.k],D:TX[s.k+'_d'],M:TX[s.k+'_m'],N:TX.noise,C:[c.cx,c.cy,c.z,c.r],P:[c.px,c.py,c.dl,c.f],L:[s.sun[0],s.sun[1],s.mist[0],s.mist[1]],K:[s.sky,s.ref,s.wet,s.sway],X:[s.don?s.don*(u+.6):0,s.nefes?s.nefes*(.5-.5*Math.cos(u*1.1)):0,s.buhar||0,s.bulut||0],G:s.col,VP:s.vp,t});
 if(s.k==='z1'){girdap(t,s.t+.5,120,9100,1,false);flush(s.col)}
 if(s.tel||s.k==='z1'){tel(t,ctx,false);drawT()}
 if(s.urun){gl.bindVertexArray(va);gl.enable(gl.BLEND);gl.blendFuncSeparate(gl.ONE,gl.ONE_MINUS_SRC_ALPHA,gl.ZERO,gl.ONE);const pr=s.urun.map(a=>{const p=proj(s,c,a[1],a[2],a[4]);const h=a[3]*p[2],w=h*P[a[0]][0]/P[a[0]][1];return{n:a[0],x:p[0],y:p[1],h,w}});const sx=proj(s,c,s.sun[0],s.sun[1],0)[0];
  for(const q of pr){const D=(o)=>{PR.set({I:TX[q.n],N:TX.noise,G:s.col,L:[cl((sx-q.x)/500,-1,1),-.5],t,...o});gl.drawArrays(gl.TRIANGLE_STRIP,0,4)};const kk=(q.x-sx)*.42;
   D({Q:[q.x+6,q.y+2,q.w,q.h],S:[cl(kk,-190,190),-.42],U:[1,s.golge??.55,0,0]});D({Q:[q.x,q.y,q.w,q.h],S:[0,-.62],U:[2,s.yans??.4,0,0]});D({Q:[q.x,q.y-2,q.w*1.35,q.w*.20],S:[0,2],U:[3,.85,0,0]})}
  gl.blendFuncSeparate(gl.ONE,gl.ONE_MINUS_SRC_ALPHA,gl.ZERO,gl.ONE_MINUS_SRC_ALPHA);for(const q of pr){PR.set({I:TX[q.n],N:TX.noise,G:s.col,L:[cl((sx-q.x)/500,-1,1),-.5],t,Q:[q.x,q.y,q.w,q.h],S:[0,0],U:[0,1,s.kontur??.5,-.4+2.2*((u-s.parla)/1.5)]});gl.drawArrays(gl.TRIANGLE_STRIP,0,4)}gl.disable(gl.BLEND)}
 if(s.k==='r3'){dus(t,16,3000,[0,1,2,3],.95,19,80,-25);toz(t,70,3300,.8,[0,200,700,1500],-10,6)}
 if(s.k==='r1')toz(t,60,100,.7,[0,0,1080,1500],-12,8);
 if(s.k==='r2')toz(t,60,500,.6,[0,700,1080,1900],-22,14);
 if(s.k==='d2'){toz(t,130,700,.9,[0,600,1080,1900],-30,60,.9)}
 if(s.k==='j1'){dus(t,14,5000,[4,5,6,7],1,24,70,-60);toz(t,60,5300,.6,[0,500,1080,1800],-16,-10)}
 if(s.k==='z1')toz(t,110,6000,.8,[0,300,1080,1900],-26,8);
 const dc=proj(s,c,.504,.5005,.75);if(s.k==='d1')for(let i=0;i<260;i++){const c=dc;const q=8000+i*6,l=(R(q)+u*(.32+.25*R(q+1)))%1,a=R(q+2)*TAU+u*.55+l*1.1,r=500+l*330*(.5+R(q+3));sp(c[0]+Math.cos(a)*r,c[1]+Math.sin(a)*r,3+7*R(q+4),0,0,3+7*R(q+4),-1,.55*sm(0,.12,l)*sm(1,.5,l),1.0,0)}
 flush(s.k==='d1'?[1,.93,.8]:GOLD)}
let cur=-1;
function render(t){let i=0;while(i<S.length-1&&t>=S[i+1].t)i++;const s=S[i],pv=S[i-1],k=i?cl((t-s.t)/s.gd):1,ctx=ctxOf(t);let src;
 sahne(s,t,FB,ctx);if(k<1){sahne(pv,t,FA,ctx)}
 to(FM);full(PM,k<1?{A:FA.x,B:FB.x,N:TX.noise,k:sm(0,1,k)*.999+.0005,md:s.md,t}:{A:FB.x,B:FB.x,N:TX.noise,k:0,md:0,t});
 /* ağaç + tel + ön yapraklar */
 const ta_=sm(4.15,4.5,t)*(1-sm(6.6,7.5,t));if(ta_>0){const p=proj(S[1],cam(S[1],t-S[1].t),.5,.79,.62);agac(t,4.25,p[0],p[1],ta_);drawT();flush(GOLD)}
 tel(t,ctx,true);drawT();
 patla(t,3.95,130,20,[0,1,2,3],520,1150,1);patla(t,6.55,46,2000,[0,1,2,3],540,1000,.95);patla(t,11.2,60,2600,[8,9,10,11],540,1050,.95);patla(t,15.45,64,2900,[4,5,6,7],540,1000,1);patla(t,18.35,120,4200,[0,1,5,8,2,6,3,9,4,10,7,11],540,1150,1);
 if(t>18.8)girdap(t,18.85,120,9100,1,true);flush(GOLD);
 /* ışıma */
 const sn=q=>{const c=cam(q,t-q.t),p=proj(q,c,q.sun[0],q.sun[1],0);return[p[0]/W,p[1]/H]};let z=sn(s),G=s.col.slice(),ry=s.isin,kr=s.kar;if(k<1){const z0=sn(pv);z=[mix(z0[0],z[0],k),mix(z0[1],z[1],k)];G=G.map((v,j)=>mix(pv.col[j],v,k));ry=mix(pv.isin,ry,k);kr=mix(pv.kar,kr,k)}
 to(B1);full(PB,{A:FM.x,r:[270,480],th:.80});to(RY);full(PS,{A:B1.x,r:[270,480],s:z});
 const bl=(a,b,r,d)=>{to(b);full(PG,{A:a.x,r,d:[d/r[0],0]});to(a);full(PG,{A:b.x,r,d:[0,d/r[1]]})};
 to(C1);full(PG,{A:B1.x,r:[90,160],d:[.004,0]});bl(B1,B2,[270,480],1);bl(C1,C2,[90,160],1);bl(C1,C2,[90,160],1.9);bl(RY,B2,[270,480],1.2);
 const vur=Math.exp(-Math.max(0,t-4)*3.2)*(t>=4?1:0)*.38+Math.exp(-Math.max(0,t-19)*3)*(t>=19?1:0)*.16;
 to(null);full(PF,{A:FM.x,B:B1.x,Bw:C1.x,Ry:RY.x,F:[1+.05*(env(t)-.5)+vur,ry*(.85+.4*env(t)),kr,0],G,t})}
window.MOTOR={render,ready:Promise.all([...S.flatMap(s=>[load(s.k,'assets/img/'+s.k+'.jpg'),load(s.k+'_d','assets/img/'+s.k+'_d.png'),load(s.k+'_m','assets/img/'+s.k+'_m.png')]),load('noise','assets/img/noise.png',{r:1}),load('sprite','assets/img/sprite.png',{a:1}),...Object.keys(P).map(n=>load(n,'assets/img/'+n+'.png',{a:1}))])};
})();
