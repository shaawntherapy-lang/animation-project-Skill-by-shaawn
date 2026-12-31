// "Bulut Köpük" - EcoBe Jeju Green Tea Foam Cleanser, 35 sn, 1080x1920, 60 fps
// Boyama kareleri Google görsel aracından; hareket, su, köpük, kabarcık, dal, ışık bu dosyada hesaplanır.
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
Res R[12];enum{S1,S1P,S2,S3,S4,S5,S6,S7,S5G,PG,PD,PC};
struct Kam{f u=.5,v=.5,z=1;f px=0,py=0;f ax=.5,ay=.5;}; // odak uv, yakınlık, paralaks, odağın ekrandaki yeri
struct Sahne{int id;Kam k;f sis=0;f ruz=1;f bulut=1;f rcx=-1,rcy=0,rt=0,t0=0;f kar=0;f el=0;};
void uvEkran(const Kam&k,f u,f v,f&x,f&y){x=((u-k.u)*k.z+k.ax)*W;y=((v-k.v)*k.z+k.ay)*H;}
// halka dalga: merkezden yayılan su yüksekliği eğimi
f halka(f dx,f dy,f t,f&gx,f&gy){f a=0;gx=gy=0;f r=sqrtf(dx*dx+dy*dy)+1e-4f;for(int i=0;i<6;i++){f tt=t-i*.62f;if(tt<=0)continue;f R=tt*.17f,e=(r-R)/.022f,w=expf(-e*e)*expf(-tt*.75f)*sinf((r-R)*260);a+=w;gx+=w*dx/r;gy+=w*dy/r;}return a;}
V zemin(const Sahne&S,f x,f y,f t){ // tek piksel: kamera + paralaks + rüzgâr + bulut akışı + su
 const Res&r=R[S.id];const Kam&k=S.k;f u=(x/W-k.ax)/k.z+k.u,v=(y/H-k.ay)/k.z+k.v;int L=k.z>1.35f?0:1;
 f d=r.hr(u,v,0);for(int i=0;i<2;i++)d=r.hr(u+k.px*d,v+k.py*d,0);u+=k.px*d;v+=k.py*d;
 if(S.id==S2){for(int yn=-1;yn<=1;yn+=2){f px=.5f+yn*.185f,py=.70f,w=ss(.0f,.13f,(u-.5f)*yn)*ss(.72f,.50f,v)*ss(.25f,.36f,v)*S.el;if(w<=0)continue;f an=-yn*w*.085f,ca=cosf(an),sa=sinf(an),dx=u-px,dy=(v-py)*1.778f;u=px+dx*ca-dy*sa;v=py+(dx*sa+dy*ca)/1.778f;}f a=(u-.5f)/.115f,b=(v-.525f)/.075f,m=expf(-(a*a+b*b)*.9f),q=t-S.t0;f n1=ns(u*16+q*.35f,v*28-q*.3f,14)-.5f,n2=ns(u*16+7,v*28-q*.45f,15)-.5f;f g=.10f*sinf(q*1.7f)-.16f*(1-eo(q/1.6f));u-=m*((u-.5f)*g+.010f*n1);v-=m*((v-.56f)*g+.008f*n2);}
 f rz=r.hr(u,v,4)*S.ruz,sk=r.hr(u,v,2)*S.bulut,su=r.hr(u,v,3);
 if(rz>.01f){f g=ns(u*3-t*.55f,v*2.2f+t*.1f,3)-.5f; // esinti dalgası
  if(S.id==S5){u+=rz*(.011f*sinf(t*1.7f+v*7)+.006f*sinf(t*2.9f+v*15+u*6));v+=rz*.005f*sinf(t*2.1f+u*9);}
  else if(S.id==S4){f a=.026f*sinf(t*1.1f)+.007f*sinf(t*2.4f);f kk=ss(1.02f,.3f,v)*rz;u+=a*kk;v+=a*.25f*kk*(u-.8f)*2;}
  else{u+=rz*(.010f*g+.0022f*sinf(t*3.1f+u*70+v*40));v+=rz*.003f*g;}}
 if(su>.01f){ // displacement: su yüzeyi yüksekliği
  f a=0,b=0;if(S.id==S3||S.id==S1){a=.0022f*sinf(v*240+t*1.6f+u*22)+.003f*(ns(u*26+t*.35f,v*46,5)-.5f);b=.0032f*(ns(u*18,v*52-t*.7f,6)-.5f);}
  else{f dp=ss(.66f,1,v);a=(.0035f+.006f*dp)*(ns(u*7+t*.25f,v*34-t*.5f,7)-.5f)+.0012f*sinf(v*150-t*2.2f);b=(.002f+.004f*dp)*(ns(u*5,v*30+t*.4f,8)-.5f);
   if(S.rcx>=0){f gx,gy;halka((u-S.rcx),(v-S.rcy)*1.78f/.36f,S.rt,gx,gy);a+=gx*.017f;b+=gy*.011f;}}
  {f y2=S.id==S6?ss(.2f,.8f,r.hr(u+a*su,v+b*su,3)):1;u+=a*su*y2;v+=b*su*y2;}}
 V c;
 if(sk>.02f){ // flow map: bulut merkezden dışarı kabarır, iki faz karışır
  f fx=(u-.5f)*.55f+(fb(u*6,v*6,3,9)-.45f)*.35f+.10f,fy=(v-.72f)*.42f+(fb(u*6+9,v*6,3,10)-.45f)*.3f;f am=.0088f*sk*(t-S.t0);c=r.al(u-fx*am,v-fy*am,L);}
 else c=r.al(u,v,L);
 if(S.kar>0)c=mx(c,R[S5G].al(u,v,L),S.kar);
 if(su>.01f&&S.id>=S6&&S.rcx>=0){f gx,gy,h=halka(u-S.rcx,(v-S.rcy)*1.78f/.36f,S.rt,gx,gy);c=scr(c,V(.75,.9,1)*cl(h*.32f*su));c=c*(1-.18f*cl(-h)*su);}
 if((S.id==S3||S.id==S1)&&su>.3f){f g=ns(u*230+t*.5f,v*900,12)*(.5f+.5f*sinf(t*3+floorf(v*900)*1.7f+floorf(u*60)));c=c+V(1,1,.95)*(ss(.80f,.97f,g)*.30f*su);}
 return c;}
