// "Bin Yıllık Dokunuş" - Bevira Akkunduz Buğdayı Unu, 1080x1920, 60 fps, 36.4 sn (+ logo)
// Fotoğraflar Google görsel aracından; tarla, el teması, taşın dönmesi, un, çark ve su bu dosyada hesaplanır. Bütün renkler doğrusal ışıkta.
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <string>
#include <algorithm>
using namespace std; typedef float f;
const int W=1080,H=1920; const f PI=3.14159265f;
struct V{f x,y,z;V(f a=0):x(a),y(a),z(a){}V(f a,f b,f c):x(a),y(b),z(c){}};
V operator+(V a,V b){return{a.x+b.x,a.y+b.y,a.z+b.z};} V operator-(V a,V b){return{a.x-b.x,a.y-b.y,a.z-b.z};} V operator*(V a,f s){return{a.x*s,a.y*s,a.z*s};} V operator*(V a,V b){return{a.x*b.x,a.y*b.y,a.z*b.z};}
f cl(f x,f a=0,f b=1){return x<a?a:x>b?b:x;} f ss(f a,f b,f x){x=cl((x-a)/(b-a));return x*x*(3-2*x);} f s5(f a,f b,f x){x=cl((x-a)/(b-a));return x*x*x*(x*(6*x-15)+10);}
f mx(f a,f b,f t){return a+(b-a)*t;} V mx(V a,V b,f t){return a+(b-a)*t;} f lum(V c){return c.x*.3f+c.y*.55f+c.z*.15f;}
f hs(int a,int b=0,int c=0){unsigned h=a*374761393u+b*668265263u+c*2147483647u;h=(h^(h>>13))*1274126177u;h=(h^(h>>15))*2246822519u;return((h^(h>>16))&0xffffff)/16777216.f;}
f ns(f x,f y,int s=0){int i=floorf(x),j=floorf(y);f u=x-i,v=y-j;u=u*u*(3-2*u);v=v*v*(3-2*v);return mx(mx(hs(i,j,s),hs(i+1,j,s),u),mx(hs(i,j+1,s),hs(i+1,j+1,s),u),v);}
f fb(f x,f y,int o=4,int s=0){f a=.5,r=0;for(int i=0;i<o;i++){r+=a*ns(x,y,s+i);x=x*2.03f+17;y=y*2.03f+5;a*=.5f;}return r;}
f LUT[256]; struct D4{V c;f a;};
void hata(const string&s){fprintf(stderr,"yok: %s\n",s.c_str());exit(1);}
// fotoğraf levhası: u8 sRGB + doğrusal 4. kanal
struct Im{int w=0,h=0,n=0;vector<unsigned char>p;
 void yukle(const string&s){FILE*F=fopen(("veri/"+s).c_str(),"rb");if(!F)hata(s);int d[3];if(fread(d,4,3,F)!=3)hata(s);w=d[0];h=d[1];n=d[2];p.resize(size_t(w)*h*n);if(fread(p.data(),1,p.size(),F)!=p.size())hata(s);fclose(F);}
 D4 al(f x,f y)const{x=cl(x-.5f,0,w-1.001f);y=cl(y-.5f,0,h-1.001f);int i=x,j=y;f a=x-i,b=y-j;const unsigned char*A=&p[(size_t(j)*w+i)*n],*B=A+n,*C=A+w*n,*D=C+n;f k0=(1-a)*(1-b),k1=a*(1-b),k2=(1-a)*b,k3=a*b;
  D4 r;r.c=V(LUT[A[0]]*k0+LUT[B[0]]*k1+LUT[C[0]]*k2+LUT[D[0]]*k3,LUT[A[1]]*k0+LUT[B[1]]*k1+LUT[C[1]]*k2+LUT[D[1]]*k3,LUT[A[2]]*k0+LUT[B[2]]*k1+LUT[C[2]]*k2+LUT[D[2]]*k3);r.a=n>3?(A[3]*k0+B[3]*k1+C[3]*k2+D[3]*k3)/255:1;return r;}
 V dz(f x,f y)const{x=cl(x-.5f,0,w-1.001f);y=cl(y-.5f,0,h-1.001f);int i=x,j=y;f a=x-i,b=y-j;const unsigned char*A=&p[(size_t(j)*w+i)*n],*B=A+n,*C=A+w*n,*D=C+n;f k0=(1-a)*(1-b)/255,k1=a*(1-b)/255,k2=(1-a)*b/255,k3=a*b/255;return V(A[0]*k0+B[0]*k1+C[0]*k2+D[0]*k3,A[1]*k0+B[1]*k1+C[1]*k2+D[1]*k3,A[2]*k0+B[2]*k1+C[2]*k2+D[2]*k3);}
};
// önceden çarpılmış, doğrusal RGBA kesim
struct Sp{int w=0,h=0;vector<f>p;void yukle(const string&s,bool bas=true,int ww=0,int hh=0){FILE*F=fopen(("veri/"+s).c_str(),"rb");if(!F)hata(s);w=ww;h=hh;if(bas){int d[2];if(fread(d,4,2,F)!=2)hata(s);w=d[0];h=d[1];}vector<_Float16>q(size_t(w)*h*4);if(fread(q.data(),2,q.size(),F)!=q.size())hata(s);fclose(F);p.resize(q.size());for(size_t i=0;i<q.size();i++)p[i]=q[i];}
 bool al(f x,f y,f*o)const{x-=.5f;y-=.5f;if(x<0||y<0||x>=w-1||y>=h-1){o[0]=o[1]=o[2]=o[3]=0;return false;}int i=x,j=y;f a=x-i,b=y-j;const f*A=&p[(size_t(j)*w+i)*4],*C=A+w*4;f k0=(1-a)*(1-b),k1=a*(1-b),k2=(1-a)*b,k3=a*b;for(int c=0;c<4;c++)o[c]=A[c]*k0+A[c+4]*k1+C[c]*k2+C[c+4]*k3;return true;}};
