// Sihirli Maske: ./film ilk son adim bolen > rgb24   (4K 120 kare; bolen 1 = 2160x3840)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <string>
#include <fstream>
#include <algorithm>
#include <cstdint>
using namespace std; typedef uint8_t u8; typedef float f;
static const int TW=2160,TH=3840,w=941,h=1672,SW=1100,SH=1450;
struct V{f x,y,z;}; static inline V operator+(V a,V b){return{a.x+b.x,a.y+b.y,a.z+b.z};} static inline V operator-(V a,V b){return{a.x-b.x,a.y-b.y,a.z-b.z};}
static inline V operator*(V a,f b){return{a.x*b,a.y*b,a.z*b};} static inline V operator*(V a,V b){return{a.x*b.x,a.y*b.y,a.z*b.z};}
static inline f cl(f a,f b=0,f c=1){return a<b?b:a>c?c:a;} static inline f ss(f a,f b,f x){x=cl((x-a)/(b-a));return x*x*(3-2*x);} static inline f mx(f a,f b,f t){return a+(b-a)*t;} static inline V mx(V a,V b,f t){return a+(b-a)*t;}
static inline f eio(f x){x=cl(x);return x*x*x*(x*(x*6-15)+10);} static inline f eo(f x){x=1-cl(x);return 1-x*x*x;}
template<class T> vector<T> oku(const char*n){string p=string("h/")+n;FILE*g=fopen(p.c_str(),"rb");if(!g){perror(n);exit(1);}fseek(g,0,2);long s=ftell(g);rewind(g);vector<T>v(s/sizeof(T));if(fread(v.data(),1,s,g)!=(size_t)s)exit(1);fclose(g);return v;}
static vector<u8> Ci,Ac,Ka,h1,h2,h3,h4,Ku,Da,Yz; static vector<f> Ak;
template<int C> static inline void orn(const u8*t,int W,int H,f x,f y,f*o){x=cl(x-.5f,0,W-1.001f);y=cl(y-.5f,0,H-1.001f);int i=x,j=y;f a=x-i,b=y-j;const u8*p=t+(j*(long)W+i)*C,*q=p+W*C;
 f k0=(1-a)*(1-b),k1=a*(1-b),k2=(1-a)*b,k3=a*b;for(int c=0;c<C;c++)o[c]=p[c]*k0+p[c+C]*k1+q[c]*k2+q[c+C]*k3;}
static inline V res(const vector<u8>&t,f x,f y){f o[3];orn<3>(t.data(),TW,TH,x*TW,y*TH,o);return{o[0],o[1],o[2]};}
static inline uint32_t ha(uint32_t a){a^=a>>16;a*=0x7feb352d;a^=a>>15;a*=0x846ca68b;return a^a>>16;} static inline f r1(int i,int j=0,int k=0){return (ha(i*374761393u+j*668265263u+k*2147483647u+11)&0xffffff)/16777216.f;}
static inline f gu(f x,f y){int i=floorf(x),j=floorf(y);f a=x-i,b=y-j;a=a*a*(3-2*a);b=b*b*(3-2*b);return mx(mx(r1(i,j),r1(i+1,j),a),mx(r1(i,j+1),r1(i+1,j+1),a),b);}
static inline f fb(f x,f y,int n=4){f s=0,a=.5;for(int i=0;i<n;i++){s+=a*gu(x,y);x=x*2.03f+7.1f;y=y*2.03f+3.7f;a*=.5f;}return s;}
struct Yazi{string ad;int i,w,h,x,y;V c;long of;f in,out;}; static vector<Yazi> Y; static f gz[2][4]; static f alt[6];
// ---- zaman
static const f TM0=5.0f,TM1=7.5f,TU[5]={11.68f,13.34f,15.01f,16.68f,18.34f};
static f kirp(f t,f a,f b){ // tek goz kirpma: 0 acik 1 kapali
 return t<a||t>b?0:sinf(3.14159f*powf((t-a)/(b-a),.75f));}