void sahne(Fr&F,const Sahne&S,f t){for(int y=0;y<H;y++)for(int x=0;x<W;x++)F.at(x,y)=zemin(S,x+.5f,y+.5f,t);}
// figür katmanı (S1): temiz arka planın önünde, saç/etek/kurdele rüzgârla
void figur1(Fr&F,const Sahne&S,f t,int poz,f op,bool glg){const Kam&k=S.k;f x0,y0,x1,y1;uvEkran(k,.47,.64,x0,y0);uvEkran(k,.84,.95,x1,y1);const Res&r=R[poz];
 // yumuşak temas gölgesi
 for(int y=max(0,(int)y0);y<min(H,(int)y1);y++)for(int x=max(0,(int)x0);x<min(W,(int)x1);x++){f u=((x+.5f)/W-k.ax)/k.z+k.u,v=((y+.5f)/H-k.ay)/k.z+k.v;
  f gx=(u-.672f-(v-.922f)*1.2f)/.075f,gy=(v-.923f)/.010f;V&c=F.at(x,y);if(glg)c=c*(1-.42f*expf(-(gx*gx+gy*gy)));
  u+=k.px*.42f;v+=k.py*.42f;f b=ss(.79f,.875f,v),h=ss(.69f,.745f,v)*ss(.80f,.75f,v)*ss(.655f,.70f,u),kd=ss(.70f,.735f,u)*ss(.69f,.705f,v)*ss(.735f,.715f,v);
  f du=b*ss(.93f,.875f,v)*(.011f*sinf(t*2.0f+v*30)+.004f*sinf(t*3.4f+v*70+u*40))*ss(.60f,.66f,u)+h*(.007f*sinf(t*2.3f+v*46))+kd*.005f*sinf(t*4.2f+u*60);
  u+=du;v+=kd*.003f*sinf(t*3.6f+u*70);f a=r.hr(u,v,1);if(a>.003f)c=mx(c,r.al(u,v,k.z>1.35f?0:1),ss(.12f,.75f,a)*op);}}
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
vector<f>UR;
// ---- köpük: yükseklik alanından (displacement) normal, AO, yumuşak gölge ----
struct Top{f x,y,r,z;};
void kopuk(Fr&F,vector<Top>&T,f t){f x0=1e9,x1=0,y0=1e9,y1=0;for(auto&b:T){x0=min(x0,b.x-b.r);x1=max(x1,b.x+b.r);y0=min(y0,b.y-b.r);y1=max(y1,b.y+b.r);}int X0=max(0,(int)x0-2),X1=min(W-1,(int)x1+2),Y0=max(0,(int)y0-2),Y1=min(H-1,(int)y1+2);int w=X1-X0+1,h=Y1-Y0+1;if(w<4||h<4)return;vector<f>z(w*h,-1.f),al(w*h,0.f);
 for(auto&b:T){for(int y=max(Y0,(int)(b.y-b.r));y<=min(Y1,(int)(b.y+b.r));y++)for(int x=max(X0,(int)(b.x-b.r));x<=min(X1,(int)(b.x+b.r));x++){f dx=(x+.5f-b.x)/b.r,dy=(y+.5f-b.y)/b.r;f k=1+.10f*(fb(dx*2.2f+b.x*.1f,dy*2.2f+b.y*.1f,3,41)-.45f);f d=dx*dx*k*k+dy*dy*k*k;if(d>=1)continue;int i=(y-Y0)*w+x-X0;f q=b.z+b.r*sqrtf(1-d);if(z[i]<0)z[i]=q;else{f s=b.r*.16f,hh=cl(.5f+.5f*(q-z[i])/s);z[i]=mx(z[i],q,hh)+s*hh*(1-hh);}al[i]=max(al[i],cl((1-sqrtf(d))*b.r));}}
 for(int i=0;i<w*h;i++)if(z[i]>0){int x=i%w+X0,y=i/w+Y0;z[i]+=5.5f*fb(x*.045f,y*.045f-t*.03f,4,42)+1.2f*ns(x*.35f,y*.35f,43);}
 for(int y=0;y<h;y++)for(int x=0;x<w;x++){int i=y*w+x;if(z[i]<0)continue;auto Z=[&](int a,int b){a=min(max(a,0),w-1);b=min(max(b,0),h-1);f q=z[b*w+a];return q<0?z[i]-6:q;};V n=nrm(V(Z(x-2,y)-Z(x+2,y),Z(x,y-2)-Z(x,y+2),4.4f));f df=cl(dot(n,nrm(V(-.55,-.72,.55)))*.62f+.42f);
  f ao=0;for(int k=0;k<8;k++){f a=k*.785f;int r=k&1?18:9;ao+=cl((Z(x+cosf(a)*r,y+sinf(a)*r)-z[i])/(r*1.1f));}ao=1-.62f*ao/8;f st=ss(.18f,.62f,df);V c=mx(V(.66,.77,.90),V(.93,.965,1),st);c=mx(c,V(1,1,.985),ss(.72f,.95f,df));c=c*mx(V(.70,.80,.92),V(1),ao);f ir=fb(x*.02f+X0*.02f,y*.02f,3,44);c=c+V(.05f*sinf(ir*20),.03f*sinf(ir*20+2),.05f*sinf(ir*20+4))*.7f;
  f sp=ns(x*.16f+3,y*.16f,45);if(sp>.90f)c=scr(c,V(.5));V&o=F.at(x+X0,y+Y0);o=mx(o,c,cl(al[i]));}}