struct Fr{vector<V>c;Fr():c(W*H){}V&at(int x,int y){return c[y*W+x];}V s(f x,f y)const{x=cl(x,0,W-1.001f);y=cl(y,0,H-1.001f);int i=x,j=y;f p=x-i,q=y-j;const V*A=&c[j*W+i];return mx(mx(A[0],A[1],p),mx(A[W],A[W+1],p),q);}};
Im P1,M1,T1,S1,S1M,S1b,UN; Sp WS[5][5],GS[6][2],HS[2],TD; f SAP[5]; f TM[9],TI[9];
struct Deg{Im p,a,m;Sp t;f M[9],I[9],dx,dy,dk;}; Deg ET,K2;
void pr(const f*M,f x,f y,f&u,f&v){f w=M[6]*x+M[7]*y+M[8];u=(M[0]*x+M[1]*y+M[2])/w;v=(M[3]*x+M[4]*y+M[5])/w;}
void okuM(const char*s,f*a,int n){FILE*F=fopen(s,"r");if(!F)hata(s);for(int i=0;i<n;i++)if(fscanf(F,"%f",a+i)!=1)hata(s);fclose(F);}
void nokta(Fr&F,f cx,f cy,f r,V c,f a,f sy=1){f ry=r*sy;int x0=max(0,(int)(cx-r*2.2f)),x1=min(W-1,(int)(cx+r*2.2f)),y0=max(0,(int)(cy-ry*2.2f)),y1=min(H-1,(int)(cy+ry*2.2f));for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){f dx=(x+.5f-cx)/r,dy=(y+.5f-cy)/ry,w=a*expf(-(dx*dx+dy*dy)*1.6f);if(w>.003f){V&p=F.at(x,y);p=mx(p,c,min(1.f,w));}}}
void isik(Fr&F,f cx,f cy,f r,V c,f a){int x0=max(0,(int)(cx-r*2.4f)),x1=min(W-1,(int)(cx+r*2.4f)),y0=max(0,(int)(cy-r*2.4f)),y1=min(H-1,(int)(cy+r*2.4f));for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){f dx=(x+.5f-cx)/r,dy=(y+.5f-cy)/r,w=a*expf(-(dx*dx+dy*dy)*1.6f);if(w>.002f){V&p=F.at(x,y);p=p+c*w;}}}
void bokeh(Fr&F,f cx,f cy,f r,V c,f a){int x0=max(0,(int)(cx-r-1)),x1=min(W-1,(int)(cx+r+1)),y0=max(0,(int)(cy-r-1)),y1=min(H-1,(int)(cy+r+1));for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){f d=hypotf(x+.5f-cx,y+.5f-cy),w=a*cl(r-d+.5f)*(.75f+.35f*ss(r*.6f,r,d));if(w>0){V&p=F.at(x,y);p=p+c*w;}}}
// ------------------------------------------------------------------ başak
struct Golge{f x=0,y=0,rx=1,ry=1,a=0;};
void basak(Fr&F,int id,bool ay,f xs,f ys,f s,f bend,f b,V tint,V pus,f pa,const Golge*G=nullptr){
 static const f R[5]={0,3.5,9,22,50},K[5]={1,2,4,8,8};int l=0;while(l<3&&b>R[l+1])l++;f lt=cl((b-R[l])/(R[l+1]-R[l]));const Sp&A=WS[id][l],&B=WS[id][l+1];
 f hs0=WS[id][0].h,ws0=WS[id][0].w,L=(hs0+750)*s,dip=bend*bend/(1.7f*L);int y0=max(0,(int)(ys+dip)),y1=H;if(y0>=H)return;
 for(int y=y0;y<y1;y++){f sy=(y+.5f-ys-dip)/s,q=cl(1-sy/(hs0+750)),D=bend*q*q;f syy=min(sy,hs0-3);f xc=xs+D;f l0=ay?xc-(ws0-SAP[id])*s:xc-SAP[id]*s,r0=l0+ws0*s;if(sy>hs0){f hw=(40+b*1.2f)*s;l0=xc-hw;r0=xc+hw;}
  int x0=max(0,(int)l0),x1=min(W-1,(int)r0);if(x0>x1)continue;f h=(y-ys)/s;f ao=mx(.20f,1.f,ss(1400,380,h));
  for(int x=x0;x<=x1;x++){f sx=(x+.5f-xc)/s;sx=ay?SAP[id]-sx:SAP[id]+sx;f o[4],o2[4];bool g=A.al(sx/K[l],syy/K[l],o);if(lt>.01f){g|=B.al(sx/K[l+1],syy/K[l+1],o2);for(int c=0;c<4;c++)o[c]=mx(o[c],o2[c],lt);}
   if(!g||o[3]<.003f)continue;V c=V(o[0],o[1],o[2])*tint*ao;if(G&&G->a>0){f dx=(x-G->x)/G->rx,dy=(y-G->y)/G->ry;c=c*(1-G->a*expf(-(dx*dx+dy*dy)));}if(pa>0)c=mx(c,pus*o[3],pa);V&p=F.at(x,y);p=p*(1-o[3])+c;}}}
// ------------------------------------------------------------------ A: tarla ve el
struct Bas{f X,z,dy;int id;bool ay;f fa,tn;};vector<Bas>BA;const f CV=.20f;
f camA(f t){return CV*(t+.0f)-.25f*expf(-t*1.1f);}
void elYer(f t,f&hx,f&hy,f&ro){f g=s5(.5f,3.0f,t),c=s5(8.7f,10.6f,t);hx=mx(-1150,-262,g)+26*sinf(t*.8f)+18*sinf(t*1.7f+1)-760*c;hy=mx(290,448,g)+20*sinf(t*1.05f+.5f)+9*sinf(t*2.3f)-230*c;ro=.03f*sinf(t*.9f+1)-.10f*(1-g)-.12f*c;}
void kurA(){static const f Z[]={3.0,2.75,2.5,2.25,2.05,1.88,1.72,1.58,1.46,1.36,1.27,1.19,1.12,1.06,1.0,.95,.90,.80,.66,.50,.36};int k=0;for(f z:Z){f sp=.115f*powf(z,.55f);if(z>1.05f&&z<1.5f)sp*=1.35f;if(z<.97f)sp*=1.9f;if(z<.85f)sp=z>.7f?.24f:z>.6f?.34f:z>.4f?.40f:.52f;for(f X=-3.2f*z-1.2f;X<3.2f*z+2.8f;X+=sp){k++;Bas b;b.X=X+sp*(hs(k,1)-.5f)*1.1f;b.z=z*(1+.05f*(hs(k,2)-.5f));b.dy=hs(k,3)-.5f;b.id=min(4,(int)(hs(k,4)*5));b.ay=hs(k,5)>.5f;b.fa=hs(k,6)*6.28f;b.tn=hs(k,7);BA.push_back(b);}}
 sort(BA.begin(),BA.end(),[](const Bas&a,const Bas&b){return a.z>b.z;});}
f ruzgar(f X,f z,f t){return 26*sinf(t*1.25f-X*2.1f+z*1.7f)+14*sinf(t*2.35f-X*3.3f+z*4)+46*(ns(X*.9f-t*.55f,z*1.3f+t*.13f,77)-.42f);}
void elCiz(Fr&F,f t,f hx,f hy,f ro){const f k=1.05f/2;const Sp&A=HS[0];f cr=cosf(ro),sr=sinf(ro);f px=hx+300*1.05f,py=hy+200*1.05f;int x1=min(W-1,(int)(hx+930*1.05f));
 for(int y=max(0,(int)hy-60);y<min(H,(int)(hy+860));y++)for(int x=max(0,(int)hx-40);x<=x1;x++){f dx=x+.5f-px,dy=y+.5f-py;f u=(dx*cr+dy*sr)+px-hx,v=(-dx*sr+dy*cr)+py-hy;u/=1.05f;v/=1.05f;
  f w=ss(470,690,v);u+=w*(9*sinf(t*2.0f+u*.011f)+5*sinf(t*3.4f+u*.02f+2));v+=w*(6*sinf(t*1.7f+u*.016f+1)); // parmaklar tek tek kıpırdar
  f o[4];if(!A.al(u/k*1.05f,v/k*1.05f,o)||o[3]<.004f)continue;V c(o[0],o[1],o[2]);f al=ss(690,520,v);c=c*mx(.80f,1.10f,al);c=c*V(1.04f,.99f,.93f);V&p=F.at(x,y);p=p*(1-o[3])+c;}}
