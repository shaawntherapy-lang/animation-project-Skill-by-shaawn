// "Güneş Nereye Gider?" - EcoBe Vitamin C Serum, 36 sn, 1080x1920, 60 fps
// Boyama kareleri Google görsel aracından; güneş, ışık yayılması, damla, el, su, dal ve toz bu dosyada hesaplanır.
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <string>
#include <algorithm>
#include <functional>
using namespace std;
typedef float f;
const int W=1080,H=1920,MW=540,MH=960;
struct V{f x,y,z;V(f a=0):x(a),y(a),z(a){}V(f a,f b,f c):x(a),y(b),z(c){}};
V operator+(V a,V b){return{a.x+b.x,a.y+b.y,a.z+b.z};} V operator-(V a,V b){return{a.x-b.x,a.y-b.y,a.z-b.z};}
V operator*(V a,f s){return{a.x*s,a.y*s,a.z*s};} V operator*(V a,V b){return{a.x*b.x,a.y*b.y,a.z*b.z};}
f dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} V nrm(V a){return a*(1/sqrtf(dot(a,a)+1e-9f));}
f cl(f x,f a=0,f b=1){return x<a?a:x>b?b:x;} f ss(f a,f b,f x){x=cl((x-a)/(b-a));return x*x*(3-2*x);}
f mx(f a,f b,f t){return a+(b-a)*t;} V mx(V a,V b,f t){return a+(b-a)*t;}
f eo(f x){x=1-cl(x);return 1-x*x*x;} // yavaş biten
V scr(V a,V b){return{1-(1-a.x)*(1-cl(b.x)),1-(1-a.y)*(1-cl(b.y)),1-(1-a.z)*(1-cl(b.z))};}
f hs(int a,int b=0,int c=0){unsigned h=a*374761393u+b*668265263u+c*2147483647u;h=(h^(h>>13))*1274126177u;return((h^(h>>16))&0xffffff)/16777216.f;}
f ns(f x,f y,int s=0){int i=floorf(x),j=floorf(y);f u=x-i,v=y-j;u=u*u*(3-2*u);v=v*v*(3-2*v);return mx(mx(hs(i,j,s),hs(i+1,j,s),u),mx(hs(i,j+1,s),hs(i+1,j+1,s),u),v);}
f fb(f x,f y,int o=4,int s=0){f a=.5,r=0;for(int i=0;i<o;i++){r+=a*ns(x,y,s+i);x=x*2.03f+17;y=y*2.03f+5;a*=.5f;}return r;}
struct Res{vector<unsigned char>a[2];vector<f>m;
 void yukle(const string&s,bool map){for(int l=0;l<2;l++){int w=l?1440:2160,h=l?2560:3840;a[l].resize(size_t(w)*h*3);FILE*F=fopen(("veri/"+s+".l"+to_string(l)).c_str(),"rb");if(!F||fread(a[l].data(),1,a[l].size(),F)!=a[l].size()){fprintf(stderr,"yok %s\n",s.c_str());exit(1);}fclose(F);}
  if(map){m.resize(MW*MH*5);FILE*F=fopen(("veri/"+s+".map").c_str(),"rb");if(!F||fread(m.data(),4,m.size(),F)!=m.size())exit(1);fclose(F);}}
 V al(f u,f v,int l)const{int w=l?1440:2160,h=l?2560:3840;f x=cl(u)*w-.5f,y=cl(v)*h-.5f;x=cl(x,0,w-1.001f);y=cl(y,0,h-1.001f);int i=x,j=y;f p=x-i,q=y-j;const unsigned char*t=a[l].data();size_t o=(size_t(j)*w+i)*3;const unsigned char*A=t+o,*B=A+3,*C=A+w*3,*D=C+3;f k0=(1-p)*(1-q)/255,k1=p*(1-q)/255,k2=(1-p)*q/255,k3=p*q/255;
  return{A[0]*k0+B[0]*k1+C[0]*k2+D[0]*k3,A[1]*k0+B[1]*k1+C[1]*k2+D[1]*k3,A[2]*k0+B[2]*k1+C[2]*k2+D[2]*k3};}
 f hr(f u,f v,int c)const{f x=cl(cl(u)*MW-.5f,0,MW-1.001f),y=cl(cl(v)*MH-.5f,0,MH-1.001f);int i=x,j=y;f p=x-i,q=y-j;const f*A=&m[(j*MW+i)*5+c];return mx(mx(A[0],A[5],p),mx(A[MW*5],A[MW*5+5],p),q);}
};
struct Fr{vector<V>c;Fr():c(W*H){}V&at(int x,int y){return c[y*W+x];}
 V s(f x,f y)const{x=cl(x,0,W-1.001f);y=cl(y,0,H-1.001f);int i=x,j=y;f p=x-i,q=y-j;const V*A=&c[j*W+i];return mx(mx(A[0],A[1],p),mx(A[W],A[W+1],p),q);}};

Res R[8];enum{A1,A2,B1,B2,C1,E1,E2,G1};
struct Kam{f u=.5,v=.5,z=1;f px=0,py=0;f ax=.5,ay=.5;};
// id2: aynı çizimin başka ışığı; mk: piksel piksel hangi ışıkta olduğumuz
struct Sahne{int id,id2=-1;Kam k;f ruz=1,bulut=1,t0=0;function<f(f,f,V)>mk;f don=0;f sx=0,sy=0,sg=0;};
void uvEkran(const Kam&k,f u,f v,f&x,f&y){x=((u-k.u)*k.z+k.ax)*W;y=((v-k.v)*k.z+k.ay)*H;}
f karl(V c){return dot(c,V(.3,.55,.15));}
V zemin(const Sahne&S,f x,f y,f t){const Res&r=R[S.id];const Kam&k=S.k;f u=(x/W-k.ax)/k.z+k.u,v=(y/H-k.ay)/k.z+k.v;int L=k.z>1.35f?0:1;
 if(k.px||k.py){f d=r.hr(u,v,0);for(int i=0;i<2;i++)d=r.hr(u+k.px*d,v+k.py*d,0);u+=k.px*d;v+=k.py*d;}
 f u0=u,v0=v;f rz=r.hr(u,v,4)*S.ruz,sk=r.hr(u,v,2),su=r.hr(u,v,3),kk=r.hr(u,v,1);
 if(rz>.01f){f g=ns(u*3-t*.55f,v*2.2f+t*.1f,3)-.5f;
  if(S.id==E1){u+=rz*(.010f*sinf(t*1.5f+v*7)+.005f*sinf(t*2.7f+v*15+u*6));v+=rz*.004f*sinf(t*1.9f+u*9);}
  else if(S.id==B1){f a=.0075f*sinf(t*1.25f+u*2.2f)+.004f*sinf(t*2.1f+v*4);u+=rz*(a*.6f+.006f*g);v+=rz*(a*.8f+.0016f*sinf(t*3.0f+u*40+v*30));}
  else{u+=rz*(.011f*g+.0022f*sinf(t*3.1f+u*70+v*40));v+=rz*.003f*g;}}
 if(S.id==A1&&kk>.01f){f b=ss(.80f,.90f,v)*ss(.955f,.89f,v)*ss(.60f,.66f,u),h=ss(.685f,.74f,v)*ss(.80f,.745f,v)*ss(.655f,.70f,u);
  u+=kk*(b*(.010f*sinf(t*2.0f+v*30)+.004f*sinf(t*3.4f+v*70+u*40))+h*(.006f*sinf(t*2.3f+v*46)+.003f*sinf(t*3.9f+v*80)));}
 if(su>.01f){f a=.0022f*sinf(v*240+t*1.6f+u*22)+.003f*(ns(u*26+t*.35f,v*46,5)-.5f),b=.0032f*(ns(u*18,v*52-t*.7f,6)-.5f);u+=a*su;v+=b*su;} // displacement: deniz
 if(S.id==C1){f dx=u-.5f,dy=(v-.503f)*1.7778f,d=sqrtf(dx*dx+dy*dy),w=ss(.402f,.378f,d);if(w>0){f an=S.don*w,ca=cosf(an),sa=sinf(an);f X=dx*ca-dy*sa,Y=dx*sa+dy*ca;
   f am=w*ss(.02f,.10f,d)*.0052f;X+=am*(fb(X*13+t*.25f,Y*13,3,9)-.45f)*2;Y+=am*(fb(X*13+7,Y*13-t*.25f,3,10)-.45f)*2;u=.5f+X;v=.503f+Y/1.7778f;}} // limonun içi yavaşça döner, suyu akar
 bool ak=sk>.02f&&(S.id==A1||S.id==G1);f am=0,fx=0,fy=0;if(ak){f me=S.id==A1?.35f:.6f;fx=(u-me)*.5f+(fb(u*6,v*6,3,9)-.45f)*.35f+.10f;fy=(v-.62f)*.42f+(fb(u*6+9,v*6,3,10)-.45f)*.3f;am=.0072f*sk*S.bulut*(t-S.t0);} // flow map: bulut
 V c=r.al(u-fx*am,v-fy*am,L);
 if(S.id2>=0){f m=cl(S.mk(u0,v0,c));if(m>0)c=mx(c,R[S.id2].al(u-fx*am,v-fy*am,L),m);}
 if(S.id==A1&&S.sg>0){ // hesaplanmış güneş diski: ufkun arkasına iner, yaprağın arkasında kalır
  f dx=(u0-S.sx),dy=(v0-S.sy)*1.7778f,d=sqrtf(dx*dx+dy*dy),yp=ss(.36f,.58f,karl(r.al(u,v,1)));
  if(v0<.601f){f o=ss(.0f,.5f,sk+.0f)*yp*ss(.6005f,.5985f,v0);f gn=expf(-d*d/.0065f)*.55f+expf(-d*7)*.35f;c=scr(c,V(1,.72,.30)*(gn*S.sg*max(o,.25f)));c=mx(c,V(1,.965,.80),ss(.0415f,.0385f,d)*o*S.sg);}
  if(su>.05f){f w=.018f+.55f*(v0-.598f),g=expf(-dx*dx/(w*w)),p=ss(.42f,.80f,ns(u0*90+t*.6f,v0*620-t*1.6f,12));c=scr(c,V(1,.76,.38)*(g*p*S.sg*su*.95f));}}
 else if(su>.3f){f g=ns(u*230+t*.5f,v*900,12)*(.5f+.5f*sinf(t*3+floorf(v*900)*1.7f+floorf(u*60)));c=c+V(1,.98,.9)*(ss(.80f,.97f,g)*(S.id==G1?.32f:.10f)*su);}
 return c;}