void urunCiz(Fr&F,f cx,f by,f s,f al,f gun,bool ters,function<void(f&,f&)>dal2={}){const int uw=342,uh=844;int w=uw*s,h=uh*s;int x0=max(0,(int)(cx-w*.5f-14)),x1=min(W-1,(int)(cx+w*.5f+14));int y0=ters?by:by-h,y1=ters?by+h:by;y0=max(0,y0-2);y1=min(H-1,y1+2);
 for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){f X=x+.5f,Y=y+.5f;if(dal2)dal2(X,Y);f u=(X-cx)/s+uw*.5f,v=ters?uh-(Y-by)/s:uh+(Y-by)/s;if(u<0||v<0||u>=uw-1||v>=uh-1)continue;int i=u,j=v;f p=u-i,q=v-j;f c[4];for(int k=0;k<4;k++){f*A=&UR[(j*uw+i)*4+k];c[k]=mx(mx(A[0],A[4],p),mx(A[uw*4],A[uw*4+4],p),q);}
  if(c[3]<.004f)continue;V b(c[0],c[1],c[2]);f n=(u/uw-.5f)*2;V is=mx(V(1.045,1.03,.985),V(.90,.945,1.0),ss(-.5f,1,n));b=b*mx(V(1),is,gun);b=b*(1-.10f*ss(uh-60,uh,v));
  V&o=F.at(x,y);o=mx(o,b,c[3]*al*(ters?ss(uh*.75f,0,(Y-by)/s)*.62f:1));}}
// boyalı köpük varlığı: displacement ile kabarır, hesaplanmış ışıkla canlanır
vector<f>VA[2];int VW[2],VH[2];
void varlik(Fr&F,int n,f cx,f by,f w,f b,f t){auto&A=VA[n];int aw=VW[n],ah=VH[n];f s=w/aw*(.72f+.28f*b),sy=s*b;int x0=max(0,(int)(cx-aw*s*.5f-8)),x1=min(W-1,(int)(cx+aw*s*.5f+8)),y0=max(0,(int)(by-ah*sy-14)),y1=min(H-1,(int)by+2);
 for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){f u=(x+.5f-cx)/s+aw*.5f,v=ah+(y+.5f-by)/max(sy,.01f);f k=cl((by-y)/(ah*sy+1));f h=fb(x*.018f+t*.12f,y*.018f-t*.16f,3,46),h2=fb(x*.018f+.09f+t*.12f,y*.018f+.09f-t*.16f,3,46);u+=k*(h-.45f)*14/s*.55f;v+=k*(h2-.45f)*11/s*.55f+k*2*sinf(t*1.5f+x*.02f)/s;if(u<0||v<0||u>=aw-1||v>=ah-1)continue;int i=u,j=v;f p=u-i,q=v-j,c[4];for(int m=0;m<4;m++){f*a=&A[(j*aw+i)*4+m];c[m]=mx(mx(a[0],a[4],p),mx(a[aw*4],a[aw*4+4],p),q);}if(c[3]<.004f)continue;f is=1+(h2-h)*.55f;V o=V(c[0],c[1],c[2])*cl(is,.95f,1.03f);o=o*mx(V(.80,.87,.95),V(1),ss(0,.35f,k));V&d=F.at(x,y);d=mx(d,o,c[3]);}}
// ---- kesik kol katmanı: dirsekten dönen gerçek hareket ----
struct Kol{int w=0,h=0;f x0,y0;vector<f>p;void yukle(const char*ad){FILE*F=fopen(("veri/"+string(ad)+".kat").c_str(),"rb");f b[4];if(!F||fread(b,4,4,F)!=4)exit(1);w=b[0];h=b[1];x0=b[2];y0=b[3];p.resize(size_t(w)*h*4);if(fread(p.data(),4,p.size(),F)!=p.size())exit(1);fclose(F);}
 bool al(f X,f Y,f*c)const{f x=(X-x0)*20/7-.5f,y=(Y-y0)*20/7-.5f;if(x<0||y<0||x>=w-1||y>=h-1)return false;int i=x,j=y;f a=x-i,b=y-j;const f*A=&p[(size_t(j)*w+i)*4];for(int k=0;k<4;k++)c[k]=mx(mx(A[k],A[k+4],a),mx(A[w*4+k],A[w*4+4+k],a),b);return c[3]>.004f;}};
Kol K5,K60,K6A,K6B;
// ekran->kaynak piksel (756x1344)
void kolCiz(Fr&F,const Kam&k,f d,const Kol&L,function<void(f&,f&)>ters,f op,V ton=V(1)){for(int y=0;y<H;y++)for(int x=0;x<W;x++){f u=((x+.5f)/W-k.ax)/k.z+k.u+k.px*d,v=((y+.5f)/H-k.ay)/k.z+k.v+k.py*d;f X=u*756,Y=v*1344;ters(X,Y);f c[4];if(!L.al(X,Y,c))continue;V&o=F.at(x,y);o=mx(o,V(c[0],c[1],c[2])*ton,c[3]*op);}}
// ---- martılar ----
void marti(Fr&F,f x,f y,f s,f fz,f a){if(a<=0)return;f k=sinf(fz);auto ek=[&](f X,f Y,f w,V c){for(int j=Y-w-1;j<=Y+w+1;j++)for(int i=X-w-1;i<=X+w+1;i++)if(i>=0&&j>=0&&i<W&&j<H){f e=cl(w-hypotf(i+.5f-X,j+.5f-Y)+.5f);if(e>0){V&o=F.at(i,j);o=mx(o,c,e*a);}}};
 for(int gec=0;gec<2;gec++)for(int yn=-1;yn<=1;yn+=2){f x1=x+yn*s*.45f,y1=y-s*(.30f+.34f*k),x2=x+yn*s*(1.12f-.12f*fabsf(k)),y2=y-s*(.05f+.55f*k)+s*.16f;for(int i=0;i<40;i++){f p=i/39.f,q=1-p,X=q*q*x+2*q*p*x1+p*p*x2,Y=q*q*y+2*q*p*y1+p*p*y2,w=s*.105f*(1-p*.8f)+.5f;if(gec==0)ek(X,Y+w*.75f,w*1.05f,V(.44,.53,.66));else ek(X,Y,w*.8f,mx(V(1,1,1),V(.30,.36,.46),ss(.80f,.95f,p)));}}
 for(int i=0;i<16;i++){f p=i/15.f;ek(x-s*.20f+p*s*.42f,y+s*.03f,s*.10f*sinf(.5f+p*2.2f),mx(V(.72,.79,.88),V(1),.4f));}for(int i=0;i<12;i++){f p=i/11.f;ek(x-s*.18f+p*s*.38f,y,s*.075f*sinf(.5f+p*2.2f),V(1,1,1));}}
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
   f par=expf(-powf((X-60-(t-k.b)/max(.25f,k.s-k.b)*k.wd)/34,2))*ss(-.05f,.05f,t-k.b);V cc=mx(c,ac?V(1,1,.92):V(.55,.93,1),par*.75f);o=mx(o,cc,cl(al)*op);}
  // kelimeden kopan küçük kabarcıklar
  if(k.vur||cik>0){Fr*G=0;static Fr G0;for(int i=0;i<5;i++){f p=t-k.b-.05f-i*.09f;if(k.vur&&p>0&&p<1.3f){if(!G){G0=F;G=&G0;}kabarcik(F,*G,k.x+60+k.wd*hs(n,i,5)+16*sinf(p*4+i),k.y+k.h*.45f-20-p*(70+60*hs(n,i,6)),5+11*hs(n,i,7),900+n*5+i,t,ss(0,.15f,p)*ss(1.3f,.8f,p));}if(cik>0&&cik<1){if(!G){G0=F;G=&G0;}kabarcik(F,*G,k.x+60+k.wd*hs(n,i,8),k.y+k.h*.5f-cik*(90+90*hs(n,i,9)),(5+12*hs(n,i,10))*ss(0,.3f,cik),950+n*5+i,t,(1-cik)*ss(0,.3f,cik));}}}}}