Sp DAG; // Erciyes: gerçek yükseklik verisinden, kuzeybatı yüzü
void A(Fr&F,f t){f cam=camA(t);const f hz=905;f zk=1+.05f*ss(0,10,t);
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){f X=(x-540)/zk/2.62f+430+cam*46,Y=(y-hz)/zk/2.62f+367;V c=P1.al(X,Y).c;if(y<1000){f o[4];f zd=1+.022f*ss(0,10,t);if(DAG.al((x-540)/zd/1.12f+508+cam*62,(y-hz)/zd/1.12f+622,o))c=c*(1-o[3])+V(o[0],o[1],o[2]);}c=c*V(1.0f,1.0f,1.02f);f gu=expf(-(powf((x-1010)/620.f,2)+powf((y-800)/520.f,2)));c=c+V(1,.80f,.48f)*(gu*.20f);F.at(x,y)=c;}
 f hx,hy,ro;elYer(t,hx,hy,ro);Golge G;G.x=hx+700;G.y=hy+930;G.rx=330;G.ry=330;G.a=.50f*s5(.8f,2.8f,t)*(1-s5(8.8f,10.2f,t));
 bool el=false;for(auto&b:BA){if(!el&&b.z<.985f){elCiz(F,t,hx,hy,ro);el=true;}
  f xs=540+(b.X-cam)*1000/b.z*zk;f s=.95f/b.z*zk;if(xs<-900*s-200||xs>W+900*s+200)continue;
  f yt=b.z>.85f?hz+(-.13f+.24f*b.dy)*1000/b.z:hz+(.16f+.30f*b.dy)*1000/b.z*(b.z<.45f?.62f:.9f);yt-=130*s;
  f be=ruzgar(b.X,b.z,t)/b.z;
  if(b.z<1.2f&&b.z>.84f){ // elin dokunuşu: yay + sönüm, her kare baştan çözülür
   f q=0,v=0,dt=1/60.f;for(f tt=max(0.f,t-6);tt<t;tt+=dt){f ax,ay_,r;elYer(tt,ax,ay_,r);f hw=camA(tt)+(ax+720-540)/1000.f,d=b.X-hw;f k=ss(-.34f,-.16f,d)*ss(.20f,.05f,d)*(1-ss(8.6f,9.6f,tt));f he=.155f*k*(1-.35f*fabsf(b.z-1)/.2f);f om=k>.1f?13:7.5f,ze=k>.1f?.7f:.13f;f ac=om*om*(he-q)-2*ze*om*v;v+=ac*dt;q+=v*dt;}be+=q*1000;}
  f coc=max(0.f,44*fabsf(1-1/b.z)-1.6f)*zk;coc=min(coc,66.f);f pa=b.z>1?.42f*ss(1.1f,3.0f,b.z):0;f tn=.86f+.26f*b.tn;V ti=V(1.12f,.98f,.82f)*tn*(b.z<.85f?.80f:1.f);
  basak(F,b.id,b.ay,xs,yt,s,be,coc/s,ti,V(.60f,.38f,.15f),pa,(b.z<1.4f&&b.z>.8f)?&G:nullptr);}
 for(int i=0;i<46;i++){f z=.5f+2*hs(i,31),X=fmodf(hs(i,32)*5+t*.05f*(hs(i,33)+.4f)-cam/z*.9f+20,1.6f)-.3f,Y=.32f+.42f*hs(i,34)+.02f*sinf(t*.8f+i);f tw=.5f+.5f*sinf(t*1.3f+i*2.1f);bokeh(F,X*W,Y*H-t*7*hs(i,35),2.5f+9*fabsf(1-1/z)*hs(i,36)+1,V(1,.82f,.5f),.10f*tw*ss(0,1,t));}}
// geçiş: kameranın dibinden geçen bulanık başaklar
f perdeX(f t){return mx(2150,-1150,cl((t-9.15f)/1.95f));}
void perde(Fr&F,f t){f px=perdeX(t);for(int i=0;i<34;i++){f x=px+(hs(i,51)-.5f)*1150,y=-420+1500*hs(i,52)-(i%3)*60;f s=2.3f+1.1f*hs(i,53);basak(F,i%5,hs(i,54)>.5f,x,y,s,120+80*sinf(t*2+i),26,V(1.0f,.86f,.66f)*(.62f+.3f*hs(i,55)),V(0),0);}}
// ------------------------------------------------------------------ B: tek başak
const f TT=16.0f; // tanenin düşüşü
void B(Fr&F,f t,f kay=0){f z=mx(1.05f,1.34f,s5(9.5f,17.5f,t)),cx=.44f,cy=.47f;f k=1664/1080.f/z;f sw=.6f+.4f*ss(10,12,t);
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){f u=(x-W*cx)*k+1664*cx,v=(y+kay-H*cy)*k+2958*cy;f q=cl(1-v/2700);f D=sw*(q*q*(34*sinf(t*1.25f)+15*sinf(t*2.3f+1))+q*10*(ns(v*.004f,t*.9f,5)-.5f));
  f m=expf(-powf((u-(980-v*.18f))/620,2));u-=D*m;V c=M1.al(u,v).c;f sun=ss(.0f,1.f,(x+y*.35f)/1500.f);c=c*(.90f+.22f*sun);F.at(x,y)=c;}
 f sc=1/k;for(int i=0;i<4;i++){f x=(i<2?-60+i*170:980+(i-2)*120),y=1330+130*hs(i,61);basak(F,(i*2+1)%5,i%2,x,y,2.1f+.5f*hs(i,62),70*sinf(t*1.1f+i)+60*(i<2?1:-1),24,V(.72f,.60f,.44f),V(0),0);}
 for(int i=0;i<40;i++){f X=fmodf(hs(i,71)+t*.022f*(hs(i,72)+.4f),1.1f)-.05f,Y=hs(i,73)-.012f*t*hs(i,74)+.01f*sinf(t+i);f tw=.5f+.5f*sinf(t*1.5f+i*1.7f);bokeh(F,X*W,Y*H,1.5f+7*hs(i,75)*hs(i,76),V(1,.80f,.45f),.13f*tw);}(void)sc;}