void sahne(Fr&F,const Sahne&S,f t){for(int y=0;y<H;y++)for(int x=0;x<W;x++)F.at(x,y)=zemin(S,x+.5f,y+.5f,t);}
// ---- kabarcık: ince film renkleri, kırılma, parıltı ----
void kabarcik(Fr&F,const Fr&G,f cx,f cy,f r,int sd,f t,f al=1,f gu=1){if(r<1.2f||al<=0)return;f gr=r*1.03f+2;int x0=max(0,(int)(cx-gr)),x1=min(W-1,(int)(cx+gr)),y0=max(0,(int)(cy-gr)),y1=min(H-1,(int)(cy+gr));
 f wob=gu<1?1:1+.02f*sinf(t*3+sd);for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){f dx=(x+.5f-cx)/r*wob,dy=(y+.5f-cy)/r/wob,d2=dx*dx+dy*dy,d=sqrtf(d2),e=cl((1-d)*r+.5f);if(e<=0)continue;f nz=sqrtf(max(0.f,1-d2)),fr=powf(1-nz,2.6f);
  V c=F.at(x,y);f kr=powf(d,5)*.55f;V b=G.s(cx+dx*r*(1-kr*1.6f*gu),cy+dy*r*(1-kr*1.6f*gu));
  f th=nz*1.4f+dy*.55f+fb(dx*1.6f+t*.22f+sd,dy*1.6f-t*.17f,3,sd)*1.7f;V ir(.5f+.5f*cosf(6.283f*(th)),.5f+.5f*cosf(6.283f*(th+.36f)),.5f+.5f*cosf(6.283f*(th+.68f)));
  V o=mx(b,scr(b,V(.92,.97,1)*((.10f+.75f*fr)*gu)+ir*((.10f+.55f*fr)*gu)),1);f rim=ss(.9f,.975f,d)*ss(1.0f,.985f,d);o=scr(o,V(1)*(rim*.55f));
  f hx=dx+.42f,hy=dy+.46f,an=atan2f(hy,hx);f h1=expf(-(hx*hx*22+hy*hy*22));f ar=expf(-powf((d-.80f)/.045f,2))*ss(.75f,.98f,-(dx*.68f+dy*.73f)/max(d,.01f));f h2=expf(-powf((d-.84f)/.04f,2))*ss(.86f,.99f,(dx*.68f+dy*.73f)/max(d,.01f));(void)an;
  o=scr(o,V(1,1,1)*cl(h1*.75f+ar*.95f)+V(1,.96,.86)*(h2*.55f));F.at(x,y)=mx(c,o,e*al);}}
void nokta(Fr&F,f cx,f cy,f r,V c,f a){int x0=max(0,(int)(cx-r*3)),x1=min(W-1,(int)(cx+r*3)),y0=max(0,(int)(cy-r*3)),y1=min(H-1,(int)(cy+r*3));for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){f d=((x+.5f-cx)*(x+.5f-cx)+(y+.5f-cy)*(y+.5f-cy))/(r*r);f w=a*expf(-d*1.4f);if(w>.004f){V&p=F.at(x,y);p=scr(p,c*w);}}}
void golge(Fr&F,f cx,f cy,f rx,f ry,f yum,f a){int x0=max(0,(int)(cx-rx*2.2f)),x1=min(W-1,(int)(cx+rx*2.2f)),y0=max(0,(int)(cy-ry*2.2f)),y1=min(H-1,(int)(cy+ry*2.2f));for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){f d=sqrtf(powf((x-cx)/rx,2)+powf((y-cy)/ry,2));f w=a*ss(1+yum,1-yum,d);V&p=F.at(x,y);p=p*mx(V(1),V(.42,.52,.62),w);}}
// ---- ayrı RGBA katman: fraktal çay dalı, yaprak, taç yaprağı ----
struct Kat{vector<f>p;Kat():p(size_t(W)*H*4,0.f){}void sil(){fill(p.begin(),p.end(),0.f);}
 void koy(int x,int y,V c,f a){if(x<0||y<0||x>=W||y>=H||a<=0)return;f*q=&p[(size_t(y)*W+x)*4];q[0]=mx(q[0],c.x,a);q[1]=mx(q[1],c.y,a);q[2]=mx(q[2],c.z,a);q[3]=q[3]+(1-q[3])*a;}};
void kapsul(Kat&K,f ax,f ay,f bx,f by,f ra,f rb,V c){f m=max(ra,rb)+2;int x0=max(0,(int)(min(ax,bx)-m)),x1=min(W-1,(int)(max(ax,bx)+m)),y0=max(0,(int)(min(ay,by)-m)),y1=min(H-1,(int)(max(ay,by)+m));f dx=bx-ax,dy=by-ay,l2=dx*dx+dy*dy+1e-6f,l=sqrtf(l2);
 for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){f px=x+.5f-ax,py=y+.5f-ay,h=cl((px*dx+py*dy)/l2),r=mx(ra,rb,h),qx=px-dx*h,qy=py-dy*h,d=sqrtf(qx*qx+qy*qy),e=cl(r-d+.5f);if(e<=0)continue;f sd=(px*dy-py*dx)/l/max(r,.5f);f tx=.9f+.2f*ns(x*.08f,y*.3f,21);V cc=mx(c*1.35f,c*.62f,ss(-.7f,.8f,sd))*tx;if(r-d<1.6f)cc=c*.35f;K.koy(x,y,cc,e);}}