struct Kb{f x,y,r,vx,vy,b;int s;};
void ucan(Fr&F,int n,int sd,f t,f rmin,f rmax,f hiz,f x0,f x1,f y0,f y1,const Kam*k=0,f gol=0,f al=1){Fr G=F;for(int i=0;i<n;i++){f r=mx(rmin,rmax,powf(hs(sd,i,1),2.4f)),sp=hiz*(.6f+.8f*hs(sd,i,2));f h=y1-y0,yy=y1-fmodf(hs(sd,i,3)*h+sp*t,h),xx=mx(x0,x1,hs(sd,i,4))+26*sinf(t*(.5f+hs(sd,i,5))+i)+t*14;f a=ss(y1,y1-h*.12f,yy)*ss(y0,y0+h*.12f,yy)*al;
  if(gol>0)golge(F,xx+r*2.2f+120,yy+r*3+260,r*1.05f,r*.42f,.75f,gol*a);kabarcik(F,G,xx,yy,r,sd*17+i,t,a);}}
void taclar(Fr&F,int n,int sd,f t,f bl){static Kat K;K.sil();for(int i=0;i<n;i++){f sp=90+120*hs(sd,i,1),x=fmodf(hs(sd,i,2)*1500+sp*1.25f*t,1500)-200,y=fmodf(hs(sd,i,3)*2200+sp*.7f*t+40*sinf(t*1.4f+i),2200)-140,a=t*(1+2*hs(sd,i,4))+i,s=7+11*hs(sd,i,5),fl=.25f+.75f*fabsf(cosf(t*2.1f+i*1.7f));f ca=cosf(a),sa=sinf(a);
   for(int q=y-s*1.5f;q<=y+s*1.5f;q++)for(int p=x-s*1.5f;p<=x+s*1.5f;p++){f dx=((p-x)*ca+(q-y)*sa)/s,dy=(-(p-x)*sa+(q-y)*ca)/(s*fl*.75f);f d=sqrtf(dx*dx+dy*dy)-.12f*cosf(3*atan2f(dy,dx));f e=cl((1-d)*s*.5f);if(e>0)K.koy(p,q,mx(V(1,1,.96),V(.96,.86,.62),ss(.2f,1.1f,-dx)),e*.95f);}}bas(F,K,bl);}
// şapkaya uzanan kol: omuz + dirsek eklemi; katmanlar aynı iskelete oturduğu anda birbirine geçer
Kol KG,KD,KC;
void sapkaKol(Fr&F,const Sahne&S,f t){
 const f px=530,py=973;static const f au[4]={86,76,0,-23.4f},bu[4]={58,57.7f,34,40.3f},af[4]={86,51.6f,-90.9f,-132},bf[4]={60,61.2f,62,67.3f}; // sarkık, açık, kalkık, şapkada
 f s=cl((t-2.8f)/1.35f);s=s*s*s*(s*(s*6-15)+10)*3;s=mx(s,3*ss(0,1,s/3),.0f);
 auto ar=[&](const f*a){int i=min(2,(int)s);f q=s-i;f p0=a[max(0,i-1)],p1=a[i],p2=a[i+1],p3=a[min(3,i+2)];return p1+.5f*q*(p2-p0+q*(2*p0-5*p1+4*p2-p3+q*(3*(p1-p2)+p3-p0)));};
 const f R1=3.14159265f/180;f tu=ar(au)*R1,lu=ar(bu),tf=ar(af)*R1,lf=ar(bf);if(s>=3)tf+=.012f*sinf(t*1.9f);
 f ex=px+cosf(tu)*lu,ey=py+sinf(tu)*lu,nx=cosf(tu)+cosf(tf),ny=sinf(tu)+sinf(tf),nl=sqrtf(nx*nx+ny*ny)+1e-4f;nx/=nl;ny/=nl;
 auto D=[&](int i,int on){return function<void(f&,f&)>([=](f&X,f&Y){f w=ss(-6,6,(X-ex)*nx+(Y-ey)*ny);if(on&&w<.6f){X=-1e6;return;}
   f su=au[i]*R1,sf=af[i]*R1,sx=px+cosf(su)*bu[i],sy=py+sinf(su)*bu[i];
   f dx=X-px,dy=Y-py,a=(dx*cosf(tu)+dy*sinf(tu))*bu[i]/lu,b=-dx*sinf(tu)+dy*cosf(tu);f ux=px+a*cosf(su)-b*sinf(su),uy=py+a*sinf(su)+b*cosf(su);
   dx=X-ex;dy=Y-ey;a=(dx*cosf(tf)+dy*sinf(tf))*bf[i]/lf;b=-dx*sinf(tf)+dy*cosf(tf);f fx=sx+a*cosf(sf)-b*sinf(sf),fy=sy+a*sinf(sf)+b*cosf(sf);X=mx(ux,fx,w);Y=mx(uy,fy,w);});};
 const Kol*L[4]={nullptr,&KG,&KD,&KC};f o2=ss(1.46f,1.56f,s),o3=ss(2.46f,2.56f,s);int b=o3>=1?3:o2>=1?2:1;f o[4]={0,1,o2,o3};f v0=ss(2.8f,2.9f,t);
 auto ciz=[&](int on){/*KB1*/for(int i=b;i<4;i++)if(i==b||o[i]>0)kolCiz(F,S.k,.42f,*L[i],D(i,on),(i==b?1:o[i])*(on?1:v0));/*KB0*/};
 if(v0<1)figur1(F,S,t,S1,1,true);
 ciz(0);figur1(F,S,t,PD,v0,v0>=1);if(s>1.7f)ciz(1);}