// ------------------------------------------------------------------ tane
void tane(Fr&F,int id,f cx,f cy,f s,f an,f al,f b,V ti,f uz=0){const Sp&A=GS[id%6][b>2?1:0];f k=b>2?2:1;f ca=cosf(an),sa=sinf(an);f R=170*s+uz;int n=uz>3?5:1;
 for(int y=max(0,(int)(cy-R));y<=min(H-1,(int)(cy+R));y++)for(int x=max(0,(int)(cx-170*s));x<=min(W-1,(int)(cx+170*s));x++){f o[4]={0,0,0,0},q[4];for(int i=0;i<n;i++){f dx=(x+.5f-cx)/s,dy=(y+.5f-cy-(n>1?(i/(n-1.f)-.5f)*uz:0))/s;if(A.al((160+dx*ca+dy*sa)/k,(160-dx*sa+dy*ca)/k,q))for(int c=0;c<4;c++)o[c]+=q[c]/n;}
  if(o[3]<.004f)continue;V&p=F.at(x,y);p=p*(1-o[3]*al)+V(o[0],o[1],o[2])*ti*al;}}
// ------------------------------------------------------------------ C: taş değirmen
const f TC=17.45f; f donC(f t){f u=max(0.f,t-TC);return .82f*(u-.9f*(1-expf(-u/.9f)));}
f kamC(f t){return mx(1.62f,1.02f,s5(17.2f,20.6f,t))+.02f*max(0.f,t-20);}
void ekC(f u,f v,f z,f&x,f&y){x=(u-374)*1.4286f*z+534;y=(v-664)*1.4286f*z+948;}
void C(Fr&F,f t){f z=kamC(t),rot=donC(t),cr=cosf(rot),sr=sinf(rot);const f kf=TM[0]>0?1:1;(void)kf;
 // kamera: tas.py ile aynı (f,th,cx,cy,d)
 const f fo=1023.85f,th=.593265f,cx=377.42f,cy=662.4845f,d=3.501012f;f c_=cosf(th),s_=sinf(th);const f hh=.262f;
 f un=ss(18.6f,22.4f,t);
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){f u=(x+.5f-534)/(1.4286f*z)+374,v=(y+.5f-948)/(1.4286f*z)+664;V c=T1.al(u*2.5f,v*2.5f).c;
  f X,Z;pr(TI,u,v,X,Z);f r=hypotf(X,Z);bool ust=false;
  if(r<1.0f&&v>500){ust=true;f hole=ss(.215f,.245f,hypotf(X+.012f,Z-.02f)),ke=ss(.995f,.955f,r)*hole;if(ke>0){f X2=X*cr-Z*sr,Z2=X*sr+Z*cr; // saat yönünde döner
    f o[4],q[4];auto al=[&](f a,f b,f*o){TD.al((a/1.06f*.5f+.5f)*1499+.5f,(-b/1.06f*.5f+.5f)*1499+.5f,o);};al(X2,Z2,o);al(X,Z,q);V n=V(o[0],o[1],o[2])*q[3];c=mx(c,n,ke);}}
  else if(v>640){ // yan yüz: ışınla silindir kesişimi
   f rx=(u-cx)/fo,ry=(v-cy)/fo;V R(rx,-(ry)*c_-1*s_*1.f,0);// dünya: X, Y yukarı, Z ileri ; kamera ekseni z=d+Z c - Y s, y(aşağı)=-(Z s + Y c)
   // ışın noktası kamera uzayında (rx,ry,1)*k ; dünyaya çevir
   f Dy=-(ry*c_)-(1*s_),Dz=-(ry*s_)+(1*c_),Oy=d*s_,Oz=-d*c_;f a=rx*rx+Dz*Dz,b=2*(Oz*Dz),cc=Oz*Oz-1,di=b*b-4*a*cc;(void)R;
   if(di>0){f k=(-b-sqrtf(di))/(2*a);f Yy=Oy+Dy*k,Xx=rx*k,Zz=Oz+Dz*k;if(Yy<.0f&&Yy>-hh){f tt=atan2f(Zz,Xx);f ta=tt+rot; // aynalı sarma: görünen ön yüz -150..-30 derece
      auto kat=[&](f a){f p=(a+PI*.5f)/(PI/3.2f);p=p-4*floorf((p+2)/4);p=fabsf(p)>1?(p>0?2-p:-2-p):p;return -PI*.5f+p*(PI/3.2f);};
      f t2=kat(ta);auto px=[&](f a,f&uu,f&vv){f X=cosf(a),Zq=sinf(a),yy=-(Zq*s_+Yy*c_),zz=d+Zq*c_-Yy*s_;uu=fo*X/zz+cx;vv=fo*yy/zz+cy;};f uu,vv;px(t2,uu,vv);V n=T1.al(uu*2.5f,vv*2.5f).c;
      // ışığı yerinde tut
      auto isk=[&](f a){f s=0;for(int i=-2;i<=2;i++)for(int j=-1;j<=1;j++){f uu,vv;px(a+i*.035f,uu,vv);s+=lum(T1.al(uu*2.5f,(vv+j*9)*2.5f).c);}return s/15+.004f;};
      n=n*cl(isk(tt)/isk(t2),.3f,3.f);f ke=ss(0.f,-.03f,Yy)*ss(-hh,-hh+.03f,Yy);c=mx(c,n,ke);}}}
  // un örtüsü: teknede birikir
  if(!ust&&un>0&&v>560){f X3,Z3;pr(TI,u,v-88,X3,Z3);f r3=hypotf(X3,Z3);f an=ss(.93f,1.0f,r3)*ss(1.24f,1.12f,r3);if(an>0){f n=fb(u*.045f,v*.07f,4,21);f k=an*ss(1.02f-un*1.05f,1.35f-un*1.0f,n+.25f)*ss(.012f,.05f,lum(c));c=mx(c,V(.80f,.70f,.54f)*(.10f+1.15f*min(1.f,lum(c)*2.6f)),k*.72f);}}
  F.at(x,y)=c;}
 // pencereden giren ışık: tozlu hacim
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){f u=(x-534)/(1.4286f*z)+374,v=(y-948)/(1.4286f*z)+664;if(v<120||v>800)continue;f a=(v-150)/470.f;if(a<0)continue;f m=80+a*300,w=48+a*95;f e=expf(-powf((u-m)/w,2)*1.6f)*ss(0,.12f,a)*ss(1.32f,.75f,a);if(e<.01f)continue;f n=fb(u*.012f-t*.10f,v*.012f+t*.16f,4,41);F.at(x,y)=F.at(x,y)+V(1,.86f,.62f)*(e*(.015f+.17f*n*n*(.5f+un)));}
 // akan taneler
 f gx,gy;ekC(374,672,z,gx,gy);for(int i=0;i<150;i++){f t0=17.95f+i*.031f+.02f*hs(i,81);f T=.62f;f q=(t-t0)/T;if(q<0||q>1)continue;f sy=-120-60*hs(i,82),yy=mx(sy,gy+14*z,q*q*.75f+q*.25f);f xx=gx+(hs(i,83)-.5f)*58*z*(1-.45f*q)+16*sinf(q*2+i);f v=(gy-sy)/T*(1.5f*q+.25f)/60*.8f;f al=ss(gy+16*z,gy-6*z,yy);tane(F,i,xx,yy,.125f*z*(.85f+.3f*hs(i,84)),hs(i,85)*6.3f+q*7*(hs(i,86)-.5f),al,0,V(1.0f,.95f,.86f)*.82f,v);}
 // taşların arasından dökülen un ve kepek
 if(un>0)for(int i=0;i<1500;i++){f per=.55f+.35f*hs(i,91),q=t/per+hs(i,92)*9;int n=floorf(q);q-=n;if(hs(i,n,93)>un)continue;f a=-PI*(.06f+.88f*hs(i,n,94));f R=1.0f+.10f*q+.05f*hs(i,n,95);f Yy=-hh-.17f*q*q-.01f;f X=cosf(a)*R,Zq=sinf(a)*R,yy=-(Zq*s_+Yy*c_),zz=d+Zq*c_-Yy*s_;f u=fo*X/zz+cx,v=fo*yy/zz+cy,sx,sy;ekC(u,v,z,sx,sy);bool kep=hs(i,n,96)>.86f;f li=.35f+.65f*ss(120,640,u);nokta(F,sx,sy,(kep?1.4f:1.2f+7*q*q*hs(i,97))*z,(kep?V(.36f,.20f,.08f):V(.82f,.72f,.55f))*li,(kep?.8f:.40f-.24f*q)*ss(0,.12f,q)*ss(1,.7f,q),1.5f);}
 for(int i=0;i<70;i++){f X=fmodf(hs(i,101)+.02f*t*(hs(i,102)-.3f)+2,1.f),Y=fmodf(hs(i,103)-.018f*t*(hs(i,104)+.3f)+3,1.f);f ld=expf(-powf((X-(.17f+Y*.55f))/.16f,2));isik(F,X*W,Y*H,1.3f+1.6f*hs(i,105),V(1,.86f,.6f),ld*.45f*(.5f+.5f*sinf(t*1.7f+i)));}}