void yaprak(Kat&K,f cx,f cy,f an,f L,f ge,int sd,f isik){if(L<3)return;f ca=cosf(an),sa=sinf(an);int x0=max(0,(int)(cx-L-3)),x1=min(W-1,(int)(cx+L+3)),y0=max(0,(int)(cy-L-3)),y1=min(H-1,(int)(cy+L+3));f w=L*.21f*ge;
 V k1=mx(V(.42,.64,.24),V(.62,.78,.34),hs(sd,3)),k2=mx(V(.10,.34,.12),V(.18,.46,.14),hs(sd,4));
 for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){f px=x+.5f-cx,py=y+.5f-cy,s=(px*ca+py*sa)/L,q=-px*sa+py*ca;if(s<0||s>1)continue;q+=L*.10f*sinf(s*3.1f)*(hs(sd,1)-.5f)*2;f wd=w*powf(sinf(3.1416f*powf(s,.78f)),.9f)*(1+.035f*sinf(s*L*.9f));f e=cl(wd-fabsf(q)+.5f);if(e<=0)continue; // alpha maske: tırtıklı kenar
  f n=q/max(w,1.f);V c=mx(k1,k2,ss(-1.1f,1.5f,n+.2f*sinf(s*5)));f dm=fabsf(fmodf(s*9+fabsf(n)*1.4f,1)-.5f)*2;c=c*(1-.16f*ss(.78f,1,dm));c=mx(c,V(.80,.92,.48),ss(max(1.f,L*.012f),0,fabsf(q))*.75f);c=c+V(.30,.34,.05)*(isik*ss(.2f,-.9f,n));if(wd-fabsf(q)<max(1.3f,L*.012f))c=c*.62f;K.koy(x,y,c,e);}}
// özyineleme: dal kendini tekrar ederek büyür
void dal(Kat&K,f x,f y,f an,f L,f r,int der,int sd,f b,f t,f isik){if(b<=0||der<0)return;f g=cl(b),sal=.035f*sinf(t*1.6f+der*1.3f+sd)*(5-der);an+=sal;int n=5;f px=x,py=y,a=an;for(int i=0;i<n;i++){f u=(i+1.f)/n;if(u>g+1.f/n)break;f st=L/n*min(1.f,(g-(f)i/n)*n);if(st<=0)break;a+=(hs(sd,i,7)-.5f)*.34f;f nx=px+cosf(a)*st,ny=py+sinf(a)*st;kapsul(K,px,py,nx,ny,r*mx(1,.62f,(f)i/n)*g,r*mx(1,.62f,u)*g,V(.42,.36,.20));px=nx;py=ny;
   if(der<=2){f yb=cl(b*1.2f-u);int yon=(i&1)?1:-1;yaprak(K,px,py,a+yon*(.75f+.3f*hs(sd,i,2))+.06f*sinf(t*2.3f+i+sd),yb*(L*.42f+22)*(.7f+.5f*hs(sd,i,5)),1.1f,sd*31+i,isik);}
   if(der>0&&i>=1){f bb=(b-.35f-u*.35f)*1.25f;if(bb>0&&(i+sd)%2==0)dal(K,px,py,a+((i%4<2)?1:-1)*(.55f+.35f*hs(sd,i,9)),L*.62f,r*.58f,der-1,sd*7+i+1,bb,t,isik);}}
 if(g>=1){yaprak(K,px,py,a,cl(b-1)*(L*.36f+26),1,sd*13+5,isik);if(der>0)dal(K,px,py,a+(hs(sd,8)-.5f)*.5f,L*.66f,r*.6f,der-1,sd*5+3,b-.85f,t,isik);}}
void bulan(vector<f>&p,int ch,int rad){if(rad<1)return;vector<f>q(p.size());f k=1.f/(2*rad+1);for(int gec=0;gec<2;gec++){
  for(int y=0;y<H;y++)for(int c=0;c<ch;c++){f s=0;auto P=[&](int x)->f{return p[(size_t(y)*W+min(max(x,0),W-1))*ch+c];};for(int x=-rad;x<=rad;x++)s+=P(x);for(int x=0;x<W;x++){q[(size_t(y)*W+x)*ch+c]=s*k;s+=P(x+rad+1)-P(x-rad);}}
  vector<f>s(W*ch,0.f);auto Q=[&](int y){return &q[size_t(min(max(y,0),H-1))*W*ch];};for(int y=-rad;y<=rad;y++){f*a=Q(y);for(int i=0;i<W*ch;i++)s[i]+=a[i];}for(int y=0;y<H;y++){f*o=&p[size_t(y)*W*ch];f*a=Q(y+rad+1),*b=Q(y-rad);for(int i=0;i<W*ch;i++){o[i]=s[i]*k;s[i]+=a[i]-b[i];}}}}
void bas(Fr&F,Kat&K,int bl,f op=1){ // katman çarpımlı alfaya çevrilip bulanıklaşır
 for(size_t i=0;i<K.p.size();i+=4)if(K.p[i+3]>0&&K.p[i+3]<1){} 
 if(bl>0){for(size_t i=0;i<K.p.size();i+=4)for(int c=0;c<3;c++)K.p[i+c]*=K.p[i+3]>0?1:0;bulan(K.p,4,bl);}
 for(int i=0;i<W*H;i++){f a=K.p[i*4+3];if(a<.002f)continue;V c(K.p[i*4],K.p[i*4+1],K.p[i*4+2]);if(bl>0)F.c[i]=F.c[i]*(1-a*op)+c*op;else F.c[i]=mx(F.c[i],c,a*op);}}
// ---- volumetrik ışık: güneşe doğru yürü, bulut/yaprak ışığı keser ----
void huzme(Fr&F,f sx,f sy,f guc,f t,V renk){const int q=6,w=W/q,h=H/q;vector<f>l(w*h),o(w*h);for(int y=0;y<h;y++)for(int x=0;x<w;x++){V c=F.at(x*q+3,y*q+3);l[y*w+x]=ss(.30f,.95f,dot(c,V(.3,.5,.2)));}
 for(int y=0;y<h;y++)for(int x=0;x<w;x++){f px=x,py=y,dx=(sx/q-px),dy=(sy/q-py),D=sqrtf(dx*dx+dy*dy)+1,s=0;int n=26;f j=hs(x,y);for(int i=0;i<n;i++){f a=(i+j)/n*.75f;int X=px+dx*a,Y=py+dy*a;s+=(X<0||Y<0||X>=w||Y>=h)?.75f:l[Y*w+X];}s/=n;f an=atan2f(dy,dx);f st=ns(an*13+t*.10f,t*.07f,31)*.6f+ns(an*31-t*.13f,3,32)*.4f;o[y*w+x]=powf(s,1.5f)*ss(.36f,.72f,st)*expf(-D/(h*.62f))*1.6f;}
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){f fx=cl((x+.5f)/q-.5f,0,w-1.01f),fy=cl((y+.5f)/q-.5f,0,h-1.01f);int i=fx,j=fy;f p=fx-i,r=fy-j;f*A=&o[j*w+i];f v=mx(mx(A[0],A[1],p),mx(A[w],A[w+1],p),r)*guc;V&c=F.at(x,y);c=scr(c,renk*v);}}
void parla(Fr&F,f es,f guc){const int q=4,w=W/q,h=H/q;vector<V>b(w*h),a;for(int y=0;y<h;y++)for(int x=0;x<w;x++){V s;for(int j=0;j<q;j+=2)for(int i=0;i<q;i+=2)s=s+F.at(x*q+i,y*q+j);s=s*.25f;f l=max(s.x,max(s.y,s.z));b[y*w+x]=s*(ss(es,1.05f,l));}
 for(int g=0;g<3;g++){int r=5+g*5;a=b;for(int y=0;y<h;y++){V s;for(int x=-r;x<=r;x++)s=s+a[y*w+min(max(x,0),w-1)];for(int x=0;x<w;x++){b[y*w+x]=s*(1.f/(2*r+1));s=s+a[y*w+min(x+r+1,w-1)]-a[y*w+max(x-r,0)];}}a=b;for(int x=0;x<w;x++){V s;for(int y=-r;y<=r;y++)s=s+a[min(max(y,0),h-1)*w+x];for(int y=0;y<h;y++){b[y*w+x]=s*(1.f/(2*r+1));s=s+a[min(y+r+1,h-1)*w+x]-a[max(y-r,0)*w+x];}}}
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){f fx=cl((x+.5f)/q-.5f,0,w-1.01f),fy=cl((y+.5f)/q-.5f,0,h-1.01f);int i=fx,j=fy;f p=fx-i,r=fy-j;V*A=&b[j*w+i];V v=mx(mx(A[0],A[1],p),mx(A[w],A[w+1],p),r);V&c=F.at(x,y);c=scr(c,v*guc);}}
// ---- yazı ----
vector<f>TX[9];void yazi(Fr&F,int n,f y0,f a,f sil){if(a<=0)return;auto&T=TX[n];if(T.empty()){T.resize(1080*420*5);FILE*q=fopen(("veri/t"+to_string(n)+".txt").c_str(),"rb");if(!q||fread(T.data(),4,T.size(),q)!=T.size())exit(1);fclose(q);}
 int oy=roundf(y0+(1-eo(a))*26);for(int y=0;y<420;y++){int Y=y+oy;if(Y<0||Y>=H)continue;for(int x=0;x<W;x++){f*p=&T[(y*1080+x)*5];if(p[3]<.003f&&fabsf(p[4])<.003f)continue;f g=ss(0,1,(a*1.7f-x/1080.f*.7f))*(1-sil);V&c=F.at(x,Y);c=c*mx(V(1),V(.45,.55,.72),fabsf(p[4])*g*(p[4]<0?0:1));if(p[4]<0)c=mx(c,V(.97,.985,1),-p[4]*g*.75f);c=mx(c,V(p[0],p[1],p[2]),p[3]*g);}}}