void cerceve(Fr&F,f t){static Fr G;static Kat K;f z,a;
 const f A=2.5f; // müzik: 96 bpm, ölçü 2.5 sn
 auto s1=[&](Fr&F){Sahne S;S.id=S1P;S.t0=0;f dv=ss(4.7f,8.15f,t);dv=dv*dv*dv;z=1.05f+.013f*t;z*=expf(dv*2.35f);S.k.z=z;f q=1-1/expf(dv*2.6f);S.k.u=mx(.5f,.50f,q);S.k.v=mx(.505f,.37f,q);S.k.ax=.5;S.k.ay=mx(.505f,.47f,q);S.k.px=.022f*sinf(t*.42f-1.1f);S.k.py=.012f-.004f*t;
   sahne(F,S,t);for(int i=0;i<4;i++){f x=-120+hs(i,1,40)*260+t*(74+22*hs(i,2,40)),y=1010-hs(i,3,40)*230-t*16+14*sinf(t*1.1f+i);marti(F,x,y,26+18*hs(i,4,40),t*(6.5f+hs(i,5,40)*2)+i*2,1-ss(5.0f,6.0f,t));}
   if(t<2.8f)figur1(F,S,t,S1,1,true);else sapkaKol(F,S,t);huzme(F,W*.98f,-60,.42f*(1-dv),t,V(1,.96,.84));if(t<7.6f)taclar(F,20,3,t,2);ucan(F,15,5,t,9,46,75,0,W,120,H*.92f,0,0,1-ss(6.2f,7.4f,t));
   if(dv>.02f){Fr G=F;for(int i=0;i<34;i++){f an=hs(i,1,51)*6.283f,p=fmodf(hs(i,2,51)+ (t-5)*.42f,1),d=powf(p,2.2f)*1400;kabarcik(F,G,540+cosf(an)*d,900+sinf(an)*d,8+90*p*p*hs(i,3,51),i,t,ss(.05f,.35f,p)*ss(5.6f,7.0f,t));}}
   f w=ss(6.95f,7.95f,t);if(w>0)for(int y=0;y<H;y++)for(int x=0;x<W;x++){f n=fb(x*.0032f,y*.0032f-t*.12f,4,61),l=fb(x*.0032f-.05f,y*.0032f-.06f-t*.12f,4,61);V c=mx(V(.86,.92,.985),V(1),cl(.75f+(l-n)*3.5f));V&o=F.at(x,y);o=mx(o,c,ss(0,.35f,w*1.35f-n*.6f));}
   };
 auto s2=[&](Fr&F){f q=t-8.0f,e=eo(q/2.9f);Sahne S;S.id=S2;S.t0=8;S.el=.35f+.65f*sinf(q*1.35f-.6f);S.k.z=mx(3.6f,1.07f,e)-.008f*q;S.k.u=.5f+.006f*sinf(q*.8f);S.k.v=mx(.515f,.5f,e)+.007f*sinf(q*1.35f-.6f);S.k.ay=mx(.5f,.5f,e);S.k.px=.006f*sinf(q*.9f);S.k.py=-.004f*q;sahne(F,S,t);
   // köpük nefes alır: avuçtaki kütleye hafif kabarma + üstüne hesaplanmış köpük
   f cx,cy;uvEkran(S.k,.5f,.505f,cx,cy);
   huzme(F,W*.05f,-80,.30f,t,V(1,.97,.88));Fr G=F;for(int i=0;i<26;i++){f b=hs(i,1,72)*4.2f+.5f,p=q-b;if(p<0)continue;f y=cy-60-p*(170+150*hs(i,2,72)),x=cx+(hs(i,3,72)-.5f)*300+30*sinf(p*2+i);kabarcik(F,G,x,y,(7+34*powf(hs(i,4,72),2))*ss(0,.5f,p),i+90,t,ss(0,.25f,p));}
   f wh=1-ss(0,.95f,q);if(wh>0)for(auto&c:F.c)c=mx(c,V(.985,.995,1),wh);};
 auto s3=[&](Fr&F){f q=t-12.5f;Sahne S;S.id=S3;S.t0=14.6;S.k.z=1.27f-.040f*q;S.k.u=.5f+.016f*(q-2.3f);S.k.v=.540f-.009f*q;S.k.ay=.53;S.k.px=-.021f*(q-2.3f);S.k.py=.020f*(q-2.3f);sahne(F,S,t);
   for(int y=0;y<H;y++)for(int x=0;x<W;x++){f u=((x+.5f)/W-S.k.ax)/S.k.z+S.k.u,v=((y+.5f)/H-S.k.ay)/S.k.z+S.k.v;f g=ss(.44f,.52f,v);if(g<=0)continue;f per=1/(.25f+(v-.44f)*2.2f);f n=fb(u*2.3f*per-t*.23f,v*5.5f*per*.7f+t*.05f,4,81);F.at(x,y)=F.at(x,y)*mx(V(1.05,1.04,1.0),V(.58,.69,.78),ss(.42f,.64f,n)*g*.85f*ss(.44f,.62f,v));} // yumuşak bulut gölgeleri
   huzme(F,W*.95f,-60,.36f,t,V(1,.96,.84));for(int i=0;i<6;i++){f x=1120-q*(150+40*hs(i,2,41))-hs(i,1,41)*420+60,y=900+hs(i,3,41)*260-q*46+16*sinf(t*1.2f+i*2),s=34+34*hs(i,4,41);golge(F,x+60,y+330,s*.8f,s*.22f,.8f,.20f);marti(F,x,y,s,t*(6+2*hs(i,5,41))+i*1.9f,1);}ucan(F,12,8,t,10,60,85,0,W,200,H*1.05f,0,.28f);
   K.sil();f b=ss(.3f,4.3f,q)*2.7f;dal(K,-40,330,-.12f,300,13,3,3,b,t,.5f);dal(K,1130,40,2.55f,250,11,3,8,b-.2f,t,.5f);bas(F,K,4);};
 auto s4=[&](Fr&F){f q=t-16.3f;Sahne S;S.id=S4;S.k.z=1.06f+.020f*q;S.k.u=.52;S.k.v=.52f;S.k.ay=.51;S.k.px=.011f*(q-2.9f);sahne(F,S,t);
   // arkada odak dışı fraktal çay ağacı büyür
   K.sil();dal(K,150,1990,-1.42f,520,24,4,5,ss(-.3f,5.2f,q)*3.6f,t,.9f);{static Fr A;A=F;bas(F,K,9,.80f);for(int i=0;i<W*H;i++){f u=((i%W+.5f)/W-S.k.ax)/S.k.z+S.k.u,v=((i/W+.5f)/H-S.k.ay)/S.k.z+S.k.v;f m=ss(.30f,.52f,R[S4].hr(u+S.k.px*.6f,v,0));F.c[i]=mx(F.c[i],A.c[i],m);}}
   huzme(F,60,-120,.62f,t,V(1,.97,.80));
   // yaprak ucundaki damla uzar ve düşer
   f dx,dy;uvEkran(S.k,.462f,.697f,dx,dy);dx-=.026f*sinf(t*1.1f)*ss(1.02f,.3f,.69f)*W;f qq=fmodf(q,2.4f);f p=max(0.f,qq-1.5f);f y=dy+8*ss(0,1.5f,qq)+1300*p*p,r=15*ss(0,1.2f,qq);Fr G=F;kabarcik(F,G,dx,y,r,401,t);nokta(F,dx-4,y-5,5,V(1,1,.9),1);
   for(int i=0;i<34;i++){f x=hs(i,1,91)*W+30*sinf(t*.7f+i),yy=fmodf(hs(i,2,91)*H-t*22+H*9,H);f s=.35f+.65f*sinf(t*(1.4f+hs(i,3,91))+i*2);if(s>0)nokta(F,x,yy,2.2f+3*hs(i,4,91),V(1,.98,.72),s*.8f);} // ışıyan polen
   };
 auto s5=[&](Fr&F){f q=t-21.7f;Sahne S;S.id=S5;S.t0=23.6;S.kar=ss(3.18f,3.34f,q);S.k.z=1.05f+.020f*q;S.k.u=.5;S.k.v=.53f;S.k.ay=.53;S.k.px=-.007f*(q-2.2f);S.k.py=.0025f*sinf(q*1.5f);sahne(F,S,t);
   {f in=ss(2.45f,4.15f,q),ak=1-ss(2.2f,2.7f,q);f fz=q*4.1f;f tx=ak*9*cosf(fz)-in*70,ty=16+ak*13*sinf(fz)+in*in*520,an=ak*.035f*sinf(fz+.8f)-in*.30f;f ca=cosf(an),sa=sinf(an);const f px=190,py=1330;
    auto T=[&](f&X,f&Y){f x=X-px-tx,y=Y-py-ty;X=px+x*ca+y*sa;Y=py-x*sa+y*ca;};
    auto Tg=[&](f&X,f&Y){X-=5;Y-=9;T(X,Y);};if(in<.98f){kolCiz(F,S.k,.62f,K5,Tg,.20f*(1-in),V(.35,.18,.22));kolCiz(F,S.k,.62f,K5,T,1);}}huzme(F,W*.9f,-80,.34f,t,V(1,.96,.86));
   // yanaktaki köpük: hesaplanmış küçük köpük kümesi + mini kabarcıklar
   f cx,cy;uvEkran(S.k,.566f,.585f,cx,cy);cx+=.007f*(q-2.2f)*.6f*W*S.k.z;Fr G=F;for(int i=0;i<26;i++){f a=hs(i,1,95)*6.283f,rr=sqrtf(hs(i,2,95));f ya=fmodf(q*.5f+hs(i,3,95),1);kabarcik(F,G,cx+cosf(a)*rr*52,cy+sinf(a)*rr*74,(3+8*hs(i,4,95))*ss(0,.3f,ya)*(1+.2f*ya),i+500,t,ss(1,.86f,ya)*.9f);}
   ucan(F,11,12,t,8,44,75,0,W*.8f,150,H,0,0);};
 auto s6=[&](Fr&F){f q=t-25.7f;Sahne S;S.id=S6;S.t0=27.6;S.k.z=1.05f+.016f*q;S.k.u=.5;S.k.v=.53;S.k.ay=.53;S.k.px=.007f*(q-2.0f);S.rcx=.463f;S.rcy=.7255f;S.rt=q<2.0f?q+.6f:q-1.55f;sahne(F,S,t);
   {const f ex=430,ey=880,A0=2.28f,A1=2.522f,A2=3.433f;f kk=ss(1.35f,3.0f,q);f th=mx(A0,A2,kk)+.03f*sinf(q*2.2f)*(1-kk)+.015f*sinf(q*1.7f)*kk;f gec1=ss(2.36f,2.42f,th),gec2=ss(2.93f,2.98f,th);
    auto D=[&](f a0){return function<void(f&,f&)>([=](f&X,f&Y){{static const f dx_[7]={431,436,441,449.4f,459.6f,474,502},dy_[7]={900,877.5f,857.3f,845,839,837.6f,841};if(X>=431&&X<502){int i=0;while(X>=dx_[i+1])i++;if(Y>mx(dy_[i],dy_[i+1],(X-dx_[i])/(dx_[i+1]-dx_[i]))){X=-1e6;return;}}}f mb=ss(A1,A2,th)-(a0>3?1:0),mg=expf(-((X-428)*(X-428)+(Y-862)*(Y-862))/(2*24*24.f));X-=12*mb*mg;Y+=12*mb*mg;f dx=X-ex,dy=Y-ey,w=ss(-20,12,dx*cosf(th)+dy*sinf(th))*(1-ss(392,406,X)*ss(849,839,Y)),an=(a0-th)*w,ca=cosf(an),sa=sinf(an);f hX=ex+dx,hY=ey+dy;X=ex+dx*ca-dy*sa;Y=ey+dx*sa+dy*ca;if(hX<406&&hY<842&&X>411&&Y<846)X=-1e6;});};
    auto Ya=[&](f a0){auto d=D(a0);return function<void(f&,f&)>([=](f&X,f&Y){f yy=Y;Y=2*983-Y;X+=2.2f*sinf(yy*.16f+t*3)+1.2f*sinf(yy*.37f-t*2.1f);d(X,Y);});};
    const Kol*P[3]={&K60,&K6A,&K6B};f a0[3]={A0,A1,A2};f o[3]={1,gec1,gec2};int bas0=gec2>=1?2:gec1>=1?1:0;for(int yn=0;yn<2;yn++)for(int i=bas0;i<3;i++)if(i==bas0||o[i]>0)kolCiz(F,S.k,.5f,*P[i],yn?D(a0[i]):Ya(a0[i]),(i==bas0?1:o[i])*(yn?1:.42f),yn?V(1):V(.72,.84,.95));
    if(q>1.7f){f hx=ex+(118)*cosf(th),hy=ey+118*sinf(th)+8;Fr G=F;for(int i=0;i<12;i++){f p=fmodf(q*1.5f+hs(i,1,43)*3,3.f)*.30f;f sx,sy;uvEkran(S.k,(hx+(hs(i,2,43)-.5f)*18)/756-S.k.px*.5f,hy/1344,sx,sy);f y=sy+900*p*p;f yer=.735f;f ex2,ey2;uvEkran(S.k,.46f,yer,ex2,ey2);if(y<ey2&&p<.8f){nokta(F,sx,y,3.2f+2*hs(i,3,43),V(.85,.96,1),.95f*ss(1.75f,2.1f,q));nokta(F,sx,y-7,2,V(.8,.95,1),.6f*ss(1.75f,2.1f,q));}}}}
   huzme(F,W*.95f,-60,.36f,t,V(1,.96,.86));
   Fr G=F;for(int i=0;i<9;i++){f x=100+880*hs(i,1,97)+22*sinf(t*.8f+i),y=1130-fmodf(hs(i,2,97)*900+t*70,900),r=9+34*powf(hs(i,3,97),2),a=ss(1130,1040,y)*ss(230,330,y);f my=1310+(1310-y)*.93f;f wx=9*sinf(my*.06f+t*3);if(my<H+50)kabarcik(F,G,x+wx,my,r*.95f,i+600,t,a*.42f);kabarcik(F,G,x,y,r,i+600,t,a);} // düzlemsel yansıma
   };
 auto s7=[&](Fr&F){f q=t-29.3f;Sahne S;S.id=S7;S.t0=31.5;S.k.z=1.075f+.010f*eo(q/7)*2;S.k.u=.5;S.k.v=.52;S.k.ay=.535f;S.k.px=0;S.k.py=.010f*(1-eo(q/3));S.ruz=.7f;S.rcx=.5;S.rcy=.885f;S.rt=q-.1f>3?fmodf(q-.1f,6.2f):q-.1f;sahne(F,S,t);
   f sx,sy;uvEkran(S.k,.496f,.834f,sx,sy);f g=ss(.35f,1.5f,q),yk=(1-eo((q-.35f)/1.15f))*-170;f by=sy+20+yk;f s=.93f;
   {f wy;f wx;uvEkran(S.k,.5f,.8985f,wx,wy);urunCiz(F,sx,wy+70,s,g*.8f,1,true,[&](f&X,f&Y){f d=(Y-wy)/200;X+=(5+10*d)*sinf(Y*.055f-t*2.4f)+6*(ns(X*.01f,Y*.04f-t*.8f,98)-.5f);});
    // suda taşın önündeki yansıma: taşı örtmesin diye taş yeniden basılır
    for(int y=wy-90;y<wy+4&&y<H;y++)for(int x=200;x<900;x++){f u=((x+.5f)/W-S.k.ax)/S.k.z+S.k.u,v=((y+.5f)/H-S.k.ay)/S.k.z+S.k.v;f m=R[S7].hr(u,v,3);(void)m;}}
   golge(F,sx+95,sy+26,190,34,.8f,.55f*g);golge(F,sx+4,by+(sy+20-by)*1.f+2,112,17,.55f,.75f*ss(.9f,1.5f,q)); // PCSS benzeri + temas AO
   // arka köpük, ürün, ön köpük
   taclar(F,9,6,t,2);
   f b1=eo((q-.8f)/2.2f),b2=eo((q-1.1f)/2.2f);
   if(b1>0){golge(F,sx+20,sy+46,285,40,.6f,.5f*b1);varlik(F,0,sx-4,sy+52,560,b1,t);}
   urunCiz(F,sx,by,s,g,1,false);
   if(b2>0){golge(F,sx,sy+40,120*b2,26,.7f,.35f*b2);varlik(F,1,sx+2,sy+66,540,b2,t+4);}
   // ürün kenarında ışık: emissive + bloom
   f gl=ss(1.6f,2.6f,q);nokta(F,sx-150*s,by-820*s,26,V(1,.98,.85),gl*(.55f+.25f*sinf(t*2)));
   huzme(F,40,-120,.44f,t,V(1,.96,.84));
   {Fr G=F;for(int i=0;i<16;i++){f yan=i&1?1:-1,x=540+yan*(235+270*hs(i,1,99))+20*sinf(t*.8f+i),h=1250,y=1500-fmodf(hs(i,2,99)*h+(q)*62*(.6f+.8f*hs(i,5,99)),h),r=8+40*powf(hs(i,3,99),2.2f),a=ss(1500,1400,y)*ss(250,400,y)*ss(.2f,1,q);f my=1690+(1690-y)*.9f;if(my<H+40)kabarcik(F,G,x+7*sinf(my*.05f+t*3),my,r,i+700,t,a*.4f);kabarcik(F,G,x,y,r,i+700,t,a);}}
   yazi(F,8,292,ss(1.1f,2.0f,q),0);yazi(F,7,560,ss(1.5f,2.4f,q),0);};
 // --- kurgu: bulut->köpük, kabarcık açılışı, halka dalga geçişi ---
auto erit=[&](function<void(Fr&)>A,function<void(Fr&)>B,f p){A(F);B(G);p=cl(p);f isik=ss(0,1,4*p*(1-p));for(int y=0;y<H;y++)for(int x=0;x<W;x++){f n=fb(x*.0022f,y*.0022f+t*.05f,3,77);f m=ss(0,1,p*1.6f-cl(n-.2f,0,.5f)*1.2f);V&o=F.at(x,y);o=mx(o,G.at(x,y),m);o=scr(o,V(1,.97,.86)*(isik*.16f));}for(auto&v:G.c)v=V();};
 if(t<8.0f)s1(F);
 else if(t<12.6f)s2(F);
 else if(t<14.15f){f ts=t;s2(F);s3(G);f p=(ts-12.6f)/1.5f,e=p*p*(1.4f-.4f*p);f r=30+1330*e,cx=mx(700,540,ss(0,1,p)),cy=mx(610,960,ss(0,1,p));Fr B=F;for(int y=max(0,(int)(cy-r-2));y<min(H,(int)(cy+r+2));y++)for(int x=max(0,(int)(cx-r-2));x<min(W,(int)(cx+r+2));x++){f dx=(x+.5f-cx)/r,dy=(y+.5f-cy)/r,d=sqrtf(dx*dx+dy*dy);if(d>1)continue;f k=mx(.50f*(1-p),0,1-d*d)+.0f;f b=1-k*powf(d,3);f mz=mx(1.0f,1,p);f X=mx(540,x,b*mz),Y=mx(960,y,b*mz);F.at(x,y)=mx(F.at(x,y),G.s(X,Y),cl((1-d)*r));}Fr Q=F;kabarcik(F,Q,cx,cy,r,77,t,1-ss(.70f,1,p),.42f);}
 else if(t<16.0f)s3(F);
 else if(t<17.6f)erit(s3,s4,(t-16.0f)/1.6f);
 else if(t<21.5f)s4(F);
 else if(t<23.1f)erit(s4,s5,(t-21.5f)/1.6f);
 else if(t<25.4f)s5(F);
 else if(t<27.0f)erit(s5,s6,(t-25.4f)/1.6f);
 else if(t<29.3f)s6(F);
 else if(t<30.6f){s6(F);s7(G);f p=(t-29.3f)/1.3f,r=2100*p*p*(1.6f-.6f*p);for(int y=0;y<H;y++)for(int x=0;x<W;x++){f dx=x-500,dy=(y-1370)*1.25f,d=sqrtf(dx*dx+dy*dy)+1,e=(d-r)/70;f w=expf(-e*e)*26*sinf(e*2.6f);V n=G.s(x+dx/d*w,y+dy/d*w),o=F.s(x+dx/d*w,y+dy/d*w);V c=mx(n,o,ss(-1,1,e));c=scr(c,V(.8,.93,1)*(expf(-e*e*2)*.45f*(1-p*.6f)));F.at(x,y)=c;}for(auto&v:G.c)v=V();}
 else s7(F);
 parla(F,.80f,.34f);altyazi(F,t);
 f son=ss(98.f,99.f,t),bas0=1;for(int y=0;y<H;y++)for(int x=0;x<W;x++){V&c=F.at(x,y);f vx=(x-540.f)/540,vy=(y-960.f)/960;c=c*(1-.06f*ss(.7f,1.9f,vx*vx+vy*vy));c=mx(c,V(1),son*.0f)*(bas0)*(1-son);}
}
int main(int n,char**a){const char*ad[]={"s1f","s1p","s2b","s3","s4b","s5p","s6p","s7","s5pd","s1g","s1d","s1c"};int F0=atoi(a[1]),N=atoi(a[2]),adim=n>3?atoi(a[3]):1;for(int i=0;i<12;i++)R[i].yukle(ad[i],i!=1&&i<8);for(int i=PG;i<=PC;i++){R[i].m=R[S1].m;vector<f>k(MW*MH);FILE*q=fopen(("veri/"+string(ad[i])+".kisi").c_str(),"rb");if(!q||fread(k.data(),4,k.size(),q)!=k.size())return 1;fclose(q);for(int j=0;j<MW*MH;j++)R[i].m[j*5+1]=k[j];}K5.yukle("kol5");KG.yukle("s1g");KD.yukle("s1d");KC.yukle("s1c");K60.yukle("kol60");K6A.yukle("kol6a");K6B.yukle("kol6b");{FILE*q=fopen("veri/kelime.bin","rb");f b[12];while(fread(b,4,12,q)==12){Kel k;k.w=b[0];k.h=b[1];k.x=b[2];k.y=b[3];k.b=b[4];k.s=b[5];k.son=b[6];k.pal=b[7];k.vur=b[8];k.li=b[9];k.en=b[10];k.wd=b[11];k.p.resize(size_t(k.w)*k.h*2);if(fread(k.p.data(),4,k.p.size(),q)!=k.p.size())return 1;KL.push_back(k);}fclose(q);}R[S1P].m=R[S1].m;UR.resize(844*342*4);FILE*q=fopen("veri/urun.f","rb");if(!q||fread(UR.data(),4,UR.size(),q)!=UR.size())return 1;fclose(q);for(int k=0;k<2;k++){q=fopen(("veri/f"+to_string(k+1)+".f").c_str(),"rb");f hd[2];if(!q||fread(hd,4,2,q)!=2)return 1;VW[k]=hd[0];VH[k]=hd[1];VA[k].resize(size_t(hd[0]*hd[1])*4);if(fread(VA[k].data(),4,VA[k].size(),q)!=VA[k].size())return 1;fclose(q);}
 // S1P haritasında figür boşluğu: derinlik/rüzgâr komşudan
 for(int y=0;y<MH;y++)for(int x=0;x<MW;x++){f*p=&R[S1P].m[(y*MW+x)*5];p[1]=0;}
 vector<unsigned char>o(W*H*3);static Fr F;for(int i=0;i<N;i++){int k=F0+i*adim;cerceve(F,k/60.f);for(int j=0;j<W*H;j++){f d=(hs(j%W,j/W,k)-.5f)/255;V c=F.c[j];o[j*3]=cl(c.x+d)*255+.5f;o[j*3+1]=cl(c.y+d)*255+.5f;o[j*3+2]=cl(c.z+d)*255+.5f;}fwrite(o.data(),1,o.size(),stdout);}}