// ------------------------------------------------------------------ canlı değirmen (etiket + gerçek)
struct Can{f don,su,ag;}; // çark açısı, su akışı, ağaç
V degirmen(const Deg&D,f x,f y,f t,const Can&k,bool foto){const f S=2;
 if(k.ag>0){f g=D.a.al(x*S,y*S).a;if(g>.01f){f a=g*k.ag;x+=a*(2.4f*sinf(t*1.5f+y*.021f+x*.008f)+3.2f*(ns(x*.022f-t*.7f,y*.022f,7)-.5f)+.8f*sinf(t*4.1f+x*.09f+y*.05f));y+=a*1.6f*(ns(x*.03f,y*.03f+t*.8f,8)-.5f);}}
 D4 P=D.p.al(x*S,y*S);V c=P.c;
 if(k.su>0&&P.a>.01f){f vx=-.86f,vy=.5f;if(x>540&&y<760){f q=ss(540,760,x);vx=mx(-.7f,.5f,q);vy=.6f;}f n=ns(x*.013f,y*.03f,9);f T=1.5f,p=t/T+n*1.0f,a=p-floorf(p),b=p+.5f-floorf(p+.5f),wa=1-fabsf(2*a-1);f sp=30*k.su*P.a*(.7f+.6f*n);
   f wx=1.8f*sinf(y*.16f+t*3.1f+x*.03f)*k.su*P.a,wy=1.2f*sinf(x*.07f+t*2.6f)*k.su*P.a;V c1=D.p.al((x-vx*sp*(a-.5f)+wx)*S,(y-vy*sp*(a-.5f)+wy)*S).c,c2=D.p.al((x-vx*sp*(b-.5f)+wx)*S,(y-vy*sp*(b-.5f)+wy)*S).c;V w=mx(c2,c1,wa);c=mx(c,w,min(1.f,P.a*k.su*1.4f));
   f gl=ss(.80f,.96f,ns(x*.30f-t*1.7f,y*.8f+t*.9f,13))*ss(.55f,.9f,ns(x*.05f+t*.3f,y*.09f,14));c=c+V(1,.92f,.75f)*(gl*P.a*k.su*(foto?.55f:.20f));}
 V m=D.m.dz(x*S,y*S);
 if(m.x>.004f){V w=c*.10f+(foto?V(.006f,.004f,.002f):V(.020f,.010f,.004f));f ro=k.don,cr=cosf(ro),sr=sinf(ro);auto cark=[&](f px,f py,f*o){f X,Y;pr(D.I,px,py,X,Y);f a=X*cr+Y*sr,b=-X*sr+Y*cr;return D.t.al((a/1.05f*.5f+.5f)*1099+.5f,(b/1.05f*.5f+.5f)*1099+.5f,o);};
   f o[4];f gx=(x-D.dx-506*(1-D.dk))/D.dk,gy=(y-D.dy-457*(1-D.dk))/D.dk;if(cark(gx,gy,o))w=w*(1-o[3])+V(o[0],o[1],o[2])*(foto?.30f:.34f);
   // kürekler: ön ve arka jantı bağlayan tahtalar
   for(int i=0;i<20;i++){f a=i*2*PI/20+ro,ca=cosf(a),sa=sinf(a);if(ca>.45f)continue;f u0,v0,u1,v1;pr(D.M,ca,sa,u0,v0);pr(D.M,ca*.80f,sa*.80f,u1,v1);
     f bx=u0*D.dk+506*(1-D.dk)+D.dx,by=v0*D.dk+457*(1-D.dk)+D.dy;f ex=bx-u0,ey=by-v0,gx_=u1-u0,gy_=v1-v0;f de=ex*gy_-ey*gx_;if(fabsf(de)<1)continue;f qx=x-u0,qy=y-v0;f A=(qx*gy_-qy*gx_)/de,B=(ex*qy-ey*qx)/de;if(A<0||A>1||B<-.05f||B>1)continue;
     f ka=ss(.10f,.03f,fabsf(B-.03f));f n=.7f+.6f*ns(A*3+i*7,B*26,15);f wo[4];{f ra=.872f+.10f*B,wa=3.35f+.27f*A+(i%5)*.0f;D.t.al((ra*cosf(wa)/1.05f*.5f+.5f)*1099,(ra*sinf(wa)/1.05f*.5f+.5f)*1099,wo);}V wd=V(wo[0],wo[1],wo[2])*(.8f+.4f*hs(i,5));V ic=wd*((foto?.42f:.50f)*(1-.72f*B)),ke=wd*(foto?1.15f:1.3f)+V(foto?.03f:.06f);(void)n;f e=ss(-.05f,-.02f,B)*ss(1,.9f,B)*ss(0,.04f,A)*ss(1,.96f,A);w=mx(w,mx(ic,ke,ka),e);}
   if(cark(x,y,o))w=w*(1-o[3])+V(o[0],o[1],o[2]);
   f X,Y;pr(D.I,x,y,X,Y);f r=hypotf(X,Y);if(r<.25f)w=mx(w,D.a.al(x*S,y*S).c,ss(.240f,.228f,r));
   f u0,v0;pr(D.M,0,0,u0,v0);w=w*(.88f+.22f*ss(200,-150,y-v0));c=mx(c,w,m.x);}
 // dökülen su
 if(m.z>.001f||(x>470&&x<780&&y>430&&y<720)){const f lx=foto?512:500,ly=foto?462:462;f dx=x-lx,dy=y-ly;f vx=.95f*ss(150,0,dy),vy=ss(-12,70,dy)+.12f;f n=ns(x*.035f,3,19);f T=.44f,p=t/T+n*2,a=p-floorf(p),b=p+.5f-floorf(p+.5f),wa=1-fabsf(2*a-1);f sp=46*k.su*ss(0,85,hypotf(dx,dy));
   auto su=[&](f q,V&cc,f&al){f X=x-vx*sp*q+1.5f*sinf(y*.09f-t*9+x*.06f)*k.su,Y=y-vy*sp*q;cc=D.a.al(X*S,Y*S).c;al=D.m.dz(X*S,Y*S).z;};V c1,c2;f a1,a2;su(a-.5f,c1,a1);su(b-.5f,c2,a2);f al=mx(a2,a1,wa);if(al>.003f){V cc=(c2*(a2*(1-wa))+c1*(a1*wa))*(1/(al+1e-4f));c=mx(c,cc*(foto?1.05f:1.f),al);}
   }
 if(k.su>0){f by=foto?672:640,bx=foto?640:610;f e=expf(-(powf((x-bx)/105,2)+powf((y-by)/26,2)));if(e>.02f){f n=fb(x*.05f-t*.5f,y*.07f+t*1.3f,4,23);c=mx(c,foto?V(.80f,.84f,.86f):V(.85f,.86f,.84f),cl(e*ss(.38f,.72f,n)*k.su*.62f));}}
 return c;}