// ---- ürün ----
vector<f>UR;int uw,uh;
void urunCiz(Fr&F,f cx,f by,f s,f al,bool ters,V ton,f sag){f w=uw*s,h=uh*s;int x0=max(0,(int)(cx-w*.5f-20)),x1=min(W-1,(int)(cx+w*.5f+20)),y0=max(0,(int)(ters?by-2:by-h-2)),y1=min(H-1,(int)(ters?by+h:by+2));
 for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){f X=x+.5f,Y=y+.5f,b0=1;if(ters){f d=(Y-by)/140;X+=(2+7*d)*sinf(Y*.06f-sag*2.1f)+5*d*(ns(X*.012f,Y*.05f-sag*.7f,98)-.5f)*2;b0=ss(1590,1550,Y)*.80f*ss(h*.60f,0,Y-by);if(b0<=0)continue;}
  f u=(X-cx)/s+uw*.5f,v=ters?uh-(Y-by)/s:uh+(Y-by)/s;if(u<0||v<0||u>=uw-1||v>=uh-1)continue;int i=u,j=v;f p=u-i,q=v-j,c[4];for(int k=0;k<4;k++){f*A=&UR[(size_t(j)*uw+i)*4+k];c[k]=mx(mx(A[0],A[4],p),mx(A[uw*4],A[uw*4+4],p),q);}
  if(c[3]<.004f)continue;V b(c[0],c[1],c[2]);if(!ters){f n=(u/uw-.5f)*2;b=b*mx(V(1.0,.985,.955),V(.935,.95,.975),ss(-.6f,1,n))*(1-.10f*ss(uh-50,uh,v));if(v<uh*.395f)b=b*mx(V(.965,.955,.94),V(.93,.945,.97),ss(-.5f,1,n));}b=b*ton;V&o=F.at(x,y);o=mx(o,b,c[3]*al*b0);}}
// ---- altın damla: şeffaf, içinden arka plan ters kırılır, içi ışır ----
void altin(Fr&F,const Fr&G,f cx,f cy,f r,f uz,f t,f al=1){if(r<1||al<=0)return;f ust=r*(1+1.5f*uz);for(int y=max(0,(int)(cy-ust-3));y<=min(H-1,(int)(cy+r+3));y++)for(int x=max(0,(int)(cx-r-3));x<=min(W-1,(int)(cx+r+3));x++){f dy=(y+.5f-cy)/r,dx=(x+.5f-cx)/r;f q=dy<0?dy/(1+1.5f*uz):dy,g=dy<0?mx(1.f,sqrtf(max(0.f,1+q))*1.02f,min(1.f,uz*1.2f)):1;dx/=max(g,.02f);f d=sqrtf(dx*dx+q*q);f e=cl((1-d)*r*max(g,.3f)+.5f);if(e<=0)continue;
  f nz=sqrtf(max(0.f,1-d*d));V b=G.s(cx-dx*r*1.6f,cy-q*r*1.6f);V o=mx(b,V(1,.70,.12),.55f)*(.62f+.35f*nz);o=scr(o,V(1,.80,.28)*(ss(-.2f,1.f,q*.7f+dx*.25f)*.75f*(1-.4f*d)));o=o*(1-.45f*ss(.80f,1,d));o=scr(o,V(1,.86,.45)*(ss(.9f,.99f,d)*ss(.1f,.9f,q)*.5f));f hx=dx+.36f,hy=q+.40f;o=scr(o,V(1,1,.95)*cl(expf(-(hx*hx*26+hy*hy*18))*1.1f+expf(-(powf(dx-.42f,2)*40+powf(q-.45f,2)*60))*.55f));(void)t;o=scr(o,V(1,.74,.20)*(.42f+.30f*ss(-.6f,.8f,q)));V&c=F.at(x,y);c=mx(c,o,e*al);}}
void toz(Fr&F,int n,int sd,f t,f al,f hiz,V renk,f y0=0,f y1=1,f by=1){if(al<=0)return;for(int i=0;i<n;i++){f h=(y1-y0)*H,x=hs(i,1,sd)*W+46*sinf(t*(.35f+.5f*hs(i,5,sd))+i*1.7f),y=y1*H-fmodf(hs(i,2,sd)*h+t*hiz*(.5f+hs(i,6,sd))+h*9,h);f s=.25f+.75f*powf(.5f+.5f*sinf(t*(1.1f+hs(i,3,sd))+i*2),2),k=ss(y1*H,y1*H-140,y)*ss(y0*H,y0*H+140,y),r=(1.6f+3.4f*powf(hs(i,4,sd),2))*by;nokta(F,x,y,r,V(1,.97,.80),s*k*al);nokta(F,x,y,r*4.2f,renk,s*k*al*.34f);}}
// ---- kesik kol katmanı: dirsekten dönen gerçek hareket ----
struct Kol{int w=0,h=0;f x0,y0;vector<f>p;void yukle(const char*ad){FILE*F=fopen(("veri/"+string(ad)+".kat").c_str(),"rb");f b[4];if(!F||fread(b,4,4,F)!=4)exit(1);w=b[0];h=b[1];x0=b[2];y0=b[3];p.resize(size_t(w)*h*4);if(fread(p.data(),4,p.size(),F)!=p.size())exit(1);fclose(F);}
 bool al(f X,f Y,f*c)const{f x=(X-x0)*20/7-.5f,y=(Y-y0)*20/7-.5f;if(x<0||y<0||x>=w-1||y>=h-1)return false;int i=x,j=y;f a=x-i,b=y-j;const f*A=&p[(size_t(j)*w+i)*4];for(int k=0;k<4;k++)c[k]=mx(mx(A[k],A[k+4],a),mx(A[w*4+k],A[w*4+4+k],a),b);return c[3]>.004f;}};