static f gozk(f t){f e=max(kirp(t,1.25,1.52),kirp(t,3.95,4.22));e=max(e,kirp(t,6.35,6.85));e=max(e,eio((t-7.9f)/.75f));return e;}
int main(int c,char**v){bool sade=getenv("SADE"),foto=getenv("FOTO"); // FOTO: bastaki yuz sabit fotograf, film 624. kareden baslar
 int f0=atoi(v[1]),f1=atoi(v[2]),ad=atoi(v[3]),B=atoi(v[4]);int W=TW/B,H=TH/B;
 Ci=oku<u8>("ciplak.raw");Ac=oku<u8>("acik.raw");Ka=oku<u8>("kapali.raw");h1=oku<u8>("har1.raw");h2=oku<u8>("har2.raw");h3=oku<u8>("har3.raw");h4=oku<u8>("har4.raw");Ku=oku<u8>("kutu.raw");Da=oku<u8>("dal.raw");Yz=oku<u8>("yazi.raw");Ak=oku<f>("akis.raw");
 {ifstream g("h/goz.txt");for(auto&a:gz)for(f&b:a)g>>b;ifstream k("h/alt.txt");for(f&b:alt)k>>b;ifstream y("h/yazi.txt");Yazi q;while(y>>q.ad>>q.i>>q.w>>q.h>>q.x>>q.y>>q.c.x>>q.c.y>>q.c.z>>q.of)Y.push_back(q);}
 {int na=0;for(auto&q:Y){if(q.ad=="a"){q.in=.45f+.24f*na++;q.out=4.55f;}else if(q.ad=="b"){q.in=2.2f+.07f*q.i;q.out=4.6f;}
  else if(q.ad[0]=='u'){int k=q.ad[1]-'0';f sz=q.h>400?0:q.h>240?.22f:.42f;q.in=TU[k]+.02f+sz+.06f*q.i;q.out=TU[k+1]-.34f;}
  else if(q.ad=="s"){q.in=18.75f+.22f*q.i+(q.h>480?.44f:0);q.out=99;}else{q.in=19.7f+.08f*q.i;q.out=99;}}}
 if(foto)for(auto&q:Y)if(q.ad=="a"||q.ad=="b"){q.in=-9;q.out=9.05f;}
 const V AKS[4]={{168,204,240},{240,166,208},{160,212,200},{190,214,150}};
 vector<V> im(W*H);vector<f> em(W*H);vector<u8> cik(W*H*3);int bw=W*B/16+1,bh=H*B/16+1;vector<f> bl(bw*bh),b2(bw*bh);
 for(int fr=f0;fr<f1;fr+=ad){f t=fr/120.f;
  f vA=1-ss(10.55,11.0,t); bool sA=t<11.0f,sB=!sA; f beyaz=sA?ss(10.05,10.85,t):1-ss(11.0,12.0,t);
  f zk=1.03f+.085f*eio(t/9.6f)+.06f*ss(4.5,8.5,t); if(t>9.1f)zk*=expf(2.0f*powf(cl((t-9.1f)/1.9f),2.2f));
  f ck=eio((t-9.1f)/1.7f); f cx=mx(.515f,.385f,ck),cy=mx(.40f,.49f,ck); f e=gozk(t),gul=eio((t-7.9f)/1.1f);if(foto){zk=1.03f;if(t>9.1f)zk*=expf(2.0f*powf(cl((t-9.1f)/1.9f),2.2f));e=gul=0;}
  f px=.0085f*sinf(t*.62f-.9f),py=.0022f*sinf(t*.5f),nef=.0017f*sinf(t*1.55f);if(foto)px=py=nef=0;f T=t;
  f pr=cl((t-TM0)/(TM1-TM0)); f yf0=mx(.135f,.665f,pr*pr*(3-2*pr)*.55f+pr*.45f); f isik=.5f+.5f*sinf(t*.35f);
  // kutular
  struct Kt{f x,y,s,dy;int a,b;f m;};vector<Kt> kt; V aks=AKS[0];
  if(sB){int k=0;while(k<3&&t>TU[k+1]-.35f)k++;f m=k?eio((t-TU[k]+.35f)/.75f):1;f la=eio((t-18.0f)/1.1f);f s0=.95f;
   aks=mx(k?AKS[k-1]:AKS[0],AKS[k],m);aks=mx(aks,V{232,206,176},la);
   Kt q{mx(1080,1580,la),mx(2620,2990,la),mx(s0,.69f,la),(1-eo((t-11.15f)/1.15f))*1420,k?k-1:0,k,m};
   for(int i=0;i<3;i++){f g=eo((t-18.45f-.2f*i)/1.1f);if(g>0){static const f KX[3]={610,1560,590},KY[3]={2010,2010,2990},KS[3]={.56f,.56f,.69f};kt.push_back({KX[i],KY[i],KS[i],(1-g)*1420,i,i,1});}}kt.push_back(q);}
  auto bot=[&](f u){return u<alt[2]?alt[1]+(alt[3]-alt[1])*(u-alt[0])/(alt[2]-alt[0]):alt[3]+(alt[5]-alt[3])*(u-alt[2])/(alt[4]-alt[2]);};
  auto kor=[&](const Kt&q,f u,f vv,f*o){ // kutu ornegi + isik silmesi
   if(u<1||u>SW-1||vv<1||vv>SH-1){o[3]=0;return;}orn<4>(Ku.data()+(long)q.b*SW*SH*4,SW,SH,u,vv,o);o[4]=0;
   if(q.m<1){f a[4];orn<4>(Ku.data()+(long)q.a*SW*SH*4,SW,SH,u,vv,a);f d=(u+.35f*vv)/1600.f,fr=mx(-.15f,1.15f,q.m),k=ss(-.07,.07,d-fr);for(int i=0;i<4;i++)o[i]=mx(o[i],a[i],k);f g=(d-fr)/.05f;o[4]=expf(-g*g)*sinf(3.14159f*q.m);}};
  #pragma omp parallel for schedule(dynamic,16)
  for(int j=0;j<H;j++)for(int i=0;i<W;i++){f X=(i+.5f)*B,YY=(j+.5f)*B,x=X/TW,y=YY/TH;V C{0,0,0};f E=0;
   if(sA){f t=foto?20.f:T;f qx=cx+(x-cx)/zk,qy=cy+(y-cy)/zk;f m2[4],m1[4];orn<4>(h2.data(),w,h,qx*w,qy*h,m2);f de=m2[0]/255;
    qx+=px*(de-.45f);qy+=py*(de-.45f)+nef*m2[3]/255;f sc=m2[1]/255;if(sc>.01f){qx+=sc*.0022f*(gu(qx*14+t*.5f,qy*9-t*.3f)-.5f);qy+=sc*.0014f*(gu(qx*11-t*.4f,qy*12+5)-.5f);}
    orn<4>(h1.data(),w,h,qx*w,qy*h,m1);V b=res(Ci,qx,qy);f A=m1[0]/255,D=m1[1]/255,G=m1[2]/255,ag=m1[3]/255;f kis=m2[2]/255;
    // agiz: akisla sekil degisimi
    V ba=b;bool gozde=G>.003f,agz=ag>.003f&&gul>0;
    if(agz){int ii=cl(qx*w,0,w-1),jj=cl(qy*h,0,h-1);f fx=Ak[(jj*w+ii)*2]/w,fy=Ak[(jj*w+ii)*2+1]/h;f g=gul*.9f;V a1=res(Ac,qx-fx*g,qy-fy*g),a2=res(Ka,qx+fx*(1-g),qy+fy*(1-g));V a=mx(a1,a2,g);ba=mx(b,a,ag*ss(0,.15,gul));}
    if(gozde&&e>.002f){int k=qx>.53f;f u=(qx-gz[k][0])/gz[k][2],vv=(qy-gz[k][1])/gz[k][3];f uu=(2*u-1)*(2*u-1),la=.71f-.22f*uu,ac_=min(la,.20f+.50f*uu),ln=mx(ac_,la,e);f sh=(la-ln)*gz[k][3];V ks=res(Ka,qx,qy+sh);f gr=ss(0,.14,e),so=ss(.80,1,e);
     f wK=(1-ss(ln-.015f,ln+.02f,vv))*gr*ss(1.02f,.80f,fabsf(2*u-1));f wL=(1-ss(ln+.10f,ln+.24f,vv))*(1-wK)*gr*ss(1.0f,.75f,fabsf(2*u-1));V lo=ba*(1-.16f*wL);V mn{min(lo.x,ks.x*1.02f),min(lo.y,ks.y*1.02f),min(lo.z,ks.z*1.02f)};
     ba=mx(ba,mx(lo,mn,wL),G);ba=mx(ba,ks,G*wK);if(so>0)ba=mx(ba,res(Ka,qx,qy),G*so);}
    C=ba;
    if(t>TM0){ // maske yukaridan suzulur, once alin sonra cene oturur
     f p1=eo((t-TM0)/2.15f);f ge=1-p1;f yy2=cl((qy-.15f)/.5f);f L=cl(1.45f*ge-.30f*(1-yy2)*(1-ge));L=ge<=0?0:L;f oy=-.74f*ge*ge-.03f*L,ox=.035f*sinf(t*2.1f)*ge,sc2=1+.20f*L;
     f f1=qy*15+t*3.1f,f2=qx*13-t*2.6f+qy*5;f sx=.505f+(qx-.505f-ox)/sc2+L*.016f*sinf(f1),sy=.40f+(qy-.40f-oy)/sc2+L*.013f*sinf(f2);
     if(L>0){f g4[4];f d=L*.055f;orn<4>(h4.data(),w,h,cl(sx-d*.7f,0,1)*w,cl(sy-d,0,1)*h,g4);f lv=cl(L*2.2f,0,1)*3;int a=min(2,(int)lv);f gg=mx(g4[a],g4[a+1],lv-a)/255;f iy=ss(-.02,.06,sy-d)*ss(-.4,.0,sy);C=C*(1-gg*iy*mx(.26f,.17f,L)*kis*ss(0,.03,L));}
     f ms[4];if(sx>0&&sx<1&&sy>0.01f&&sy<1){orn<4>(h1.data(),w,h,sx*w,sy*h,ms);f A2=ms[0]/255;if(A2>.002f){
      V o=res(Ac,sx,sy);f n[2];orn<2>(h3.data(),w,h,sx*w,sy*h,n);f nx=(n[0]-128)/90,ny=(n[1]-128)/90;f lx=cosf(t*.8f),ly=sinf(t*.8f);
      f hv=ss(0,.35,L);f dok=fb(sx*260,sy*420,2);V ku=V{243,238,234}*(.95f+.07f*dok+.05f*(nx*lx+ny*ly));
      f eg=cosf(f1)*.55f+cosf(f2)*.6f;ku=ku*(1+hv*(.085f*eg-.05f*ss(.5,1,-eg)));o=mx(o*(1+.10f*(nx*lx+ny*ly)),ku,hv*.94f);
      f bn=(sx*.55f+sy-mx(.15f,1.25f,eio((t-7.1f)/2.3f)))/.085f;f sw=expf(-bn*bn);f ax=fb(sx*9+t*.1f,sy*9,3)-.5f,ay=fb(sx*9,sy*9-t*.12f+9,3)-.5f;f nn=gu(sx*150+ax*26,sy*130+ay*26+t*1.2f);f sp=powf(nn,7)*(.25f+1.6f*sw)*cl(.6f+ny*1.2f+nx*.6f,0,1.6f)*(1-hv);
      o=o+V{255,250,244}*(.42f*sp+.065f*sw);f al=A2*mx(1,.95f,hv);E+=al*(.16f*sp*sw);C=mx(C,o,al);}}}
    // pencere dal golgesi + isik huzmesi
    {f s=.030f*sinf(t*.9f),dd[2];orn<2>(Da.data(),1400,1400,(x*.95f+.05f+s*(1-x))*1400,(y*1.15f+.02f+s*.5f)*1400*1.0f,dd);f g=mx(dd[0],dd[1],.55f)/255*(y<.86f);C=C*(1-g*(.17f*(1-kis)+.035f*kis));
     f r=(y+.62f*x);f ra=fb(r*7-t*.05f,r*1.3f+t*.04f,3);f hz=ss(.42,.72,ra)*ss(.0,1,x)*(1-ss(.35,.95,y));C=C+V{255,236,206}*(.13f*hz*(.7f+.3f*isik)*(1-.5f*kis));}
    f ya=foto?1-ss(9.0,9.9,T):ss(.2,1.2,t)*(1-ss(4.5,5.3,t));f si=(sade?0:1)*ya*.62f*ss(.56,.67,y);C=mx(C,V{250,243,235},si);
    C=mx(C,V{250,246,241},beyaz);
   }else{ // ---- su ustunde kutular
    const f yw=1760;f su=ss(yw-5,yw+5,YY);V ten=mx(V{240,232,222},aks,.20f);
    auto duvar=[&](f X,f Yq)->V{f dx=(X-1080)/1500,dy=(Yq-1250)/1900;f g=expf(-(dx*dx+dy*dy)*1.6f);V c=mx(ten*.90f,mx(V{255,250,243},aks,.10f),g);f p0=fb(X*.006f,Yq*.006f,4),p1=fb((X+5)*.006f,(Yq+6)*.006f,4);c=c*(1+.55f*(p1-p0)+.03f*(p0-.5f));
     f s=.03f*sinf(t*.9f),dd[2];orn<2>(Da.data(),1400,1400,(X/TW*.9f+.1f+s)*1400,(Yq/TH*1.15f+.03f+s*.5f)*1400,dd);c=c*(1-.15f*mx(dd[0],dd[1],.5f)/255*(Yq<3200));
     f r=Yq/TH+.62f*X/TW;f ra=fb(r*7-t*.05f,r*1.3f+t*.04f,3);return c+V{255,238,212}*(.12f*ss(.42,.72,ra)*ss(.1,1,X/TW)*(1-ss(.3,.62,Yq/TH)));};
    f nx=0,ny=0,ha=0;if(su>0){f d=(YY-yw)/(TH-yw);f pz=1/(.10f+d);f ux=(X-1080)*pz*.0021f,uy=pz*2.3f;f a=fb(ux*2.2f+t*.16f,uy*5-t*.28f,3),a1=fb(ux*2.2f+.06f+t*.16f,uy*5-t*.28f,3),a2=fb(ux*2.2f+t*.16f,uy*5+.06f-t*.28f,3);nx=(a1-a)*9;ny=(a2-a)*9;
     for(auto&q:kt){f ge=q.dy>0?1:0;f t0=q.b==3||q.s>.8f?11.25f:18.5f+.2f*q.b;f dt=t-t0;if(dt>0&&dt<4){f ex=(X-q.x)/q.s,ey=(YY-q.y+20*q.s)/q.s*2.9f;f rr=sqrtf(ex*ex+ey*ey);f z=(rr-430-dt*620)/150;f dl=expf(-z*z*.35f)*expf(-dt*1.1f)*sinf(rr*.045f-dt*17);nx+=dl*.55f*ex/rr;ny+=dl*.55f*ey/rr;}(void)ge;}}
    if(su<1)C=duvar(X,YY);
    if(su>0){f d=(YY-yw)/(TH-yw);f am=14+70*d;V r=duvar(X+nx*am,2*yw-YY-ny*am*1.4f);V de=mx(aks*.80f,V{225,220,214},.35f);f fr=mx(.86f,.60f,d);V s=mx(de,r,fr);f sp=powf(cl(.5f+ny*.55f+nx*.35f),9);s=s+V{255,252,246}*(.55f*sp);E+=.20f*sp;C=mx(C,s,su);}
    for(auto&q:kt){f s=q.s;f u=(X-q.x)/s+558,vv=(YY-q.y)/s+1404;
     if(u>-500&&u<1600){f bu=bot(cl(u,alt[0],alt[4]));f ust=1-q.dy/1420;
      if(vv>bu-60&&su>0){ // zemin: yumusak golge + temas koyulugu + yansima
       f ou=max(0.f,max(alt[0]-u,u-alt[4]));f dv=vv-bu;if(dv>-60){f uz=max(0.f,dv);f ge=.30f*ust*expf(-uz/300)*expf(-ou*ou/(2*powf(40+uz*.5f,2)));f ao=.42f*ust*expf(-uz/14)*expf(-ou/18);if(dv<0){ge*=ss(-60,0,dv);ao=0;}C=C*(1-ge*.55f)*(1-ao);}
       f ry=2*bu-vv-ny*(10+dv*.16f)-q.dy/1;f o[5];if(dv>0){kor(q,u+nx*(8+dv*.10f),ry,o);if(o[3]>0){f k=o[3]/255*.62f*expf(-dv/900);C=mx(C,mx(V{o[0],o[1],o[2]},aks,.14f),k);E+=o[4]*.1f*k;}}}
      f o[5];if(vv<=bu+2){kor(q,u,vv-q.dy,o);if(o[3]>0){f k=o[3]/255*(1-ss(bu-1.5f,bu+1.5f,vv));V kc{o[0],o[1],o[2]};kc=kc*mx(1.06f,1.0f,cl(vv/1400));f ww=expf(-(bu-vv)/26);kc=kc*(1-.20f*ww);f su2=expf(-powf((bu-vv-7)/5,2))*q.s;kc=kc+V{255,255,255}*(.22f*su2);kc=kc+V{255,250,240}*(.38f*o[4]);C=mx(C,kc,k);E+=(o[4]*.38f+.05f*su2)*k;}}}}
    C=mx(C,V{250,246,241},beyaz);}
   im[j*W+i]=C;em[j*W+i]=E;}
  // toz ve damla parcaciklari
  auto par=[&](f X,f Yq,f r,f a,V k,f em_){X/=B;Yq/=B;r/=B;int x0=max(0,(int)(X-r*1.3f)),x1=min(W-1,(int)(X+r*1.3f)+1),y0=max(0,(int)(Yq-r*1.3f)),y1=min(H-1,(int)(Yq+r*1.3f)+1);for(int j=y0;j<=y1;j++)for(int i=x0;i<=x1;i++){f d=hypotf(i-X,j-Yq)/r;f q=(1-ss(.55,1.15,d))*a;if(q>0){im[j*W+i]=mx(im[j*W+i],k,q);em[j*W+i]+=q*em_;}}};
  f pa=sade||(foto&&sA)?0:1-beyaz;for(int k=0;k<70;k++){f z=.4f+r1(k,1)*1.3f;f X=fmodf(r1(k,2)*2600+t*(14+20*r1(k,3))+60*sinf(t*.4f+k),2600)-200,Yq=fmodf(r1(k,4)*4200-t*(16+26*r1(k,5))+84000,4200)-180;f g=.5f+.5f*sinf(t*(.7f+r1(k,6))+k*2.1f);if(Yq>2500&&sB)continue;par(X,Yq,(3+9*z*z),pa*(.16f+.34f*g)/(1+z*z*.8f),{255,248,232},.5f);}
  if(sB)for(auto&q:kt){f t0=q.b==3||q.s>.8f?11.2f:18.5f+.2f*q.b;if(q.b==3&&t>17)continue;for(int k=0;k<40;k++){f dt=t-t0-.5f*r1(k,21,(int)q.x);if(dt<0||dt>1.25f)continue;f vx=(r1(k,22,(int)q.x)-.5f)*1100*q.s,vy=-(500+900*r1(k,23,(int)q.x))*q.s;f X=q.x+(r1(k,24)-.5f)*960*q.s+vx*dt*.6f,Yq=q.y-10+vy*dt+1100*q.s*dt*dt;if(Yq>q.y+20)continue;f r=(4+9*r1(k,25))*(.5f+.6f*q.s);par(X,Yq,r,.5f,aks*1.0f,0);par(X-r*.3f,Yq-r*.3f,r*.42f,.95f,{255,255,255},.8f);}}
  // parlama (bloom)
  fill(bl.begin(),bl.end(),0);for(int j=0;j<H;j++)for(int i=0;i<W;i++)bl[(j*B/16)*bw+i*B/16]+=min(em[j*W+i],1.5f)*(B*B/256.f);
  for(int p=0;p<3;p++){for(int y=0;y<2;y++){for(int j=0;j<bh;j++)for(int i=0;i<bw;i++){f s=0;for(int k=-3;k<=3;k++){int a=y?i:cl(i+k,0,bw-1),b=y?cl(j+k,0,bh-1):j;s+=bl[b*bw+a];}b2[j*bw+i]=s/7;}bl.swap(b2);}}
  #pragma omp parallel for
  for(int j=0;j<H;j++)for(int i=0;i<W;i++){f X=cl((i+.5f)*B/16-.5f,0,bw-1.01f),Yq=cl((j+.5f)*B/16-.5f,0,bh-1.01f);int a=X,b=Yq;f u=X-a,q=Yq-b;f g=mx(mx(bl[b*bw+a],bl[b*bw+a+1],u),mx(bl[(b+1)*bw+a],bl[(b+1)*bw+a+1],u),q);V&C=im[j*W+i];f k=cl(g*1.5f,0,.6f);C=C+(V{262,252,236}-C)*k;f dx=(f)i/W-.5f,dy=(f)j/H-.5f;C=C*(1-.20f*(dx*dx+dy*dy)*(1-beyaz));}
  // yazilar
  for(auto&q:Y){if(sade||t<q.in||t>q.out+.6f)continue;f p=eo((t-q.in)/.85f),o=ss(0,.5,t-q.out);f al=ss(0,.55,t-q.in)*(1-o);f dy=(1-p)*46-o*26;int y0=max(0,(int)((q.y+dy)/B)),y1=min(H-1,(int)((q.y+dy+q.h)/B)+1),x0=max(0,q.x/B),x1=min(W-1,(q.x+q.w)/B+1);
   f sw=(t-q.in)/1.0f;
   for(int j=y0;j<=y1;j++)for(int i=x0;i<=x1;i++){f u=(i+.5f)*B-q.x,vv=(j+.5f)*B-q.y-dy;if(u<1||vv<1||u>q.w-1||vv>q.h-1)continue;f k;orn<1>(Yz.data()+q.of,q.w,q.h,u,vv,&k);if(k<=0)continue;k*=al/255;f pz=(u/q.w-sw*1.5f+.25f)/.2f;f g=expf(-pz*pz)*(1-cl(sw));V c=mx(q.c,V{206,160,92},g*.75f);im[j*W+i]=mx(im[j*W+i],c,k);}}
  #pragma omp parallel for
  for(int j=0;j<H;j++)for(int i=0;i<W;i++){V C=im[j*W+i];f n=(r1(i,j,fr)-.5f)*5.5f+(r1(i/2,j/2,fr+7)-.5f)*3.f;u8*o=&cik[(j*W+i)*3];o[0]=cl(C.x+n+.5f,0,255);o[1]=cl(C.y+n+.5f,0,255);o[2]=cl(C.z+n+.5f,0,255);}
  fwrite(cik.data(),1,cik.size(),stdout);}
}