// ------------------------------------------------------------------ D: paket
const f HX=689.6f,HY=1098.6f,KS=1024/600.f; const f T_CAN=27.45f,T_DAL=28.9f,T_SON=32.5f,T_GER=30.9f;
f donD(f t){f u=max(0.f,t-T_CAN);return .62f*(u-1.2f*(1-expf(-u/1.2f)));}
void Dsah(Fr&F,f t){f e=s5(T_DAL,T_SON,t);const f s0=.73f,s1=3.46f;f gir=1+.035f*ss(22.5f,28.9f,t);f s=s0*gir*powf(s1/(s0*1.035f),e)*(1+.012f*max(0.f,t-31.6f));if(t<T_DAL)s=s0*gir;f ep=(powf(s1/s0,e)-1)/(s1/s0-1);ep=mx(e,ep,.35f);
 f hx=mx(540+(HX-512)*s0*gir,593,ep),hy=mx(1548-(1494-HY)*s0*gir,866,ep);f bs=1+(s/s0-1)*.30f,bf=ss(1.0f,1.5f,s/s0);
 Can kc{donD(t),ss(T_CAN,T_CAN+1.3f,t),ss(T_CAN+.2f,T_CAN+1.8f,t)};f ger=t-T_GER;f tab=hy+(1494-HY)*s;f px=hx-(HX-512)*s;
 f bou=0;if(t<31.2f)bou=1;
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){f ux=(x+.5f-hx)/s+HX,uy=(y+.5f-hy)/s+HY;V c;
  f ex=(ux-400)*KS,ey=(uy-850)*KS+34;f gm=0,kx=0,ky=0;
  if(ger>0){f an=mx(1.118f,1.061f,s5(T_GER+.6f,T_SON+.3f,t));kx=506.7f+(ex-494.2f)*1.061f;ky=457.3f+(ey-458.3f)*an;f d=hypotf(x-hx,(y-hy)*.9f);f R=1500*s5(0,2.3f,ger)-130;f n=fb(ex*.012f,ey*.012f,4,33);gm=ss(R+95,R-95,d+(n-.45f)*300)*ss(-2,14,kx)*ss(1026,1010,kx)*ss(-2,14,ky)*ss(1026,1010,ky);}
  if(gm<1){f a=0;V b;if(ux>-4&&uy>-4&&ux<1028&&uy<1540){D4 q=UN.al(ux*2.5f,uy*2.5f);b=q.c;a=q.a;}
   if(a<.999f&&bou>0){f sx=(x-540)/bs+540,sy=(y-1330)/bs+1330;V g=bf<1?S1.al(sx,sy).c:V(0);V g2=S1b.al(sx*.5f,sy*.5f).c;c=mx(g,g2,sy<1270?max(bf,.55f):bf);{f go=ss(560,120,sy)*(1-bf)*(1-.74f*S1M.al(sx,sy).c.x);c=mx(c,c*V(.20f,.40f,.72f),go);}c=c*V(1.04f,.97f,.86f)*mx(.92f,1.f,ss(1900,1300,y));
     // yumuşak gölge, temas karartması (AO) ve düzlemsel yansıma
     f dy=y-tab,rx=(x-px)/(455*s);if(sy>1275){f sh=.74f*expf(-powf(max(0.f,fabsf(rx-.10f)-.93f)/.10f,2))*expf(-powf((dy-6*s)/((dy>0?72:120)*s),2));f uz=.52f*expf(-powf(max(0.f,fabsf(rx-.42f+dy/(900*s))-.85f)/.20f,2))*ss(150*s,-160*s,dy)*(dy<60*s?1.f:0.f)*ss(60*s,20*s,dy);f ao=.72f*expf(-powf(max(0.f,fabsf(rx)-.95f)/.03f,2))*expf(-powf(dy/(15*s),2));c=c*(1-max(sh,uz))*(1-ao);
      if(dy>0&&dy<230*s){f ry=1488-dy/s*1.25f;f wob=6*(ns(x*.05f,y*.3f,3)-.5f);V r(0);f ra=0;for(int i=-2;i<=2;i++){D4 q=UN.al((ux+wob+i*7)*2.5f,(ry+i*6)*2.5f);r=r+q.c*(q.a*.2f);ra+=q.a*.2f;}f k=.20f*expf(-dy/(90*s))*(.55f+.9f*ns(x*.02f,y*.12f,4));c=c*(1-ra*k*.5f)+r*k;}}}
   if(a>0){if(kc.su>0||kc.don>0){if(ex>0&&ex<1022&&ey>36&&ey<988){f m=ss(0,22,ex)*ss(1022,960,ex)*ss(36,60,ey)*ss(988,960,ey)*ss(975,955,ex);f k=ss(T_CAN,T_CAN+.7f,t)*m;if(k>0)b=mx(b,degirmen(ET,ex,ey,t,kc,false),k);}}
     f li=mx(.80f,1.06f,ss(960,120,ux))*mx(.86f,1.f,ss(1500,1150,uy));li=mx(li,1.f,e);b=b*li;c=mx(c,b,a);}}
  if(gm>0){V r=degirmen(K2,kx,ky,t,kc,true);f so=expf(-(powf((kx-760)/420,2)+powf((ky-60)/330,2)));r=r*V(1.05f,.99f,.90f)+V(1,.80f,.50f)*(so*.10f);c=mx(c,r,gm);}
  if(ger>0&&gm>.0f&&gm<1){f w=gm*(1-gm)*4;c=c+V(1.0f,.62f,.20f)*(w*w*w*.34f*ss(2.3f,1.2f,ger));}
  F.at(x,y)=c;}
 // dalganın önünde uçuşan un ışıltısı
 if(ger>0&&ger<3)for(int i=0;i<240;i++){f a=hs(i,111)*6.283f,R=1500*s5(0,2.3f,ger-.10f*hs(i,112))-130+90*hs(i,113);if(R<0)continue;f x=hx+cosf(a)*R+14*sinf(t*3+i),y=hy+sinf(a)*R/.9f-20*ger*hs(i,114);isik(F,x,y,1.6f+3.2f*hs(i,115),V(1,.72f,.30f),1.3f*ss(2.8f,1.4f,ger)*(.4f+.6f*sinf(t*7+i*3)*sinf(t*7+i*3)));}
 // kuşlar
 f kg=ss(32.1f,33.0f,t);if(kg>0)for(int i=0;i<4;i++){f q=(t-31.5f)*.060f+i*.05f+.02f*hs(i,121);f x=W*(1.02f-q*1.9f)+i*34,y=150+i*31-110*q+14*sinf(t*.9f+i);f fl=sinf(t*(9+i*.7f)+i*2),sz=15+4*hs(i,122);for(int k=-1;k<=1;k+=2)for(int j=0;j<14;j++){f u=j/13.f;nokta(F,x+k*u*sz,y-(u*(1-.55f*u))*sz*fl*1.1f,1.9f*(1-.55f*u)+.5f,V(.05f,.055f,.06f),.75f*kg);}}
 // güneş huzmesi + un tozu
 f hz=ss(23.2f,25,t);for(int y=0;y<H;y++)for(int x=0;x<W;x++){f a=(x*.55f+y*.32f);f b=fb(a*.0042f+(ger>0?t*.02f:0),t*.05f,3,51);f k=ss(.40f,.72f,b)*ss(1500,0,hypotf(x-(ger>1?820:60),y+50))*hz;F.at(x,y)=F.at(x,y)+V(1,.80f,.48f)*(k*.075f);}
 for(int i=0;i<60;i++){f X=fmodf(hs(i,131)+.014f*t*(hs(i,132)-.3f)+2,1.f),Y=fmodf(hs(i,133)+.012f*t*(hs(i,134)-.6f)+3,1.f);f tw=.5f+.5f*sinf(t*1.4f+i*2.2f);bokeh(F,X*W,Y*H,1.3f+6*hs(i,135)*hs(i,136),V(1,.84f,.55f),.12f*tw*hz);}}