// ekran->kaynak piksel (756x1344)
void kolCiz(Fr&F,const Kam&k,f d,const Kol&L,function<void(f&,f&)>ters,f op,V ton=V(1)){for(int y=0;y<H;y++)for(int x=0;x<W;x++){f u=((x+.5f)/W-k.ax)/k.z+k.u+k.px*d,v=((y+.5f)/H-k.ay)/k.z+k.v+k.py*d;f X=u*756,Y=v*1344;ters(X,Y);f c[4];if(!L.al(X,Y,c))continue;V&o=F.at(x,y);o=mx(o,V(c[0],c[1],c[2])*ton,c[3]*op);}}
Kol KE;Kat K;
const f LM[7][3]={{.503f,.526f,.27f},{.690f,.340f,.17f},{.134f,.492f,.17f},{.850f,.539f,.16f},{.256f,.162f,.17f},{.223f,.755f,.18f},{.787f,.764f,.17f}};
const f YANK[7]={6.9f,8.35f,8.85f,9.35f,9.85f,10.3f,10.75f};
const f VUR[3]={22.18f,22.72f,23.26f}; // parmakların yanağa değdiği anlar
void taclar(Fr&F,int n,int sd,f t,f bl){static Kat K;K.sil();for(int i=0;i<n;i++){f sp=90+120*hs(sd,i,1),x=fmodf(hs(sd,i,2)*1500+sp*1.25f*t,1500)-200,y=fmodf(hs(sd,i,3)*2200+sp*.7f*t+40*sinf(t*1.4f+i),2200)-140,a=t*(1+2*hs(sd,i,4))+i,s=7+11*hs(sd,i,5),fl=.25f+.75f*fabsf(cosf(t*2.1f+i*1.7f));f ca=cosf(a),sa=sinf(a);
   for(int q=y-s*1.5f;q<=y+s*1.5f;q++)for(int p=x-s*1.5f;p<=x+s*1.5f;p++){f dx=((p-x)*ca+(q-y)*sa)/s,dy=(-(p-x)*sa+(q-y)*ca)/(s*fl*.75f);f d=sqrtf(dx*dx+dy*dy)-.12f*cosf(3*atan2f(dy,dx));f e=cl((1-d)*s*.5f);if(e>0)K.koy(p,q,mx(V(1,1,.96),V(.96,.86,.62),ss(.2f,1.1f,-dx)),e*.95f);}}bas(F,K,bl);}
// ---- canlı altyazı: kelime sesle birlikte doğar, parlar, suda gibi salınır, kabarcık olup uçar ----
struct Kel{int w,h;f x,y,b,s,son;int pal,vur,li,en;f wd;vector<f>p;};vector<Kel>KL;
void altyazi(Fr&F,f t){static const V dur[4]={V(.07,.17,.31),V(1,.985,.95),V(.06,.24,.14),V(.07,.17,.31)},vrg[4]={V(.02,.36,.62),V(1,.90,.52),V(.20,.47,.06),V(.66,.33,.03)},akt[4]={V(.0,.50,.80),V(1,.84,.30),V(.36,.62,.04),V(.80,.45,.05)};
 for(size_t n=0;n<KL.size();n++){Kel&k=KL[n];if(t<k.b-.12f||t>k.son)continue;bool ac=k.pal==1;f cik=ss(k.son-.55f,k.son,t);
  if(k.en){f p=(t-k.b+.1f)/max(.4f,k.s-k.b+.1f);V c=ac?V(1,1,1):k.pal==2?V(.08,.27,.17):V(.10,.22,.36);for(int y=0;y<k.h;y++)for(int x=0;x<k.w;x++){f*q=&k.p[(size_t(y)*k.w+x)*2];if(q[1]<.004f)continue;f g=cl((p*(k.wd+90)-(x-60))/90)*(1-cik);if(g<=0)continue;int X=k.x+x,Y=roundf(k.y+y+(1-g)*8-cik*14);if(X<0||X>=W||Y<0||Y>=H)continue;V&o=F.at(X,Y);o=mx(o,ac?V(.03,.12,.30):V(.97,.99,1),q[1]*g*(ac?.38f:.62f));f on=expf(-powf((p*(k.wd+90)-(x-60)-60)/70,2));o=mx(o,mx(c,akt[k.pal],on*.8f),cl(q[0])*g*.95f);}continue;}
  f a=t-k.b+.06f,g=ss(0,.22f,a);f z=a<=0?.3f:1-expf(-a*7.5f)*cosf(a*13)*.62f;f sd=n*1.7f;f sal=(3.2f*sinf(t*1.55f+sd))*ss(.3f,1.2f,a);f don=.013f*sinf(t*1.2f+sd*2)*ss(.3f,1.2f,a)+expf(-a*5)*.10f*(n&1?1:-1);
  f uc=cik*cik*(70+40*hs(n,3))+0;f say=ss(-.05f,.10f,t-k.b)*ss(.55f,.05f,t-k.s);z*=1+.04f*say+cik*.10f;V c=mx(k.vur?vrg[k.pal]:dur[k.pal],akt[k.pal],say);
  f cx=k.x+k.w*.5f+cik*20*sinf(sd),cy=k.y+k.h*.52f+(1-g)*46+sal-uc,ca=cosf(don),sa=sinf(don);f R0=hypotf(k.w,k.h)*.5f*max(z,.3f)+4;f op=g*(1-cik);
  for(int y=max(0,(int)(cy-k.h*.62f*z-20));y<min(H,(int)(cy+k.h*.62f*z+20));y++)for(int x=max(0,(int)(cx-R0));x<min(W,(int)(cx+R0));x++){f dx=(x+.5f-cx)/z,dy=(y+.5f-cy)/z;f X=dx*ca+dy*sa+k.w*.5f,Y=-dx*sa+dy*ca+k.h*.52f;Y+=2.2f*sinf(X*.035f+t*2.6f)*(.35f+say); // harflerin içinden geçen dalga
   if(X<0||Y<0||X>=k.w-1||Y>=k.h-1)continue;int i=X,j=Y;f p=X-i,q=Y-j;f*A=&k.p[(size_t(j)*k.w+i)*2];int s=k.w*2;f al=mx(mx(A[0],A[2],p),mx(A[s],A[s+2],p),q),gl=mx(mx(A[1],A[3],p),mx(A[s+1],A[s+3],p),q);if(gl<.004f&&al<.004f)continue;V&o=F.at(x,y);
   o=mx(o,ac?V(.02,.10,.28):V(.97,.99,1),cl(gl*(ac?.42f:.72f))*op);if(say>0)o=scr(o,(ac?V(1,.78,.30):V(.55,.92,1))*(cl(gl)*say*(ac?.40f:.25f)*op));
   f par=expf(-powf((X-60-(t-k.b)/max(.25f,k.s-k.b)*k.wd)/34,2))*ss(-.05f,.05f,t-k.b);V cc=mx(c,ac?V(1,1,.92):V(1,.72,.25),par*.75f);o=mx(o,cc,cl(al)*op);}
  if(k.vur||cik>0)for(int i=0;i<6;i++){f p=t-k.b-.05f-i*.08f;if(k.vur&&p>0&&p<1.4f){f a=ss(0,.15f,p)*ss(1.4f,.6f,p),X=k.x+60+k.wd*hs(n,i,5)+18*sinf(p*4+i),Y=k.y+k.h*.42f-20-p*(60+70*hs(n,i,6));nokta(F,X,Y,2.5f+3*hs(n,i,7),V(1,.96,.75),a);nokta(F,X,Y,14,V(1,.66,.2),a*.4f);}if(cik>0&&cik<1){f X=k.x+60+k.wd*hs(n,i,8),Y=k.y+k.h*.5f-cik*(70+90*hs(n,i,9));nokta(F,X,Y,3,V(1,.95,.7),(1-cik)*ss(0,.3f,cik));nokta(F,X,Y,13,V(1,.66,.2),(1-cik)*ss(0,.3f,cik)*.4f);}}}}