// ------------------------------------------------------------------ un bulutu (C -> D)
f bulut(f x,f y,f t,f&go){f u=x/W,v=y/(f)W;f a=t-22;f qx=fb(u*2.6f+a*.16f,v*2.6f-a*.42f,3,61),qy=fb(u*2.6f+5,v*2.6f+a*.3f,3,66);f n=fb(u*2.6f+qx*.55f-a*.05f,v*2.6f+qy*.55f-a*.60f,7,71);f n2=fb((u-.05f)*2.6f+qx*.55f-a*.05f,(v-.08f)*2.6f+qy*.55f-a*.60f,4,71);go=cl(.5f+(n-n2)*2.6f);
 f gel=s5(21.9f,23.05f,t)*2.0f,git=s5(23.05f,24.75f,t)*2.0f;f d=hypotf(u-.5f,(v-1.02f)*.7f);return cl((n-.47f)*2.4f+gel*1.15f-1.0f+(v-1.0f)*.35f*(1-ss(22.6f,23.2f,t)))*cl(1-((.50f-n)*2.2f+git*1.35f-.55f-d*.55f));}
// ------------------------------------------------------------------ yazı
struct Yz{f a,b,y;int h;vector<unsigned char>m;vector<unsigned short>t;};vector<Yz>YZ;
void yazi(Fr&F,f t){for(auto&q:YZ){if(t<q.a-.1f||t>q.b+.5f)continue;f so=1-ss(q.b-.05f,q.b+.42f,t);for(int j=-14;j<q.h+14;j++){int y=q.y+j;if(y<0||y>=H)continue;for(int x=0;x<W;x++){
   auto M=[&](int xx,int jj)->f{if(xx<0||xx>=W||jj<0||jj>=q.h)return 0;int k=jj*W+xx;int m=q.m[k];if(!m)return 0;f t0=q.t[k]/1000.f;return m/255.f*ss(t0,t0+.16f,t);};
   f g=0;static const int O[8][2]={{0,3},{5,4},{-5,4},{8,0},{-8,0},{0,10},{6,-5},{-6,-5}};for(auto&o:O)g+=M(x+o[0],j-o[1]);V&p=F.at(x,y);if(g>0)p=p*(1-min(.42f,g*.085f)*so);f m=M(x,j);if(m>0)p=mx(p,V(1.02f,1.0f,.95f),m*so);}}}}
int main(int c,char**v){int i0=atoi(v[1]),n=atoi(v[2]),st=c>3?atoi(v[3]):1;for(int i=0;i<256;i++){f x=i/255.f;LUT[i]=x<=.04045f?x/12.92f:powf((x+.055f)/1.055f,2.4f);}
 f tmin=i0/60.f,tmax=(i0+(n-1)*st)/60.f;auto lz=[&](f a,f b){return tmax>=a&&tmin<=b;};
 for(int i=0;i<5;i++){for(int l=0;l<5;l++)WS[i][l].yukle("w"+to_string(i)+"."+to_string(l));char s[40];sprintf(s,"veri/w%d.txt",i);okuM(s,&SAP[i],1);}
 for(int i=0;i<6;i++)for(int l=0;l<2;l++)GS[i][l].yukle("g"+to_string(i)+"."+to_string(l));
 if(lz(0,11.2f)){P1.yukle("p1");DAG.yukle("dag");HS[0].yukle("h.0");kurA();}if(lz(9,17.7f))M1.yukle("m1");if(lz(15.5f,24)){T1.yukle("t1");TD.yukle("tas.d",false,1500,1500);f a[18];okuM("veri/tas.txt",a,18);memcpy(TM,a,36);memcpy(TI,a+9,36);}
 if(lz(22,99)){S1.yukle("s1");S1b.yukle("s1b");S1M.yukle("s1m");UN.yukle("un");for(auto p:{make_pair(&ET,string("et")),make_pair(&K2,string("k2"))}){p.first->p.yukle(p.second+".p");p.first->a.yukle(p.second+".a");p.first->m.yukle(p.second+".m");p.first->t.yukle(p.second+".t");f a[21];okuM(("veri/"+p.second+".txt").c_str(),a,21);memcpy(p.first->M,a,36);memcpy(p.first->I,a+9,36);p.first->dx=a[18];p.first->dy=a[19];p.first->dk=a[20];}}
 {FILE*Fy=fopen("veri/yazi.bin","rb");int k;if(!Fy||fread(&k,4,1,Fy)!=1)hata("yazi");while(k--){Yz q;f d[4];if(fread(d,4,4,Fy)!=4)hata("yazi");q.a=d[0];q.b=d[1];q.y=d[2];q.h=d[3];q.m.resize(q.h*W);q.t.resize(q.h*W);if(fread(q.m.data(),1,q.m.size(),Fy)!=q.m.size()||fread(q.t.data(),2,q.t.size(),Fy)!=q.t.size())hata("yazi");YZ.push_back(q);}fclose(Fy);}
 Fr X,Y,Z;vector<unsigned char>out(W*H*3);
 for(int k=0;k<n;k++){int fr=i0+k*st;f t=fr/60.f;
  if(t<11.2f){if(t<11.1f&&t<=10.95f)A(X,t);if(t>9.2f){B(Y,t);f px=perdeX(t);if(t>10.95f)X=Y;else for(int y=0;y<H;y++)for(int x=0;x<W;x++)X.at(x,y)=mx(X.at(x,y),Y.at(x,y),ss(px-240,px+240,x+60*sinf(y*.004f+1)));perde(X,t);}}
  else if(t<17.75f){ // tane düşer, kamera onunla iner
   f pan=2620*s5(16.12f,17.45f,t),pa2=2620*s5(16.12f,17.45f,t-1/60.f),hv=pan-pa2;if(t<16.1f)B(X,t);else{f ka=min(pan,320.f);B(Y,min(t,17.4f),ka);C(Z,t);int nb=hv>4?9:1;f gir=ss(0,600,pan);for(int y=0;y<H;y++)for(int x=0;x<W;x++){V c(0);for(int i=0;i<nb;i++){f wy=y+pan+(nb>1?((i+hs(x,y,fr+9))/(f)nb-.5f)*hv*.9f:0);f m=ss(1500,2560,wy)*gir;V a(0),b(0);if(m<1)a=Y.s(x,wy-ka)*mx(1,.35f,gir*ss(1500,2500,wy));if(m>0){f q=wy-2620;b=Z.s(x,q<0?-q*.5f:q)*mx(.12f,1.f,ss(-620,0,q));}c=c+mx(a,b,m);}X.at(x,y)=c*(1.f/nb);}}
   {f tt=t-TT;f z=mx(1.05f,1.34f,s5(9.5f,17.5f,TT)),k=1.4286f*z;f x0=(330-756*.44f)*k+W*.44f,y0=(742-1344*.47f)*k+H*.47f;if(tt>-.0f){f gx,gy;ekC(374,672,kamC(t),gx,gy);f fall=ss(17.05f,17.52f,t);f y=mx(y0+min(260.f,1500*tt*tt*.5f),620,s5(16.25f,17.1f,t));y=mx(y,gy+6,fall*fall);f x=mx(x0,gx,s5(16.1f,17.4f,t));f s=mx(.50f,.90f,ss(16.0f,16.6f,t))*mx(1,.24f,ss(16.75f,17.5f,t));f al=ss(0,.12f,tt)*(1-ss(17.5f,17.56f,t));V ti=mx(V(1.0f,.96f,.88f),V(.80f,.72f,.60f),ss(16.8f,17.3f,t));tane(X,2,x,y,s,.25f+tt*2.3f*ss(0,.5f,tt),al,0,ti);}}}
  else if(t<21.8f)C(X,t);
  else if(t<24.85f){bool c1=t<23.2f,d1=t>22.7f;if(c1)C(X,t);if(d1)Dsah(Y,t);f m=ss(22.95f,23.15f,t);for(int y=0;y<H;y++)for(int x=0;x<W;x++){V b=c1&&d1?mx(X.at(x,y),Y.at(x,y),m):c1?X.at(x,y):Y.at(x,y);f go,a=bulut(x,y,t,go);V k=mx(V(.50f,.41f,.30f),V(.98f,.92f,.81f),go*.75f+.25f*ss(22.4f,23.2f,t));X.at(x,y)=mx(b,k,a);}}
  else Dsah(X,t);
  // parlama (bloom), kontrast, kenar kararması, ince kumlanma
  static vector<V>bl,b2;const int w=W/6,h=H/6;bl.assign(w*h,V(0));b2=bl;for(int y=0;y<h;y++)for(int x=0;x<w;x++){V s(0);for(int j=0;j<6;j+=2)for(int i=0;i<6;i+=2)s=s+X.at(x*6+i,y*6+j);s=s*(1/9.f);f l=lum(s);bl[y*w+x]=s*(ss(.55f,1.15f,l));}
  for(int pa=0;pa<3;pa++){int r=pa==2?16:7;for(int y=0;y<h;y++){V s(0);for(int x=-r;x<=r;x++)s=s+bl[y*w+min(max(x,0),w-1)];for(int x=0;x<w;x++){b2[y*w+x]=s*(1.f/(2*r+1));s=s+bl[y*w+min(x+r+1,w-1)]-bl[y*w+max(x-r,0)];}}for(int x=0;x<w;x++){V s(0);for(int y=-r;y<=r;y++)s=s+b2[min(max(y,0),h-1)*w+x];for(int y=0;y<h;y++){bl[y*w+x]=s*(1.f/(2*r+1));s=s+b2[min(y+r+1,h-1)*w+x]-b2[max(y-r,0)*w+x];}}}
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){f u=cl((x+.5f)/6-.5f,0,w-1.001f),q=cl((y+.5f)/6-.5f,0,h-1.001f);int i=u,j=q;u-=i;q-=j;V b=mx(mx(bl[j*w+i],bl[j*w+i+1],u),mx(bl[j*w+w+i],bl[j*w+w+i+1],u),q);V&p=X.at(x,y);p=p+b*.38f;f vx=(x-540)/540.f,vy=(y-960)/960.f;p=p*(1-.20f*ss(.7f,1.9f,vx*vx+vy*vy));}
  yazi(X,t);f kr=ss(0,.7f,t);
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){V p=X.at(x,y)*kr;f g=(hs(x,y,fr)-.5f);unsigned char*o=&out[(y*W+x)*3];f*q=&p.x;for(int i=0;i<3;i++){f a=q[i]<0?0:q[i];a=a>.72f?.72f+.28f*(1-expf(-(a-.72f)/.28f)):a;a=a<=.0031308f?a*12.92f:1.055f*powf(a,1/2.4f)-.055f;a+=g*.018f*(1-.5f*a);o[i]=cl(a)*255+.5f;}}
  fwrite(out.data(),1,out.size(),stdout);}
}