void cerceve(Fr&F,f t){static Fr G;
 // A: tepe. Güneş batar, gece yukarıdan iner; bir limon yanar, kamera ona gider
 auto sA=[&](Fr&F){Sahne S;S.id=A1;S.id2=A2;S.t0=0;const f lu=.1725f,lv=.6965f;f dv=ss(5.7f,8.6f,t);dv=dv*dv*(1.6f-.6f*dv);f z=(1.045f+.012f*t)*expf(dv*1.75f);S.k.z=z;f q=(1-1/expf(dv*3.4f))/(1-expf(-3.4f));S.k.u=max(mx(.5f,lu,q),.503f/z);S.k.v=mx(.503f,lv,q);S.k.ay=.5f;S.k.px=.020f*sinf(t*.40f-1.2f)*(1-dv);S.k.py=(.004f-.0012f*t)*(1-dv);
  f p=ss(1.7f,6.3f,t);S.sx=.262f;S.sy=.540f+.082f*ss(-.8f,4.9f,t);S.sg=ss(5.3f,3.6f,t);
  S.mk=[=](f u,f v,V){f uz=.75f*expf(-powf((v-.585f)/.16f,2))+.25f*expf(-powf((u-.26f)/.3f,2));return ss(0,1,p*2.0f-uz);};sahne(F,S,t);
  f al=4*p*(1-p);if(al>.01f)for(int y=0;y<H;y++){f v=((y+.5f)/H-S.k.ay)/S.k.z+S.k.v;V m=mx(V(1),mx(V(.94,.86,1.06),V(1.10,.92,.86),expf(-powf((v-.56f)/.13f,2))),al*.75f);for(int x=0;x<W;x++)F.at(x,y)=F.at(x,y)*m;}
  f sx,sy;uvEkran(S.k,S.sx,min(S.sy,.598f),sx,sy);if(S.sg>0)huzme(F,sx,sy,.34f*S.sg,t,V(1,.74,.40));
  f gec=ss(4.0f,6.2f,t);if(gec>0){for(int i=0;i<60;i++){f x,y;uvEkran(S.k,hs(i,1,33),hs(i,2,33)*.42f,x,y);if(x<0||y<0||x>=W||y>=H)continue;f k=karl(F.at(x,y));f s=.5f+.5f*sinf(t*(1.6f+2*hs(i,3,33))+i*3);nokta(F,x,y,1.4f+1.9f*hs(i,4,33),V(.9,.94,1),gec*s*s*ss(.34f,.16f,k)*(1-dv));}
   // ışık ilk limonda doğar, sonra birkaç tane daha
   f x,y;uvEkran(S.k,lu,lv,x,y);f y1=ss(4.9f,6.0f,t)*(.9f+.1f*sinf(t*5));f R0=.0185f*z*W;nokta(F,x,y,R0*.8f,V(1,.90,.45),y1*.9f);nokta(F,x,y,R0*2.6f,V(1,.66,.18),y1*.62f);nokta(F,x,y,R0*7,V(.9,.50,.12),y1*.26f);
   const f D[7][2]={{.918f,.508f},{.835f,.519f},{.098f,.652f},{.058f,.719f},{.893f,.555f},{.137f,.755f},{.79f,.603f}};for(int i=0;i<7;i++){uvEkran(S.k,D[i][0],D[i][1],x,y);f a=ss(5.7f+i*.16f,6.6f+i*.16f,t);if(x<-90||x>W+90)continue;nokta(F,x,y,13*z,V(1,.88,.42),a*.75f);nokta(F,x,y,42*z,V(1,.62,.16),a*.34f);}}
  if(t<7)taclar(F,13,3,t,2);toz(F,46,71,t,gec*.9f,34,V(1,.68,.20),.35f,1.02f);};
 // B: dal. Limonlar içlerinden, tek tek yanar
 auto sB=[&](Fr&F){f q=t-7.0f,e=eo(q/3.4f);Sahne S;S.id=B1;S.id2=B2;f dl=ss(11.0f,13.7f,t);dl=dl*dl*(1.5f-.5f*dl);S.k.z=(mx(1.75f,1.07f,e)+.006f*q)*expf(dl*1.12f);S.k.u=mx(.503f,.5f,e*(1-dl));S.k.v=mx(.526f,.505f,e*(1-dl));S.k.ay=mx(.5f,.503f,dl);S.k.px=.016f*sinf(q*.55f-1.0f)*(1-dl);S.k.py=.006f*cosf(q*.5f)*(1-dl);
  f Lg[7];for(int i=0;i<7;i++){f a=t-YANK[i];Lg[i]=i==0?1:a<0?0:ss(0,.9f,a)*(1+.35f*expf(-a*3.2f)*sinf(a*16));Lg[i]*=.95f+.05f*sinf(t*2.3f+i*2);}
  S.mk=[&](f u,f v,V){f m=0;for(int i=0;i<7;i++)if(Lg[i]>0){f dx=u-LM[i][0],dy=(v-LM[i][1])*1.7778f;m+=Lg[i]*ss(1.55f,.45f,sqrtf(dx*dx+dy*dy)/LM[i][2]);}return m;};sahne(F,S,t);
  // önde ve arkada fraktal dallar (odak dışı) limon ışığıyla aydınlanır
  if(dl<.98f){K.sil();f b=ss(6.6f,11.5f,t)*2.9f;dal(K,1190,1990,-2.45f,430,17,1,8,b,t,1.f);dal(K,-90,1960,-.62f,400,16,1,3,b-.2f,t,1.f);for(size_t i=0;i<K.p.size();i+=4){K.p[i]*=.30f;K.p[i+1]*=.36f;K.p[i+2]*=.62f;}f kay=dl*700;(void)kay;bas(F,K,6,1-ss(.25f,.75f,dl));}
  for(int i=0;i<7;i++)if(Lg[i]>.01f){f x,y;uvEkran(S.k,LM[i][0],LM[i][1],x,y);f z=S.k.z,n=.90f+.10f*sinf(t*2.1f+i*1.3f);nokta(F,x,y,(i?46:74)*z,V(1,.74,.26),Lg[i]*.40f*n);nokta(F,x,y,(i?125:210)*z,V(.95,.52,.12),Lg[i]*.20f*n);}
  f x,y;uvEkran(S.k,.503f,.526f,x,y);huzme(F,x,y,.34f*(1-dl),t,V(1,.76,.34));toz(F,58,72,t,.95f*ss(7,8.5f,t),46,V(1,.66,.18));};
 // C: limonun içi bir güneş; damla burada doğar
 const f dd=15.4f,ds=18.25f; // damla başlar, kopar
 auto sC=[&](Fr&F){f q=t-12.6f;Sahne S;S.id=C1;S.k.z=1.0f+.055f*ss(0,6.5f,q);S.k.u=.5f;S.k.v=.503f;S.k.ay=.503f;S.don=-.16f*q;S.k.px=0;sahne(F,S,t);
  f x,y;uvEkran(S.k,.5f,.503f,x,y);f nb=.5f+.5f*sinf(t*1.7f);nokta(F,x,y,150,V(1,.86,.42),.30f+.16f*nb);nokta(F,x,y,430,V(1,.60,.14),.16f+.06f*nb);huzme(F,x,y,.50f,t,V(1,.78,.36));
  // etrafında dönen altın tozlar (derinlik: önde büyük, arkada küçük)
  for(int i=0;i<70;i++){f a=hs(i,1,55)*6.283f+t*(.20f+.22f*hs(i,2,55)),rr=(470+190*hs(i,3,55))*(1+.05f*sinf(t+i)),de=sinf(a*1.f+hs(i,6,55)*3);f X=540+cosf(a)*rr,Y=y+sinf(a)*rr*(.80f+.5f*hs(i,4,55));f r=(1.6f+3.2f*powf(hs(i,5,55),2))*(1.15f+.5f*de);nokta(F,X,Y,r,V(1,.96,.74),.55f+.45f*sinf(t*2+i));nokta(F,X,Y,r*4,V(1,.62,.15),.30f);}
  toz(F,24,73,t,.8f,40,V(1,.66,.18));
  f a=t-dd;if(a>0&&t<ds){f r=44*eo(a/2.6f),uz=.75f*ss(1.2f,2.8f,a),by=.503f+.0f;(void)by;f dy=(.503f+.243f-S.k.v)*S.k.z*H+S.k.ay*H;static Fr Q;Q=F;altin(F,Q,540,dy+r*.55f*ss(0,1.8f,a)+16*ss(1.2f,2.85f,a),r,uz,t);nokta(F,540,dy+r*.5f,r*2.6f,V(1,.66,.18),.28f*ss(0,1,a));}};
 // E: yüz. Damla yanağa konar, parmaklar vurarak yedirir, ışık yanaktan bütün geceye yayılır
 auto sE=[&](Fr&F){f q=t-18.2f;Sahne S;S.id=E1;S.id2=E2;S.k.z=1.05f+.0105f*q;S.k.u=.5f+.0008f*q;S.k.v=.515f;S.k.ay=.515f;S.k.px=-.010f*sinf((q-4)*.32f);S.k.py=.0030f*sinf(q*1.35f);
  f R0=0;for(f v:VUR)R0+=.095f*eo((t-v)/.7f);R0+=ss(20.75f,21.5f,t)*.05f;f ge=ss(23.5f,27.1f,t);R0+=ge*2.35f;
  auto alan=[=](f u,f v){f dx=(u-.475f),dy=(v-.552f)*1.7778f;return R0-sqrtf(dx*dx+dy*dy)-(fb(u*4.5f+t*.05f,v*8-t*.06f,4,61)-.47f)*mx(.26f,.20f,ss(22.55f,23.35f,t));};const f gn=mx(.17f,.52f,ss(22.55f,23.35f,t));
  S.mk=[&](f u,f v,V){return ss(-.03f,gn,alan(u,v))*ss(0,.12f,R0);};sahne(F,S,t);
  // ton eşitsizliği: birkaç yumuşak koyu bölge, ışık gelince belirsizleşir; ışık cephesi parlar
  static const f LK[6][4]={{.545f,.512f,.030f,.17f},{.590f,.545f,.020f,.15f},{.500f,.535f,.017f,.14f},{.560f,.575f,.024f,.13f},{.530f,.480f,.013f,.12f},{.625f,.400f,.026f,.11f}};
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){f u=((x+.5f)/W-S.k.ax)/S.k.z+S.k.u,v=((y+.5f)/H-S.k.ay)/S.k.z+S.k.v;f a=alan(u,v),m=ss(-.03f,gn,a);V&c=F.at(x,y);
   if(u>.44f&&u<.80f&&v>.34f&&v<.62f){f k=0;for(auto&L:LK){f dx=(u-L[0])/L[2],dy=(v-L[1])*1.7778f/L[2];f d2=(dx*dx+dy*dy)*(1+.5f*(fb(u*60,v*100,2,62)-.4f));k+=L[3]*expf(-d2);}c=c*mx(V(1),V(.80,.62,.52),cl(k*2.0f)*(1-.86f*m));}
   if(R0>.02f){f gk=ss(22.55f,23.35f,t),e=expf(-powf((a-mx(.05f,.20f,gk))/mx(.060f,.20f,gk),2))*ss(0,.10f,R0);if(gk>0){c=c*mx(V(1),V(1.55f,1.32f,.98f),e*gk*(1-ss(26.2f,27.2f,t)));e*=1-.80f*gk;}f kn=.55f+.45f*ns(u*40+t*.4f,v*70-t*.8f,63);c=scr(c,V(1,.70,.24)*(e*kn*mx(.42f,.52f,ge)*(1-ss(26.2f,27.2f,t))));}}
  // damla konduğunda ve her vuruşta yanakta altın bir halka
  f cx,cy;uvEkran(S.k,.475f,.548f,cx,cy);
  f da=t-20.72f;if(da>0&&da<1.3f){f s=eo(da/1.1f);nokta(F,cx,cy,34+70*s,V(1,.74,.26),.75f*(1-da/1.3f));static Fr Q;Q=F;if(da<.13f)altin(F,Q,cx,cy+10*da/.13f,38*(1-.45f*da/.13f),.28f*(1-da/.13f),t,1-da/.13f);if(da<.4f)nokta(F,cx,cy,120,V(1,.66,.18),.34f*(1-da/.4f));for(int i=0;i<9;i++){f an=i*.7f+.3f,v=130+110*hs(i,1,66);altin(F,Q,cx+cosf(an)*v*da*.8f,cy-fabsf(sinf(an))*v*da*1.5f+520*da*da,7+6*hs(i,2,66),.1f,t,1-ss(.45f,.9f,da));}}
  // el: dirsekten döner, üç kez hafifçe vurur
  {f gir=eo((t-20.9f)/1.15f),cik=ss(24.0f,25.9f,t);cik=cik*cik*(1.4f-.4f*cik);f vr=0;for(f v:VUR){f a=(t-v)/.27f;vr+=a>-1&&a<1?-0.f:0;}
   f ac=0;for(int i=0;i<3;i++){f a=t-VUR[i];ac=max(ac,0.f);if(i<2){f g=(t-VUR[i])/(VUR[i+1]-VUR[i]);if(g>0&&g<1)ac=sinf(g*3.1416f);}(void)a;}f on=ss(VUR[0]-.32f,VUR[0]-.18f,t)*ss(VUR[0],VUR[0]-.16f,t);ac=max(ac,on);(void)vr;
   f an=-(1-gir)*.46f-ac*.040f-cik*.50f,tx=-(1-gir)*30-ac*5,ty=(1-gir)*430+ac*7+cik*470+3;f ca=cosf(an),sa=sinf(an);const f px=250,py=1500;
   auto T=[=](f&X,f&Y){f x=X-px-tx,y=Y-py-ty;X=px+x*ca+y*sa;Y=py-x*sa+y*ca;};f el=ss(-.03f,gn,alan(.42f,.68f));V tn=mx(V(1),V(1.20,1.03,.86),el);
   f uz=1+ac*1.2f+(1-gir)*4;auto Tg=[=](f&X,f&Y){X-=7*uz;Y-=9*uz;T(X,Y);};
   if(gir>0&&cik<.99f){f g=.26f/(uz*.5f+.5f);for(int k=-4;k<=4;k++){auto T3=[=](f&X,f&Y){X-=k*1.25f*uz;Y-=k*1.1f*uz;Tg(X,Y);};kolCiz(F,S.k,.55f,KE,T3,g*.17f,V(.22,.12,.16));}kolCiz(F,S.k,.55f,KE,T,1,tn);
    f tx2,ty2;f X=353,Y=764;f x=X-px,y=Y-py;X=px+tx+x*ca-y*sa;Y=py+ty+x*sa+y*ca;uvEkran(S.k,X/756-S.k.px*.55f,Y/1344-S.k.py*.55f,tx2,ty2);nokta(F,tx2,ty2,30,V(1,.74,.24),.55f*gir*(1-ss(23.4f,24.6f,t)));}}
  for(f v:VUR){f a=t-v;if(a>0&&a<1){f r=40+190*eo(a);for(int y=max(0,(int)(cy-r-90));y<min(H,(int)(cy+r+90));y++)for(int x=max(0,(int)(cx-r-90));x<min(W,(int)(cx+r+90));x++){f d=hypotf(x-cx,(y-cy)*1.12f);f e=expf(-powf((d-r)/38,2))*(1-a)*(1-a)*.20f;if(e>.004f)F.at(x,y)=scr(F.at(x,y),V(1,.76,.32)*e);}}}
  huzme(F,W*.98f,H*.36f,.50f*ge,t,V(1,.82,.52));toz(F,50,74,t,.35f+.65f*ss(22,24,t),52,V(1,.66,.20));};
 // G: sabah. Gerçek ürün ıslak taşın üstünde
 auto sG=[&](Fr&F){f q=t-28.3f;Sahne S;S.id=G1;S.t0=31.5f;S.k.z=1.075f+.022f*eo(q/7.5f);S.k.u=.5f;S.k.v=.515f;S.k.ay=.515f;S.k.py=.012f*(1-eo(q/3.4f));S.ruz=.85f;sahne(F,S,t);
  // yaprakların taşa düşen, rüzgârla oynayan gölgesi
  for(int y=1330;y<1600;y++)for(int x=0;x<W;x++){f u=x/(f)W,v=(y-1330)/270.f;f n=fb(u*5.5f+v*2.2f+.12f*sinf(t*.9f),v*2.6f+.10f*sinf(t*1.2f+1),4,83);f m=ss(.52f,.62f,n)*ss(0,.15f,v)*ss(1,.9f,v)*.20f;F.at(x,y)=F.at(x,y)*mx(V(1),V(.62,.66,.80),m);}
  f x,y;uvEkran(S.k,.5f,.7585f,x,y);const f s=1.13f;f g=ss(1.35f,2.5f,q),yk=(1-eo((q-1.35f)/1.5f))*-90,by=y+yk;
  urunCiz(F,x,y-1,s,g*.85f,true,V(.98,.95,.92),t);
  golge(F,x+120,y+12,215,30,.9f,.36f*g);golge(F,x+30,y+5,130,19,.7f,.45f*ss(1.7f,2.7f,q));golge(F,x,y-1,98,8,.5f,.60f*ss(2.1f,2.8f,q));
  taclar(F,12,6,t,2);toz(F,34,75,t,.75f*g,44,V(1,.74,.30),.2f,.86f);
  // şişenin arkasında doğan güneş ışığı
  nokta(F,x,by-430,300,V(1,.86,.52),.34f*g);urunCiz(F,x,by,s,g,false,V(1),t);
  // sıvıda süzülen ışık (yalnız cam gövdede) ve kenar parıltısı
  f gl=ss(2.6f,3.6f,q);nokta(F,x+70,y+16,70,V(1,.80,.30),.30f*gl);nokta(F,x-uw*s*.43f,by-uh*s*.965f,17,V(1,.98,.88),gl*(.6f+.25f*sinf(t*2)));
  huzme(F,60,-140,.42f,t,V(1,.93,.76));
  yazi(F,8,226,ss(2.3f,3.2f,q),0);yazi(F,7,470,ss(2.8f,3.6f,q),0);};
 // --- kurgu: her geçiş ışığın yolculuğundan doğar ---
 if(t<7.0f)sA(F);
 else if(t<8.6f){sA(F);sB(G);f p=(t-7.0f)/1.6f;p=p*p*(1.7f-.7f*p);for(int y=0;y<H;y++)for(int x=0;x<W;x++){f d=hypotf(x-540.f,(y-985.f)*.80f)/1000,n=fb(x*.0045f,y*.0045f-t*.2f,3,79);f a=p*1.62f-d-(n-.45f)*.26f*ss(0,.25f,d);f m=ss(0,.17f,a);V&o=F.at(x,y);o=mx(o,G.at(x,y),m);f e=expf(-powf((a-.07f)/.10f,2))*ss(0,.06f,p);o=scr(o,V(1,.72,.28)*(e*.62f)+V(1,.74,.30)*(4*p*(1-p)*.40f*expf(-d*d*9)));}}
 else if(t<12.5f)sB(F);
 else if(t<14.2f){sB(F);sC(G);f p=ss(12.5f,14.2f,t);for(int y=0;y<H;y++)for(int x=0;x<W;x++){f d=hypotf(x-540.f,y-966.f)/467;f m=ss(0,.42f,p*3.0f-min(d,2.4f)*1.05f);V&o=F.at(x,y);o=mx(o,G.at(x,y),m);o=scr(o,V(1,.86,.50)*(4*p*(1-p)*.45f*expf(-d*d*1.1f)));}}
 else if(t<18.25f)sC(F);
 else if(t<20.75f){ // kamera damlayla birlikte geceden aşağı iner
  static Fr Cc;sC(Cc);sE(G);const f BN=520;f p=(t-18.25f)/2.5f,P=(.5f-.5f*cosf(3.14159f*p))*H,bw=2+BN*ss(0,.34f,p);
  for(int y=0;y<H;y++){f Y=y+P;for(int x=0;x<W;x++){f nn=(fb(x*.006f,Y*.006f,4,88)-.47f)*1.1f;f m=ss(.40f,.62f,(Y-(H-bw))/bw+nn*.7f);f ye=fabsf(Y-H);if(Y>=H-1)m=1;V c=m<1?Cc.s(x,Y):V();if(m>0)c=mx(c,G.s(x,ye),m);F.at(x,y)=c;}}
  f a=t-18.25f;f x0=540,y0=.503f*H+.243f*1.055f*H+40,x1,y1;Kam k;k.z=1.05f+.0105f*2.5f;k.u=.502f;k.v=.515f;k.ay=.515f;uvEkran(k,.475f,.548f,x1,y1);
  f x=mx(x0,x1,ss(.15f,.95f,p)),y=a<.0f?y0:mx(y0,y1,ss(.12f,1,p))+70*sinf(cl(p*2.2f)*3.1416f);f hz=ss(0,.3f,p);static Fr Q;Q=F;for(int i=1;i<16;i++)nokta(F,x+3*sinf(i*1.3f+t*9),y-i*17*hz,(26-i*1.4f)*.8f,V(1,.70,.20),.26f*(1-i/16.f)*hz);nokta(F,x,y,120,V(1,.66,.18),.34f);altin(F,Q,x,y,44-6*p,mx(.75f,.28f,ss(0,.35f,p)),t);}
 else if(t<28.2f)sE(F);
 else if(t<30.7f){sE(F);sG(G);f p=(t-28.2f)/2.5f,pa=ss(0,.62f,p),pk=ss(.44f,1,p),z=1.05f+.0105f*(t-18.2f),ku=.5f+.0008f*(t-18.2f);for(int y=0;y<H;y++)for(int x=0;x<W;x++){V&o=F.at(x,y);f u=((x+.5f)/W-.5f)/z+ku-.005f*sinf((t-22.2f)*.32f),v=((y+.5f)/H-.515f)/z+.515f; // önce arkasındaki gece sabah olur, sonra kız ışığa karışır
   f k=ss(.25f,.80f,R[E1].hr(u,v,1)),d=hypotf(x-960.f,y-800.f)/1500,n=fb(x*.0030f,y*.0030f+t*.06f,3,77);f a=pa*1.75f-d*1.15f-(n-.45f)*.45f,ab=ss(0,.20f,a),ak=ss(0,.90f,pk*1.62f-.08f-(n-.30f)*.35f-.40f*k*(f)y/H);f m=mx(ab,ak*ab,k);f e=expf(-powf((a-.08f)/.10f,2))*ss(0,.10f,p)*(1-k);
   f ke=4*k*(1-k)*pa*(1-ak);o=scr(o,V(1,.90,.66)*(k*pk*(1-ak)*.80f));o=mx(o,G.at(x,y),m);o=scr(o,V(1,.86,.52)*(e*.70f)+V(1,.88,.62)*(ke*.45f));}}
 else sG(F);
 parla(F,t<28.3f?.74f:mx(.74f,.86f,ss(28.2f,30.7f,t)),mx(t<7?mx(.24f,.46f,ss(2.5f,5.5f,t)):.46f,.26f,ss(28.2f,30.7f,t)));altyazi(F,t);
 f ac=ss(0,.7f,t);for(int y=0;y<H;y++)for(int x=0;x<W;x++){V&c=F.at(x,y);f vx=(x-540.f)/540,vy=(y-960.f)/960;c=c*(1-.09f*ss(.7f,1.9f,vx*vx+vy*vy))*ac;}
}
int main(int n,char**a){const char*ad[]={"a1","a2","b1","b2","c1","e1","e2","g1"};int F0=atoi(a[1]),N=atoi(a[2]),adim=n>3?atoi(a[3]):1;for(int i=0;i<8;i++)R[i].yukle(ad[i],i!=A2&&i!=B2&&i!=E2);KE.yukle("kole");
 {FILE*q=fopen("veri/kelime.bin","rb");f b[12];while(fread(b,4,12,q)==12){Kel k;k.w=b[0];k.h=b[1];k.x=b[2];k.y=b[3];k.b=b[4];k.s=b[5];k.son=b[6];k.pal=b[7];k.vur=b[8];k.li=b[9];k.en=b[10];k.wd=b[11];k.p.resize(size_t(k.w)*k.h*2);if(fread(k.p.data(),4,k.p.size(),q)!=k.p.size())return 1;KL.push_back(k);}fclose(q);}
 {FILE*q=fopen("veri/urun.f","rb");f h[2];if(!q||fread(h,4,2,q)!=2)return 1;uw=h[0];uh=h[1];UR.resize(size_t(uw)*uh*4);if(fread(UR.data(),4,UR.size(),q)!=UR.size())return 1;fclose(q);}
 vector<unsigned char>o(W*H*3);static Fr F;for(int i=0;i<N;i++){int k=F0+i*adim;cerceve(F,k/60.f);for(int j=0;j<W*H;j++){f d=(hs(j%W,j/W,k)-.5f)/255;V c=F.c[j];o[j*3]=cl(c.x+d)*255+.5f;o[j*3+1]=cl(c.y+d)*255+.5f;o[j*3+2]=cl(c.z+d)*255+.5f;}fwrite(o.data(),1,o.size(),stdout);}}
