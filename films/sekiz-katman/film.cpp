// "Sekiz Katman" - EcoBe Hyaluronic Acid Boosting Ampoule, 25 sn, 9:16. Tamamı CPU'da ışın izleme.
// Su hattı kırılması fikri: cpp-3d-styles #330 "Waterline fragrance" (MIT, Copyright (c) petergpt/cpp-3d-styles). Kod bu film için yeniden yazıldı.
// film <tex> <W> <H> <ilk kare> <kare sayısı> [adım]  -> stdout: RGB24, zaman 60 fps
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <string>
#include <algorithm>
using std::min; using std::max; using std::vector;
typedef float F; const F PI = 3.14159265f, TAU = 6.2831853f;
struct V { F x=0,y=0,z=0; V(){} V(F a):x(a),y(a),z(a){} V(F a,F b,F c):x(a),y(b),z(c){} };
inline V operator+(V a,V b){return {a.x+b.x,a.y+b.y,a.z+b.z};} inline V operator-(V a,V b){return {a.x-b.x,a.y-b.y,a.z-b.z};}
inline V operator*(V a,V b){return {a.x*b.x,a.y*b.y,a.z*b.z};} inline V operator*(V a,F b){return {a.x*b,a.y*b,a.z*b};} inline V operator-(V a){return {-a.x,-a.y,-a.z};}
inline V& operator+=(V&a,V b){a=a+b;return a;} inline V& operator*=(V&a,V b){a=a*b;return a;}
inline F dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} inline V cross(V a,V b){return {a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
inline F len(V a){return sqrtf(dot(a,a));} inline V norm(V a){return a*(1/max(1e-9f,len(a)));}
inline F sat(F x){return x<0?0:x>1?1:x;} inline F ss(F a,F b,F x){x=sat((x-a)/(b-a));return x*x*(3-2*x);} inline F mixf(F a,F b,F t){return a+(b-a)*t;} inline V mix(V a,V b,F t){return a+(b-a)*t;}
inline F sq(F x){return x*x;} inline F p5(F x){F y=x*x;return y*y*x;} inline F fr(F x){return x-floorf(x);} inline F rnd(int i){return fr(sinf(i*127.1f+3.7f)*43758.5453f);}
inline V refl(V d,V n){return d-n*(2*dot(d,n));}
inline bool refr(V d,V n,F e,V&o){F c=-dot(d,n),k=1-e*e*(1-c*c);if(k<0)return false;o=norm(d*e+n*(e*c-sqrtf(k)));return true;}
inline F schl(F c,F f0){return f0+(1-f0)*p5(1-sat(c));}
struct Tex { int w=0,h=0; vector<V> a; void load(std::string f){FILE*p=fopen(f.c_str(),"rb");if(!p){perror(f.c_str());exit(1);}int s[2];if(fread(s,4,2,p)!=2)exit(1);w=s[0];h=s[1];vector<F>b(w*h*3);if(fread(b.data(),4,b.size(),p)!=b.size())exit(1);fclose(p);a.resize(w*h);for(int i=0;i<w*h;i++)a[i]={powf(b[3*i],2.2f),powf(b[3*i+1],2.2f),powf(b[3*i+2],2.2f)};}
  V at(F u,F v)const{F x=sat(u)*(w-1),y=sat(v)*(h-1);int i=min((int)x,w-2),j=min((int)y,h-2);x-=i;y-=j;const V*q=&a[j*w+i];return mix(mix(q[0],q[1],x),mix(q[w],q[w+1],x),y);} } TB,TI,TI2;
struct Grid { int n=0; F r=1; vector<F> a; void init(int N,F R){n=N;r=R;a.assign(N*N,0);} F at(F x,F z)const{x=(x/r*.5f+.5f)*(n-1);z=(z/r*.5f+.5f)*(n-1);if(x<0||z<0||x>=n-1||z>=n-1){F m=2*(n-1.001f);x=fabsf(x);x-=m*floorf(x/m);if(x>m*.5f)x=m-x;z=fabsf(z);z-=m*floorf(z/m);if(z>m*.5f)z=m-z;}int i=x,j=z;x-=i;z-=j;const F*q=&a[j*n+i];return mixf(mixf(q[0],q[1],x),mixf(q[n],q[n+1],x),z);} };

// ---------- stüdyo ----------
int SHOT; F T, S;                       // T film zamanı, S plan zamanı
F WARM=0, DEEP=0;
V env(V d){
  F y=d.y; V c=mix(V(.42f,.70f,.90f),V(.80f,.92f,.99f),ss(-.25f,.55f,y)); if(y<0)c=mix(c,V(.26f,.52f,.76f),ss(0,-.9f,y));
  V w=mix(V(.74f,.56f,.44f),V(.98f,.88f,.77f),ss(-.2f,.6f,y)); c=mix(c,w,WARM);
  V a=norm(V(-.62f,.62f,.48f)),X=norm(cross(V(0,1,0),a)),Y=cross(a,X); F k=dot(d,a); if(k>0){F u=dot(d,X)/k,v=dot(d,Y)/k; c+=V(1.9f,1.95f,2.f)*(ss(.46f,.36f,fabsf(u))*ss(.62f,.5f,fabsf(v)));}
  F h=sqrtf(d.x*d.x+d.z*d.z)+1e-6f,az=atan2f(d.x/h,d.z/h); c+=V(1.1f,1.2f,1.3f)*(ss(.13f,.08f,fabsf(az-1.25f))*ss(-.15f,.0f,y)*ss(.85f,.7f,y));
  c=mix(c,V(.10f,.27f,.45f),.55f*ss(.22f,.1f,fabsf(fabsf(az)-1.75f))*ss(.9f,.6f,fabsf(y)));
  return c;
}
V backdrop(V d){ F y=d.y; if(SHOT==3)y-=.12f; V c=mix(V(.27f,.57f,.83f),V(.60f,.82f,.95f),ss(-.32f,.42f,y)); F g=expf(-sq((d.x+.05f)/.30f)-sq((y-.03f)/.42f)); c=mix(c,V(.86f,.95f,1.f),.55f*g);
  c=mix(c,mix(V(.80f,.58f,.42f),V(.99f,.90f,.80f),ss(-.2f,.5f,y)),WARM); return c; }

// ---------- şişe (dönel SDF, birim = gövde yarıçapı = fotoğrafta 162 px) ----------
struct Pose { V o; F yaw=0,tilt=0; bool on=false; F lit=1; } B;
inline V rotz(V p,F a){F c=cosf(a),s=sinf(a);return {c*p.x-s*p.y,s*p.x+c*p.y,p.z};}
inline V toL(V p){return rotz(p-B.o,-B.tilt);}
inline F rbox(F r,F y,F R,F y0,F y1,F k){F dx=r-R+k,dy=fabsf(y-.5f*(y0+y1))-.5f*(y1-y0)+k;return min(max(dx,dy),0.f)+sqrtf(sq(max(dx,0.f))+sq(max(dy,0.f)))-k;}
inline F smin(F a,F b,F k){F h=max(k-fabsf(a-b),0.f)/k;return min(a,b)-h*h*k*.25f;}
F sdB(V p){ F r=sqrtf(p.x*p.x+p.z*p.z); F a=rbox(r,p.y,1,0,2.91f,.075f); F b=rbox(r,p.y,.60f,2.85f,3.86f,.035f);
  F q=max(3.7f,min(p.y,4.573f)); F c=sqrtf(r*r+sq(p.y-q))-.297f; c=smin(c,rbox(r,p.y,.40f,3.80f,3.90f,.03f),.16f); return min(a,min(b,c)); }
bool hitB(V o,V d,F&t,V&P,V&N){ // yerel
  F t0=0,t1=1e9; F a=d.x*d.x+d.z*d.z,b=o.x*d.x+o.z*d.z,c=o.x*o.x+o.z*o.z-1.03f*1.03f,k=b*b-a*c; if(k<0)return false; if(a>1e-8f){k=sqrtf(k);t0=(-b-k)/a;t1=(-b+k)/a;}else if(c>0)return false;
  if(fabsf(d.y)>1e-6f){F u=(-.02f-o.y)/d.y,v=(4.9f-o.y)/d.y;if(u>v)std::swap(u,v);t0=max(t0,u);t1=min(t1,v);}else if(o.y<-.02f||o.y>4.9f)return false;
  t0=max(t0,.0005f); if(t0>t1)return false; t=t0; for(int i=0;i<70&&t<t1;i++){P=o+d*t;F s=sdB(P);if(s<.0008f){ const F e=.0012f; N=norm(V(sdB(P+V(e,0,0))-sdB(P-V(e,0,0)),sdB(P+V(0,e,0))-sdB(P-V(0,e,0)),sdB(P+V(0,0,e))-sdB(P-V(0,0,e)))); return true;} t+=max(s,.0006f);} return false; }
V shadeB(V P,V N,V d,F px){ // P,N,d yerel (yaw hariç). Etiket fotoğrafın kendisi
  V r=refl(d,N); F c=-dot(d,N); F y=P.y;
  if(y<2.90f&&N.y<.75f&&N.y>-.75f){
    V vh=norm(V(-d.x,0,-d.z)),rt=V(vh.z,0,-vh.x),nh=norm(V(P.x,0,P.z)); F nx=dot(nh,rt)*.985f; F v=(893-y*162-418)/480; V col=TB.at((499.5f+162*nx-334)/332,v);
    F cy=cosf(B.yaw),sy=sinf(B.yaw); F lx=cy*nh.x-sy*nh.z,lz=sy*nh.x+cy*nh.z; if(lz>0){F u=(499.5f+162*lx-334)/332; col*=px>.0045f?TI2.at(u,v):TI.at(u,v);}
    F clear=max(ss(.38f,.30f,y),ss(2.62f,2.70f,y)); F f=schl(c,.04f); V e=env(r); col=col*(1-.55f*f)+e*(f*.55f+clear*.06f); col=mix(col,col*mix(V(1),e,.35f),clear*.6f); return col*(B.lit*.93f); }
  if(y<2.93f&&N.y>.0f){ // cam omuz
    F rr=sqrtf(P.x*P.x+P.z*P.z); V q; refr(d,N,1/1.5f,q); V g=mix(V(.70f,.85f,.94f),V(.93f,.97f,1.f),ss(.55f,.95f,rr)); g=g*(.72f+.28f*ss(.60f,.74f,rr)); g+=V(.16f)*(sinf(rr*38)*.5f+.5f)*ss(.8f,1.f,rr); F f=schl(c,.05f); return mix(g*.92f,env(r),f*.8f+.12f)*B.lit; }
  if(y<.2f)return V(.62f,.80f,.92f)*B.lit;
  // beyaz kapak ve lastik
  V L=norm(V(-.62f,.62f,.58f)); F w=ss(-.55f,1.f,dot(N,L)); V alb(.90f,.915f,.93f); V a=mix(V(.50f,.62f,.73f),V(.86f,.91f,.95f),N.y*.5f+.5f); F ao=.62f+.38f*ss(0,.28f,y-2.91f); if(y>3.8f)ao*=.66f+.34f*ss(.297f,.62f,sqrtf(P.x*P.x+P.z*P.z)+(y-3.86f)*.9f+ (N.y<.5f?.18f:0));
  V col=alb*(a*.52f+V(.62f,.61f,.59f)*w)*ao; F rib=y<3.84f?0:0; (void)rib; col+=env(r)*(schl(c,.04f)*.42f); return col*B.lit; }

// ---------- küreler ----------
struct Sp { V c; F r; F sy=1; }; vector<Sp> SP; V SPc; F SPr=0;
void bound(){ SPc=V(0); if(SP.empty())return; for(auto&s:SP)SPc+=s.c*(1.f/SP.size()); SPr=0; for(auto&s:SP)SPr=max(SPr,len(s.c-SPc)+s.r*max(1.f,s.sy)); }
int hitS(V o,V d,F&t,V&N){ if(SP.empty())return -1; V q=o-SPc; F b=dot(q,d); if(b*b-dot(q,q)+SPr*SPr<0)return -1; int h=-1; for(int i=0;i<(int)SP.size();i++){const Sp&s=SP[i]; V k=o-s.c,e=d; if(s.sy!=1){k.y/=s.sy;e.y/=s.sy;} F A=dot(e,e),b=dot(k,e),c=dot(k,k)-s.r*s.r,D=b*b-A*c; if(D<0)continue; F u=(-b-sqrtf(D))/A; if(u>.001f&&u<t){t=u;h=i;N=k+e*u;if(s.sy!=1)N.y/=s.sy;}} if(h>=0)N=norm(N); return h; }

// ---------- yükseklik alanları ----------
Grid G,CR,FN; F HM=1,FARY=0;
inline F hyd(F r,F n); inline F hy(F x,F z){ if(SHOT==0&&(fabsf(x)>8.9f||fabsf(z)>8.9f))return mixf(CR.at(x,z),.2f,hyd(sqrtf(x*x+z*z),FN.at(x,z))); return G.at(x,z); }
bool hitG(V o,V d,F tmax,F&t,V&P,V&N,F R){ t=0; if(o.y>HM){if(d.y>=0)return false; t=(HM-o.y)/d.y;} F pt=t; for(int i=0;i<150&&t<tmax;i++){ P=o+d*t; if(P.y>HM+.01f&&d.y>0)return false; F h=P.y-hy(P.x,P.z); if(h<.0006f*t){ F a=pt,b=t; for(int k=0;k<7;k++){F m=.5f*(a+b);V q=o+d*m;if(q.y<hy(q.x,q.z))b=m;else a=m;} t=b;P=o+d*t; F e=max(2.2f*R/G.n,.0011f*t); N=norm(V(hy(P.x-e,P.z)-hy(P.x+e,P.z),2*e,hy(P.x,P.z-e)-hy(P.x,P.z+e))); return true;} pt=t; t+=max(.012f+.0015f*t,h*.42f);} return false; }

// ---------- fraktal ağaçlar: her karede özyinelemeyle çizilen, alfa maskeli levhalar (mip = bulanıklık) ----------
struct C4 { F r=0,g=0,b=0,a=0; }; const int TN=1024,TM=8; const F TW=2.6f;
struct Tree { F x,z,y,s; int seed; vector<C4> m[TM]; int k=0;
  void dab(F ax,F ay,F bx,F by,F ra,F rb,V c,F sq2=1){ F S=TN/TW; ax=(ax+TW*.5f)*S;bx=(bx+TW*.5f)*S;ay*=S;by*=S;ra*=S;rb*=S; F R=max(ra,rb)+1.5f; int x0=max(0,(int)(min(ax,bx)-R)),x1=min(TN-1,(int)(max(ax,bx)+R)),y0=max(0,(int)(min(ay,by)-R)),y1=min(TN-1,(int)(max(ay,by)+R)); F dx=bx-ax,dy=by-ay,L=dx*dx+dy*dy+1e-6f;
    for(int j=y0;j<=y1;j++)for(int i=x0;i<=x1;i++){ F t=sat(((i-ax)*dx+(j-ay)*dy)/L),ex=i-ax-dx*t,ey=j-ay-dy*t,rr=mixf(ra,rb,t); if(sq2<1){F l=sqrtf(L);rr*=4*t*(1-t)*.5f+.02f;(void)l;} F D=sqrtf(ex*ex+ey*ey),a=sat(rr-D+.5f); if(a<=0)continue; F side=sat(.5f-.5f*(ex*.8f-ey*.5f)/max(rr,.5f)); F l=.55f+.75f*side; C4&q=m[0][j*TN+i]; q.r=q.r*(1-a)+c.x*l*a;q.g=q.g*(1-a)+c.y*l*a;q.b=q.b*(1-a)+c.z*l*a;q.a=q.a*(1-a)+a; } }
  struct Lf{F x,y,a,s;V c;}; vector<Lf> lf;
  void br(F x,F y,F an,F l,F w,int d,F g,F lg,V bark){ int id=k++; F gg=sat(g*10.5f-d); if(gg<=0)return; an+=(.006f*d)*sinf(T*1.5f+seed+d*.6f+x*2); F ll=l*gg,bx=x+sinf(an)*ll,by=y+cosf(an)*ll; dab(x,y,bx,by,w,w*.74f,bark); if(d>=5&&lg>0)for(int i=0;i<3;i++){F q=rnd(id*5+i+seed*31),z=ss(q*.6f,q*.6f+.4f,lg);if(z>0){F e=rnd(id+i*77+seed);V c=mix(V(.16f,.40f,.09f),V(.46f,.68f,.20f),e);c=c*(.42f+.85f*ss(1.05f,1.95f,y+.25f*(rnd(id+9)-.5f))); if(e>.94f)c=V(.95f,.80f,.80f);lf.push_back({mixf(x,bx,q),mixf(y,by,q),an+(e-.5f)*3.6f,z*(.055f+.035f*e),c});}}
    if(d<9){ int n=d<2||rnd(id+seed*3)>.72f?3:2; for(int i=0;i<n;i++){ F e=rnd(id*3+i*11+seed); F s2=n==2?(i?1:-1):i-1; br(bx,by,an*.93f+s2*(.30f+.26f*e)+(e-.5f)*.22f,l*(.70f+.17f*rnd(id*7+i+seed)),w*(n==3?.62f:.68f),d+1,g,lg,bark); } } }
  void draw(F g,F lg,V bark){ if(!m[0].size())for(int i=0,n=TN;i<TM;i++,n/=2)m[i].resize(n*n); std::fill(m[0].begin(),m[0].end(),C4()); k=0;lf.clear(); br(0,0,.05f*((seed%3)-1),.42f,.047f,0,g,lg,bark); for(auto&q:lf)dab(q.x,q.y,q.x+sinf(q.a)*q.s*1.5f,q.y+cosf(q.a)*q.s*1.5f,q.s*1.05f,q.s*1.05f,q.c,.5f);
    for(int i=1,n=TN/2;i<TM;i++,n/=2)for(int y=0;y<n;y++)for(int x=0;x<n;x++){const C4*q=&m[i-1][2*y*2*n+2*x];const C4&a=q[0],&b=q[1],&c=q[2*n],&d=q[2*n+1];m[i][y*n+x]={(a.r+b.r+c.r+d.r)*.25f,(a.g+b.g+c.g+d.g)*.25f,(a.b+b.b+c.b+d.b)*.25f,(a.a+b.a+c.a+d.a)*.25f};} }
  C4 lv(int l,F u,F v)const{ int n=TN>>l; F X=u*n-.5f,Y=v*n-.5f; int i=floorf(X),j=floorf(Y); X-=i;Y-=j; auto g=[&](int a,int b)->C4{return a<0||b<0||a>=n||b>=n?C4():m[l][b*n+a];}; C4 a=g(i,j),b=g(i+1,j),c=g(i,j+1),d=g(i+1,j+1); F w0=(1-X)*(1-Y),w1=X*(1-Y),w2=(1-X)*Y,w3=X*Y; return {a.r*w0+b.r*w1+c.r*w2+d.r*w3,a.g*w0+b.g*w1+c.g*w2+d.g*w3,a.b*w0+b.b*w1+c.b*w2+d.b*w3,a.a*w0+b.a*w1+c.a*w2+d.a*w3}; }
  C4 at(V p,F lod)const{ F u=(p.x-x)/(TW*s)+.5f,v=(p.y-y)/(TW*s); if(u<-.08f||u>1.08f||v<-.08f||v>1.08f)return C4(); lod=min(max(lod,0.f),TM-1.01f); int l=lod; F f=lod-l; C4 a=lv(l,u,v),b=lv(l+1,u,v); return {mixf(a.r,b.r,f),mixf(a.g,b.g,f),mixf(a.b,b.b,f),mixf(a.a,b.a,f)}; }
  F tex()const{return TW*s/TN;} };
vector<Tree> TR; F TFOG=.05f,TDOF=0;            // uzaktan yakına sıralı
V over(V o,V d,F tmax,V bg,F blur=0){ if(fabsf(d.z)<1e-5f)return bg; for(auto&t:TR){ F q=(t.z-o.z)/d.z; if(q<=.01f||q>=tmax)continue; V p=o+d*q; C4 c=t.at(p,TDOF+blur+log2f(max(1.f,q*.0007f/t.tex()))); if(c.a<=0)continue; F fg=1-expf(-max(0.f,q-5)*TFOG); V b=backdrop(V(d.x,max(d.y,-.02f),d.z)); bg=bg*(1-c.a)+mix(V(c.r,c.g,c.b),b*c.a,fg); } return bg; }
// PCSS mantığı: engelin uzaklığı arttıkça yarı gölge genişler (mip seçimi)
F treeSh(V P,V L){ F s=1; for(auto&t:TR){ F q=(t.z-P.z)/L.z; if(q<=0)continue; s*=1-.85f*t.at(P+L*q,log2f(max(1.f,(.004f+q*.030f)/t.tex()))).a; } return s; }
// akış haritası: yön alanı boyunca kayan iki evreli doku
Grid FL; void setFL(){ if(FL.n)return; FL.init(512,1); for(int j=0;j<512;j++)for(int i=0;i<512;i++){ F x=i/511.f*TAU,z=j/511.f*TAU,h=0,a=1; for(int k=0;k<5;k++){ int p=2+k*3+(int)(3*rnd(k)),q=3+k*2+(int)(4*rnd(k+9)); h+=a*sinf(p*x+1.6f*sinf(q*z+k)+k)*cosf(q*z+1.3f*sinf(p*x*1+2*k)); a*=.62f; } FL.a[j*512+i]=h; } }
inline F fl0(F x,F z){ x*=.5f;z*=.5f; return FL.at((x-floorf(x))*2-1,(z-floorf(z))*2-1); }
inline F flowH(F x,F z,F fx,F fz,F sp){ F a=fr(T*sp),b=fr(a+.5f),w=fabsf(1-2*a); return mixf(fl0(x-fx*a,z-fz*a),fl0(x-fx*b+.37f,z-fz*b+.61f),w); }
V flowN(V P,F sc,F fx,F fz,F sp,F amp){ F x=P.x*sc,z=P.z*sc,e=.012f,h=flowH(x,z,fx,fz,sp); return V(-(flowH(x+e,z,fx,fz,sp)-h)/e*amp,0,-(flowH(x,z+e,fx,fz,sp)-h)/e*amp); }
inline F gobo(V p,V L){ V X=norm(cross(L,V(0,1,0))),Y=cross(X,L); F u=dot(p,X),v=dot(p,Y); F g=.5f+.25f*sinf(u*2.3f+.25f*T+1.3f*sinf(v*1.1f))+.25f*sinf(u*4.9f-.2f*T+v*1.7f); return ss(.42f,.85f,g); }
struct Pt{V p;F r;V c;}; vector<Pt> PT;       // parçacıklar: kareye ışıklı bokeh olarak basılır

// ================= A: kuruyan yüzey =================
Grid AO; const V SUN=norm(V(-.70f,.42f,-.38f));
F hydF=0,dropY=99,dropR=.50f,dropS=1; V dropC;
inline F hyd(F r,F n){ return ss(hydF,hydF-.85f,r+.5f*n); }
void setA(){
  if(!CR.n){ CR.init(1800,9); FN.init(1800,9); for(int j=0;j<1800;j++)for(int i=0;i<1800;i++){ F x=(i/1799.f*2-1)*9,z=(j/1799.f*2-1)*9; F wx=x+.13f*sinf(3.1f*z+1)+.06f*sinf(7.3f*z+2*x),wz=z+.13f*sinf(2.7f*x)+.05f*sinf(8.1f*x-z);
      auto vor=[&](F sx,F sz,F sc,int sd,F&id){ sx*=sc;sz*=sc; int cx=floorf(sx),cz=floorf(sz); F a=9,b=9; F bx=0,bz=0,ox=0,oz=0; for(int q=-1;q<=1;q++)for(int p=-1;p<=1;p++){int h=(cx+p)*157+(cz+q)*911+sd;F px=cx+p+.12f+.76f*rnd(h),pz=cz+q+.12f+.76f*rnd(h+5000);F D=sq(px-sx)+sq(pz-sz);if(D<a){b=a;ox=bx;oz=bz;a=D;bx=px;bz=pz;id=rnd(h+77);}else if(D<b){b=D;ox=px;oz=pz;}} return (b-a)/(2*sqrtf(sq(ox-bx)+sq(oz-bz))+1e-5f)/sc; };
      F id,i2; F e=vor(wx,wz,1.15f,0,id),e2=vor(wx+4,wz-3,3.6f,333,i2); F f=.012f*sinf(9*x+3*sinf(5*z))*sinf(8*z+2*x)+.006f*sinf(31*x+4*z)*sinf(27*z)+.010f*(rnd(i*7+j*1801)-.5f)*.35f;
      F h=.20f*ss(.0f,.085f,e)+.045f*ss(.35f,.06f,e)*ss(.0f,.09f,e)+.05f*id+.030f*ss(0,.03f,e2)-.030f; CR.a[j*1800+i]=h+f; FN.a[j*1800+i]=sinf(1.7f*x+2*sinf(1.3f*z))*sinf(1.9f*z+x)*.6f+.4f*sinf(5*x)*sinf(4.4f*z); }
    G.init(1800,9);
    AO.init(900,9); const int st[6]={1,2,4,8,14,22}; for(int j=0;j<900;j++)for(int i=0;i<900;i++){ F h=CR.a[2*j*1800+2*i],s=0; for(int k=0;k<8;k++){ F cx=cosf(TAU*k/8),cz=sinf(TAU*k/8),m=0; for(int q:st){int x=min(1799,max(0,(int)(2*i+cx*q))),z=min(1799,max(0,(int)(2*j+cz*q)));m=max(m,(CR.a[z*1800+x]-h)/(q*.01f));} s+=m*m/(1+m*m); } AO.a[j*900+i]=1-s/8; } // GTAO: ufuk açısı
    TR.resize(4); TR[0]={-1.35f,-9.5f,.1f,1.22f,5};TR[1]={2.05f,-8.2f,.1f,1.38f,11};TR[2]={-2.75f,-4.6f,.12f,1.42f,2};TR[3]={2.75f,-3.4f,.12f,1.12f,7}; }
  F ti=2.75f; F u=S-ti; hydF=u<0?-1:.4f+4.9f*powf(u,.72f); HM=.36f; F hh=0;
  for(int j=0;j<1800;j++)for(int i=0;i<1800;i++){ F x=(i/1799.f*2-1)*9,z=(j/1799.f*2-1)*9,r=sqrtf(x*x+z*z); int k=j*1800+i; F w=hyd(r,FN.a[k]); F s=.20f+.012f*FN.a[k]; if(u>0){ s+=.085f*expf(-1.1f*u-.16f*r)*sinf(7.5f*r-15*u)*ss(6*u+.4f,6*u-.8f,r)*ss(0,.12f,u); F c=.52f*expf(-sq((r-.35f-1.5f*u)/(.085f+.12f*u)))*ss(0,.07f,u)*ss(.62f,.16f,u); s+=c*(1+.33f*sinf(9*atan2f(z,x))); }
    G.a[k]=mixf(CR.a[k],s,w); hh=max(hh,G.a[k]); } HM=hh+.01f;
  SP.clear(); F y=7.2f-(S<.25f?0:1)*6.65f*powf(sat((S-.25f)/(ti-.25f)),1.55f); if(u<0){ dropS=1+.07f*sinf(S*9); SP.push_back({V(0,y,0),dropR,dropS}); } else if(u<1.2f) for(int i=0;i<34;i++){ F a=TAU*rnd(i),v=.7f+1.5f*rnd(i+50),w=2.0f+2.4f*rnd(i+90); V p(cosf(a)*(.3f+v*u),.35f+w*u-4.2f*u*u,sinf(a)*(.3f+v*u)); F rr=(.03f+.07f*sq(rnd(i+9)))*ss(1.2f,.8f,u); if(p.y>.2f)SP.push_back({p,rr,1}); }
  bound(); WARM=.95f*ss(3.0f,4.9f,S)*-1+.95f; B.on=false; TFOG=.055f;TDOF=0;
  for(int i=0;i<4;i++)TR[i].draw(1,ss(3.3f+.12f*(3-i),4.9f+.12f*(3-i),S),V(.150f,.085f,.055f));
  PT.clear(); F k=ss(2.4f,5.9f,S); for(int i=0;i<230;i++){ F z=5.2f-10*rnd(i+3); F dr=.35f+.5f*rnd(i+70); V p((rnd(i)*2-1)*(5.5f-z)*.45f+.10f*sinf(S*dr*2+i)+.12f*S,.1f+3.6f*fr(rnd(i+40)+S*.03f*dr),z); F tw=.55f+.45f*sinf(S*(1+3*rnd(i+5))+i); PT.push_back({p,.006f+.016f*sq(rnd(i+8)),mix(V(1.f,.78f,.50f),V(.75f,.95f,1.1f),k)*(.55f*tw)}); }
  if(S>2.78f&&S<4.2f)for(int i=0;i<150;i++){ F u=S-2.75f,a=TAU*rnd(i+200),v=.5f+2.2f*rnd(i+350),w=1.5f+3.4f*rnd(i+290); V p(cosf(a)*(.35f+v*u),.35f+w*u-4.2f*u*u,sinf(a)*(.35f+v*u)); if(p.y>.22f)PT.push_back({p,.007f+.010f*rnd(i),V(.8f,1.f,1.15f)*.9f}); } }
V dropShade(V d,V N,V P,V(*tr)(V,V,int),int dep,F tint);
V colA(V o,V d,int dep){
  F tm=60,t; V P,N; V n; F ts=tm; int s=hitS(o,d,ts,n); bool g=hitG(o,d,min(ts,40.f),t,P,N,9);
  if(!g){ if(s>=0)return dropShade(d,n,o+d*ts,colA,dep,1.f); return over(o,d,1e9,backdrop(d)); }
  F r=sqrtf(P.x*P.x+P.z*P.z); F fn=FN.at(P.x,P.z); F w=hyd(r,fn); F raw=CR.at(P.x,P.z);
  V L=SUN; F sh=1; if(w>.02f){ F q=1/(.6f+r); N=norm(N+flowN(P,.42f,P.x*q*1.1f-P.z*q*.5f,P.z*q*1.1f+P.x*q*.5f,.42f,.017f*w)); } for(F k=.03f;k<1.1f;k*=1.35f){V q=P+L*k;F q1=(q.y-hy(q.x,q.z))/k;sh=min(sh,.5f+q1*7);} sh=ss(0,1,sh); if(dep==0)sh*=treeSh(P,L);
  F ao=ss(-.02f,.21f,raw); V dry=mix(V(.17f,.085f,.055f),mix(V(.70f,.47f,.33f),V(.80f,.60f,.45f),fr(raw*13)),ao)*(.90f+.1f*fn);
  V wet=mix(mix(V(.60f,.42f,.33f),V(.20f,.50f,.70f),ss(0,1.3f,S-2.75f)*.55f+.35f),V(.42f,.68f,.80f),.25f+.25f*fn); V a=mix(dry,wet,w); F df=sat(dot(N,L)); V amb=mix(V(.42f,.36f,.33f),V(.62f,.74f,.84f),max(w,1-WARM));
  V c=a*(amb*(.55f+.45f*N.y)*mixf((.45f+.55f*ao)*AO.at(P.x,P.z),1,w)+V(1.25f,1.12f,.98f)*(df*sh*(1-.55f*w))); if(s<0){ F q=0; (void)q; }
  if(SP.size()==1){ V k=SP[0].c-P; F y=k.y; F sd=expf(-sq(len(V(k.x,0,k.z))/(.30f+.13f*y)))*.55f/(1+.35f*y); c*=V(1-sd,1-sd*.8f,1-sd*.65f); }
  F edge=w*(1-w)*4; F f=schl(-dot(d,N),.06f)*w; V rf=refl(d,N); V e=env(rf); if(w>.05f&&dep==0){rf.y=fabsf(rf.y);e=over(P,rf,1e9,e,1.2f);} c=mix(c,e,f*.95f)+e*(.03f*w); c+=V(.55f,.8f,1.f)*(edge*.10f);
  V H=norm(L-d); c+=V(1.6f,1.6f,1.55f)*(powf(sat(dot(H,N)),260)*w*1.4f+powf(sat(dot(H,N)),30)*.05f*(1-w))*sh;
  F fog=1-expf(-max(0.f,t-6)*.075f); c=mix(c,backdrop(V(d.x,max(d.y,-.02f),d.z)),fog);
  if(s>=0&&ts<t)return dropShade(d,n,o+d*ts,colA,dep,1.f); return over(o,d,t,c); }
V volA(V o,V d,V c){ F tm=16; if(d.y<-.01f)tm=min(tm,(.2f-o.y)/d.y); F a=0; for(int i=0;i<14;i++){F t=tm*(i+.5f)/14;V p=o+d*t;a+=gobo(p,SUN)*treeSh(p,SUN)*expf(-.32f*p.y);} a*=tm/14*.085f; F g=dot(d,SUN); F ph=.35f+1.5f*powf(sat(g*.5f+.5f),4); return c*(1-.35f*sat(a*ph))+mix(V(.72f,.90f,1.f),V(1.f,.80f,.55f),WARM)*(a*ph*1.25f); }

V dropShade(V d,V N,V P,V(*tr)(V,V,int),int dep,F tint){
  F f=schl(-dot(d,N),.03f); V e=env(refl(d,N)); V q; refr(d,N,1/1.333f,q); if(dep>0)return mix(env(q)*V(.72f,.9f,1.f),e,f);
  F l=0; for(auto&s:SP){V k=P-s.c; if(fabsf(len(V(k.x,k.y/s.sy,k.z))-s.r)<.02f*s.r+.002f){ V kk=k,qq=q; kk.y/=s.sy;qq.y/=s.sy; F A=dot(qq,qq); l=-2*dot(kk,qq)/A; V X=P+q*l; V n2=(X-s.c); n2.y/=s.sy*s.sy; n2=norm(n2); V o2; if(!refr(q,-n2,1.333f,o2))o2=refl(q,-n2); V b=tr(X+n2*.004f,o2,dep+1); b=b*mix(V(1),V(.45f,.78f,.98f),tint*min(1.f,.35f+l)); V c=mix(b,e,f*.92f); F rim=1-sat(-dot(d,N)); c=mix(c,c*V(.35f,.66f,.90f),.55f*ss(.45f,.95f,rim)*min(1.f,tint+.3f)); V hl=norm(V(-.55f,.66f,.50f)); c+=V(2.2f)*ss(.965f,.985f,dot(N,norm(hl-d))); c+=V(.5f,.75f,.9f)*(.55f*ss(.80f,1.f,dot(norm(V(k.x,k.y/s.sy,k.z)),norm(V(.55f,-.62f,.45f))))); return c; }} return e; }

// ================= B: sekiz katman =================
const int NL=8; F LY[NL],LA[NL]; F dY; vector<Sp> BUB;
F passT(int i){return .75f+i*.68f;}
void setB(){ WARM=0; for(int i=0;i<NL;i++){LY[i]=-1.55f*i;LA[i]=S-passT(i);} F u=(S-.75f)/.68f; dY=-1.55f*(u-.16f*sinf(TAU*u)/TAU*1.0f)+.0f; if(S>passT(7)+.0f)dY-=0; SP.clear(); SP.push_back({V(0,dY,0),.47f,1.0f+.10f*cosf(TAU*u)}); bound(); B.on=false; TR.clear(); PT.clear(); for(int i=0;i<260;i++){ F h=fr(rnd(i)+S*(.05f+.05f*rnd(i+4))),R=.55f+1.25f*rnd(i+30),a=TAU*rnd(i+60)+S*(1.6f-.6f*R)+h*3; V p(cosf(a)*R,dY-2.6f+5.0f*h,sinf(a)*R); F tw=.6f+.4f*sinf(S*5*rnd(i+2)+i); PT.push_back({p,.008f+.018f*sq(rnd(i+90)),V(.75f,1.25f,1.45f)*(1.5f*tw*ss(0,.12f,h)*ss(1,.85f,h))}); } }
V bgB(V o,V d){ F y=o.y+d.y*9; F k=ss(3,-15,y); V c=mix(V(.52f,.78f,.93f),V(.07f,.32f,.66f),k); F a=d.x/(fabsf(d.z)+.2f); F ray=0; for(int i=0;i<4;i++)ray+=sinf(a*(9+7*i)+.5f*sinf(T*.7f+i)+i*2+o.y*.12f)*.25f; c+=V(.55f,.75f,.85f)*(sq(max(0.f,ray))*.34f*(1-.4f*k)); c+=V(.5f,.6f,.65f)*(expf(-sq(d.x/.22f))*.20f);
  for(int L=0;L<2;L++){ F sc=9+L*8; F X=d.x/-d.z*sc,Y=(d.y/-d.z)*sc+o.y*(.55f+.25f*L)*-1*.9f+T*(-.35f); int i=floorf(X),j=floorf(Y); int h=i*71+j*313+L*999; if(rnd(h)<.42f){F cx=.25f+.5f*rnd(h+1),cy=.25f+.5f*rnd(h+2),r=.03f+.09f*sq(rnd(h+3)); F q=sqrtf(sq(X-i-cx)+sq(Y-j-cy))/r; c+=V(.8f,.95f,1.f)*(ss(1.15f,.95f,q)*(.05f+.35f*ss(.6f,1.f,q))*.55f);} } return c; }
V colB(V o,V d,int dep){
  F ts=1e9; V n; int s=dep?-1:hitS(o,d,ts,n); struct H{F t;int i,k;}; H h[26]; int m=0; const F R=1.95f,th=.15f;
  for(int i=0;i<NL;i++){ F yt=LY[i],yb=yt-th; if(fabsf(d.y)>1e-5f){ F a=(yt-o.y)/d.y,b=(yb-o.y)/d.y; if(a>.001f&&a<ts){V p=o+d*a;if(p.x*p.x+p.z*p.z<R*R)h[m++]={a,i,0};} if(b>.001f&&b<ts){V p=o+d*b;if(p.x*p.x+p.z*p.z<R*R)h[m++]={b,i,1};} }
    F A=d.x*d.x+d.z*d.z,b=o.x*d.x+o.z*d.z,c=o.x*o.x+o.z*o.z-R*R,D=b*b-A*c; if(D>0){D=sqrtf(D);for(int q=-1;q<=1;q+=2){F t=(-b+q*D)/A;F y=o.y+d.y*t;if(t>.001f&&t<ts&&y<yt&&y>yb&&m<25)h[m++]={t,i,2};}} if(m>22)break; }
  std::sort(h,h+m,[](const H&a,const H&b){return a.t<b.t;}); V col(0),tr(1); V dd=d;
  for(int q=0;q<m;q++){ int i=h[q].i; V P=o+d*h[q].t; F r=sqrtf(P.x*P.x+P.z*P.z); F age=LA[i]; F on=ss(-.05f,.35f,age);
    if(h[q].k==2){ V N(P.x/R,0,P.z/R); F v=(P.y-LY[i]+th)/th; F e=pow(fabsf(2*v-1),3.f); V x=refl(d,N); col+=tr*(env(norm(x+V(0,.5f*(v-.5f),0)))*(.10f+.22f*e)+V(.55f,.86f,1.f)*(.10f+.32f*on)*(.5f+.5f*e)); tr*=V(.66f,.80f,.88f); continue; }
    V N(0,1,0); F am=.05f*sinf(3.1f*P.x+T*1.3f+i)*.35f+.0f, bm=.05f*sinf(2.7f*P.z-T*1.1f+2*i)*.35f; F gl=0;
    if(age>-.1f){ F w=sinf(13*r-15*age)*expf(-1.5f*max(age,0.f))*ss(3.6f*age+.35f,3.6f*age-.2f,r)*.30f; am+=w*P.x/max(r,.05f); bm+=w*P.z/max(r,.05f); gl=expf(-sq((r-3.4f*max(age,0.f))/.20f))*expf(-1.2f*max(age,0.f)); }
    N=norm(V(-am,1,-bm)); if(d.y>0)N=-N; if(h[q].k==1)N=norm(V(N.x*.4f,N.y,N.z*.4f)); F f=schl(-dot(d,N),.045f); V e=env(refl(d,N)); F top=h[q].k==0; col+=tr*(e*(f*(top?1.05f:.5f)+.035f)+V(.60f,.90f,1.f)*(gl*.55f+on*.03f)*(top?1:.3f)); F rim=ss(R-.10f,R,r); col+=tr*V(.7f,.92f,1.f)*(rim*.30f);
    tr*=mix(V(.93f,.965f,.98f),V(.80f,.925f,.985f),on)*(1-f*.8f); dd=norm(dd+V(am,0,bm)*-.35f); }
  V b; if(s>=0){b=dropShade(d,n,o+d*ts,colB,dep,1.25f); F pl=0;for(int i=0;i<NL;i++)pl=max(pl,expf(-sq((LA[i]-.05f)/.16f)));b+=V(.35f,.85f,1.15f)*((.10f+.75f*pl)*powf(sat(-dot(d,n)),2.5f));} else b=bgB(o,dd); return col+tr*b; }

// ================= C: su hattı =================
F FZ=2.75f; bool gridOn=false;
void setC(){ WARM=0; F ti=.85f; F u=S-ti; F yb; F wl=1.62f; if(u<0)yb=4.6f-4.6f*powf(sat(S/ti),1.7f); else { F q=1-expf(-3.2f*u)*cosf(4.1f*u); yb=-wl*1.0f*q-.38f*expf(-2.2f*u)*sinf(4.1f*u)*1.2f; yb+=.05f*sinf(1.9f*u)*ss(.8f,2.f,u); }
  B.on=true;B.o=V(0,yb,0);B.tilt=.10f*(u<0?1:expf(-1.6f*u)*cosf(3.3f*u))+.02f*sinf(1.3f*S);B.yaw=mixf(-.42f,.10f,ss(0,3.2f,S))+.03f*sinf(S*1.1f);B.lit=1;
  if(G.n!=1100){G.init(1100,8);} F hh=0; for(int j=0;j<1100;j++)for(int i=0;i<1100;i++){ F x=(i/1099.f*2-1)*8,z=(j/1099.f*2-1)*8,r=sqrtf(x*x+z*z),a=atan2f(z,x); F h=.022f*sinf(1.7f*x+1.9f*S)+.018f*sinf(2.3f*z-1.6f*S+x)+.010f*sinf(5.1f*x-2.4f*z+3*S);
     if(u>0){ F rc=1.08f+1.05f*(1-expf(-1.5f*u)); F lob=1+.20f*sinf(7*a+1)+.17f*sinf(12*a+2*u)+.09f*sinf(23*a+1)+.05f*sinf(41*a); h+=1.05f*expf(-powf(fabsf(r-rc-.16f*lob)/(.13f+.22f*u),1.7f))*ss(0,.16f,u)*ss(.95f,.22f,u)*lob; h+=.21f*expf(-.85f*u-.14f*r)*sinf(4.6f*r-9.5f*u)*ss(4.4f*u+1.2f,4.4f*u-.6f,r)*ss(0,.2f,u); }
     G.a[j*1100+i]=h; hh=max(hh,h);} HM=hh+.01f;
  SP.clear(); if(u>0&&u<1.7f)for(int i=0;i<70;i++){ F a=TAU*fr(i*.618034f),v=.35f+1.5f*rnd(i+15),w=2.6f+3.6f*rnd(i*67); V p(cosf(a)*(1.12f+v*u),.25f+w*u-4.6f*u*u,sinf(a)*(1.12f+v*u)); F rr=(.022f+.085f*sq(rnd(i+97)))*ss(0,.1f,u); if(p.y>0.f&&p.z<FZ-.15f)SP.push_back({p,rr,1.f+.25f*rnd(i)}); }
  BUB.clear(); if(u>0)for(int i=0;i<90;i++){ F a=TAU*rnd(i+3),r=1.02f+1.3f*rnd(i+31); F y0=-.5f-3.6f*rnd(i+7),v=.7f+1.0f*rnd(i+8); F y=y0*ss(0,.35f,u)+v*u; F rr=(.018f+.060f*sq(rnd(i+44)))*ss(0,.15f,u); V p(cosf(a)*r+.05f*sinf(5*u+i),y,sinf(a)*r); if(y<-.06f)BUB.push_back({p,rr,1}); }
  TR.clear(); PT.clear(); if(u>0&&u<1.5f)for(int i=0;i<320;i++){ F a=TAU*rnd(i+400),v=.3f+2.4f*rnd(i+415),w=2.4f+4.6f*rnd(i+367); V p(cosf(a)*(1.1f+v*u),.3f+w*u-4.6f*u*u,sinf(a)*(1.1f+v*u)); if(p.y>.1f&&(p.z>.8f||fabsf(p.x)>1.15f)&&p.z<FZ)PT.push_back({p,.008f+.014f*rnd(i),V(.9f,1.1f,1.2f)*(.9f*ss(1.5f,.9f,u))}); }
  bound(); }
V bgAir(V d){return backdrop(d);}
V bgWater(V o,V d){ F y=d.y; V c=mix(V(.07f,.33f,.62f),V(.42f,.76f,.93f),ss(-.42f,.22f,y)); c=mix(c,V(.72f,.91f,.98f),.55f*expf(-sq(d.x/.25f)-sq((y-.06f)/.30f))); F a=d.x-.35f*y; F ray=0; for(int i=0;i<4;i++)ray+=sinf(a*(15+11*i)+.8f*sinf(T*.8f+i)+2*i)*.25f; c+=V(.5f,.75f,.85f)*(sq(max(0.f,ray))*.7f*ss(-.5f,.15f,y)); return c; }
V colW(V o,V d,int dep){ // su içi
  F tb=1e9; V P,N; V lo=toL(o),ld=rotz(d,-B.tilt); V bp,bn; F t; if(hitB(lo,ld,t,bp,bn))tb=t; else tb=1e9; F tw=1e9; if(d.y>0){ tw=(0-o.y)/d.y; for(int k=0;k<3;k++){V q=o+d*tw; tw+=(min(.35f,hy(q.x,q.z))-q.y)/max(d.y,.12f);} if(tw<.001f)tw=1e9; }
  F tt=min(tb,tw); F bu=min(tt,30.f); int bi=-1; V bN; for(int i=0;i<(int)BUB.size();i++){V k=o-BUB[i].c;F b=dot(k,d),D=b*b-dot(k,k)+sq(BUB[i].r);if(D>0){F u=-b-sqrtf(D);if(u>.001f&&u<bu){bu=u;bi=i;bN=norm(k+d*u);}}}
  V c; if(tb<tw){ c=shadeB(bp,bn,ld,.004f)*V(.80f,.94f,1.f); F ca=0; V w=o+d*tb; ca=sinf(5*w.x+3*sinf(2.2f*w.y+T*1.7f))*sinf(4.3f*w.y+2*sinf(3*w.x-T*1.3f)); c*=1+.13f*max(0.f,ca)*2; F fog=1-expf(-tb*.045f); c=mix(c,bgWater(o,d),fog); }
  else if(tw<1e8f){ V p=o+d*tw; F e=.03f; V n=norm(V(hy(p.x-e,p.z)-hy(p.x+e,p.z),2*e,hy(p.x,p.z-e)-hy(p.x,p.z+e))); V q; bool ok=refr(d,-n,1.333f,q); F f=ok?schl(-dot(d,-n),.05f):1; V rr=refl(d,-n); rr.y=-fabsf(rr.y); V a=V(.16f,.46f,.70f); if(dep<1)a=mix(bgWater(p,rr),V(.8f,.94f,1.f),.15f); V b=ok?bgAir(q)*V(.85f,.96f,1.f):V(0); c=mix(b,a,f); F fog=1-expf(-tw*.055f); c=mix(c,bgWater(o,d),fog); }
  else c=bgWater(o,d);
  if(dep==0){ // hacimsel ışık: yüzeydeki akış desenini izleyen huzmeler, şişe huzmeyi keser
    V L=norm(V(-.30f,1.f,.12f)); F tm=min(min(tt,bu),11.f),a=0; for(int i=0;i<14;i++){ F t0=tm*(i+.5f)/14; V p=o+d*t0,q=p+L*(-p.y/L.y); F h=flowH(q.x*.30f,q.z*.12f,.5f,.1f,.16f); F l=powf(sat(.5f+.42f*h),4)*2.2f; V k=p-B.o; F s0=sat(-(k.x*L.x+k.z*L.z)/(L.x*L.x+L.z*L.z)/9)*9; F rx=k.x+L.x*s0,rz=k.z+L.z*s0,yy=k.y+L.y*s0; if(yy>0&&yy<3)l*=ss(.75f,1.15f,sqrtf(rx*rx+rz*rz)); a+=l*expf(.30f*p.y); } c+=V(.50f,.80f,.92f)*(a*tm/14*.080f); }
  if(bi>=0){ F q=1-sat(-dot(d,bN)); c=mix(c,V(.90f,.98f,1.f),.12f+.75f*q*q*q)+V(1.2f)*powf(sat(dot(refl(d,bN),norm(V(-.5f,.75f,.4f)))),40); }
  return c; }
V colC(V o,V d,int dep){ // hava
  V lo=toL(o),ld=rotz(d,-B.tilt),bp,bn; F tb=1e9,t; if(hitB(lo,ld,t,bp,bn))tb=t; F ts=min(tb,1e8f); V n; int s=dep<2?hitS(o,d,ts,n):-1; V P,N; F tg; bool g=hitG(o,d,min(ts,30.f),tg,P,N,8);
  if(g&&P.z<FZ+.01f){ if(P.y<.5f)N=norm(N+flowN(P,.55f,.9f,.25f*sinf(P.x),.35f,.008f)); F f=schl(-dot(d,N),.03f); V r=refl(d,N); if(r.y<.02f)r.y=.02f+fabsf(r.y)*.3f; r=norm(r); V re; if(dep<1){ V l2=toL(P+N*.01f),d2=rotz(r,-B.tilt),p2,n2; F t2; if(hitB(l2,d2,t2,p2,n2))re=shadeB(p2,n2,d2,.01f); else re=env(r)*.85f; } else re=env(r)*.85f;
    V q; refr(d,N,1/1.333f,q); V be; F thin=ss(.12f,.55f,P.y); if(dep<1&&thin<.5f)be=colW(P+q*.004f,q,1); else be=mix(bgWater(P,q),backdrop(norm(mix(q,d,.6f))),.55f); be=be*V(.86f,.96f,1.f);
    if(thin>0){ // ince su perdesi: arkası (şişe dahil) hafif kırılarak görünür, kenarda koyulaşır, ışık çizgileri taşır
      F an=atan2f(P.z,P.x),w1=.5f+.5f*sinf(38*an+5*P.y+2*sinf(9*an)),w2=.5f+.5f*sinf(67*an-7*P.y+3*sinf(6*P.y+4*an)); V n2=norm(N+V(-sinf(an),0,cosf(an))*(.55f*(w1-.5f)+.35f*(w2-.5f))+V(0,.22f*(w2-.5f),0));
      V q2=norm(d-n2*.20f),p2,m2; F t2; V th; if(dep<1&&hitB(toL(P+d*.02f),rotz(q2,-B.tilt),t2,p2,m2))th=shadeB(p2,m2,rotz(q2,-B.tilt),.004f); else th=backdrop(norm(q2+V(0,-.05f,0)));
      F e2=1-sat(-dot(d,n2)); th=th*mix(V(.86f,.95f,.99f),V(.36f,.64f,.84f),ss(.25f,.95f,e2)); th=mix(th,env(refl(d,n2)),.06f+.5f*p5(e2)); F sp=sat(dot(refl(d,n2),norm(V(-.45f,.55f,.60f)))); th+=V(1.5f)*(powf(sp,22)*.55f+powf(sp,120)); be=mix(be,th,thin); re=mix(re,th,.75f*thin); }
    V c=mix(be,re,sat(f*1.1f)); F sl=1-N.y; c+=V(.55f,.8f,.95f)*(.16f*ss(.15f,.8f,sl)*(1-thin)); V L=norm(V(-.5f,.75f,.42f)); c+=V(1.7f)*powf(sat(dot(r,L)),70); F fog=1-expf(-max(0.f,tg-14)*.10f); return mix(c,backdrop(V(d.x,max(d.y,0.f),d.z)),fog); }
  if(s>=0)return dropShade(d,n,o+d*ts,colC,dep,.6f); if(tb<1e8f)return shadeB(bp,bn,ld,.004f); return backdrop(d); }
V primC(V o,V d){ F t=(FZ-o.z)/d.z; V p=o+d*t; F h=hy(p.x,FZ); F lim=min(h,.55f); if(p.y>lim){ V c=colC(p,d,0); F e=p.y-lim; return mix(c,V(.93f,.985f,1.f),.55f*ss(.035f,.0f,e)); }
  V q; refr(d,V(0,0,1),1/1.333f,q); V c=colW(p,q,0); F e=lim-p.y; c=mix(c,V(.05f,.27f,.50f),.62f*ss(.055f,.012f,e)); c=mix(c,V(.92f,.985f,1.f),.8f*ss(.016f,.003f,e)); return c; }

// ================= D: final =================
Grid FS,FA; vector<Sp> FD; vector<Sp> OR;
void setD(){ WARM=0; B.on=true;B.o=V(0,0,0);B.tilt=0;B.yaw=mixf(.34f,-.02f,ss(0,3.6f,S));B.lit=1; FD.clear(); for(int i=0;i<230;i++){ F x=(rnd(i+1)*2-1)*4.4f,z=3.6f-7.5f*rnd(i+500); F r=.03f+.17f*powf(rnd(i+900),2.6f); if(sqrtf(x*x+z*z)<1.12f+r)continue; bool ok=true; for(auto&f:FD)if(len(f.c-V(x,0,z))<f.r+r+.02f){ok=false;break;} if(ok)FD.push_back({V(x,0,z),r,.55f}); }
  SP.clear(); F in=ss(.0f,1.2f,S); const F q[11][5]={{-1.75f,3.9f,-.6f,.34f,0},{1.72f,3.05f,.1f,.25f,1},{-1.52f,1.55f,.9f,.17f,2},{1.72f,4.35f,-.9f,.38f,3},{1.45f,1.35f,1.0f,.12f,4},{-2.15f,1.15f,-.3f,.15f,5},{-2.0f,2.55f,-1.5f,.22f,6},{2.2f,1.2f,.2f,.11f,7},{2.05f,2.1f,-1.6f,.30f,8},{-1.42f,2.75f,.5f,.075f,9},{1.38f,3.95f,.6f,.085f,10}};
  for(auto&k:q){ F ph=k[4]*1.7f; SP.push_back({V(k[0]+.06f*sinf(.7f*S+ph),k[1]+.12f*sinf(.9f*S+ph)-1.2f*(1-in)+.05f*S,k[2]),k[3]*in+.0005f,1+.05f*sinf(2.1f*S+ph)}); } bound(); if(!FS.n){ // şişenin zemindeki gerçek yumuşak gölgesi ve AO'su: alan ışığı + yarıküre ışınları
    FS.init(420,6);FA.init(420,6); V L=norm(V(-.62f,.70f,.46f)),X=norm(cross(L,V(0,1,0))),Y=cross(X,L); for(int j=0;j<420;j++)for(int i=0;i<420;i++){ V P((i/419.f*2-1)*6,.004f,(j/419.f*2-1)*6),q,n; F t; int h=0,a=0; for(int k=0;k<64;k++){ F R=.30f*sqrtf((k+.5f)/64),A=k*2.399963f; h+=hitB(P,norm(L+X*(R*cosf(A))+Y*(R*sinf(A))),t,q,n); F R2=sqrtf((k+.5f)/64); a+=hitB(P,V(R2*cosf(A),sqrtf(1-R2*R2)+.001f,R2*sinf(A)),t,q,n); } FS.a[j*420+i]=h/64.f;FA.a[j*420+i]=a/64.f; } }
  TFOG=.045f;TDOF=2.6f; if(TR.size()!=2){TR.resize(2);TR[0]={-2.75f,-4.6f,0,1.75f,2};TR[1]={2.75f,-5.2f,0,1.66f,11};} F gr=ss(-.6f,2.4f,S); for(auto&t:TR)t.draw(gr,ss(1.0f,3.4f,S),V(.20f,.24f,.26f));
  PT.clear(); for(int i=0;i<170;i++){ F h=fr(rnd(i+11)+S*(.02f+.035f*rnd(i+4))); V p((rnd(i+21)*2-1)*3.4f+.12f*sinf(S*.8f+i),5.8f*h,2.6f-6.f*rnd(i+31)); if(fabsf(p.x)<1.25f)continue; F tw=.55f+.45f*sinf(S*(1.5f+3*rnd(i+5))+i); PT.push_back({p,.010f+.026f*sq(rnd(i+90)),V(1.05f,1.25f,1.35f)*(.9f*tw*ss(0,.1f,h)*ss(1,.8f,h))}); } }
V floorD(V P,V d,int dep);
V colD(V o,V d,int dep){ V bp,bn; F tb=1e9,t; if(hitB(o,d,t,bp,bn))tb=t; F ts=tb; V n; int s=dep<2?hitS(o,d,ts,n):-1; F tf=d.y<0?-o.y/d.y:1e9; if(s>=0&&ts<tf)return dropShade(d,n,o+d*ts,colD,dep,.3f); if(tb<tf)return shadeB(bp,bn,d,dep?.01f:.004f); if(tf<1e8f)return over(o,d,tf,floorD(o+d*tf,d,dep)); return over(o,d,1e9,backdrop(d)); }
V flr(V P,V d,int dep){ F r=sqrtf(P.x*P.x+P.z*P.z); F rip=0; for(int k=0;k<2;k++){F a=S-(-.3f+k*3.4f); if(a>0)rip+=.085f*expf(-.55f*a-.22f*r)*sinf(8.f*r-9*a)*ss(2.6f*a+1.f,2.6f*a,r);} V N(-rip*P.x/max(r,.1f),1,-rip*P.z/max(r,.1f)); { F q=.9f/(.5f+r); N=norm(N+flowN(P,.36f,-P.z*q,P.x*q,.22f,.0026f)); }
  V c=mix(V(.50f,.77f,.93f),V(.72f,.89f,.97f),ss(3.5f,.5f,r)); F sh=1-(1-.80f*FS.at(P.x,P.z))*(1-.85f*FA.at(P.x,P.z)); F z1=P.x*.62f+P.z*-.1f; (void)z1; c*=V(1-sh*.86f,1-sh*.62f,1-sh*.44f); V ca(.85f,.95f,1.f); F u=(P.x-1.75f)/.75f,v=(P.z+.75f)/.42f; c+=ca*(.26f*expf(-u*u-v*v)*(1+.6f*sinf(9*P.x+4*sinf(5*P.z+T))));
  F f=schl(-dot(d,N),.09f)+.10f; V rr=refl(d,N); rr.y=fabsf(rr.y)+.002f; rr=norm(rr); V e; if(dep<1)e=colD(P+V(0,.003f,0),rr,dep+1); else e=over(P,rr,1e9,backdrop(rr)); c=mix(c,e,sat(f)); F fog=1-expf(-max(0.f,len(P)-3.2f)*.30f); return mix(c,backdrop(V(d.x,max(d.y*0.f,-.01f),d.z)),fog); }
V floorD(V P,V d,int dep){ if(dep==0&&fabsf(P.x)<4.8f&&P.z>-4.2f&&P.z<4.2f){ V o=P-d*.6f; F best=1e9; int h=-1; V N; for(int i=0;i<(int)FD.size();i++){const Sp&s=FD[i]; F dx=P.x-s.c.x,dz=P.z-s.c.z; if(dx*dx+dz*dz>sq(s.r*3.2f))continue; V k=o-s.c,e=d; k.y/=s.sy;e.y/=s.sy; F A=dot(e,e),b=dot(k,e),c=dot(k,k)-s.r*s.r,D=b*b-A*c; if(D<0)continue; F t=(-b-sqrtf(D))/A; if(o.y+d.y*t>0&&t<best){best=t;h=i;N=k+e*t;N.y/=s.sy;N=norm(N);} }
    if(h>=0){ V X=o+d*best; V q; refr(d,N,1/1.333f,q); if(q.y>-.05f)q.y=-.05f; V b=flr(X+q*(X.y/-q.y),d,1)*V(.93f,.98f,1.f); V k=(X-FD[h].c)*(1/FD[h].r); F lens=sat(dot(V(k.x,0,k.z),norm(V(.7f,0,-.35f)))); b=b*(.80f+.62f*lens); F f=schl(-dot(d,N),.03f); V c=mix(b,env(refl(d,N)),f*.9f); c+=V(2.f)*powf(sat(dot(refl(d,N),norm(V(-.60f,.66f,.45f)))),90); return c; }
    F a=1; for(auto&s:FD){V k=P-s.c-V(s.r*.25f,0,-s.r*.12f);F r=len(k)/s.r;if(r<1.6f)a=min(a,.72f+.28f*ss(.85f,1.5f,r));} return flr(P,d,dep)*V(a*.96f+.02f,a*.985f+.01f,a*.99f+.01f); }
  return flr(P,d,dep); }

V volD(V o,V d,V c){ V L=norm(V(-.62f,.70f,.10f)); V bp,bn; F t; F tm=17; if(hitB(o,d,t,bp,bn))return c; if(d.y<-.001f)tm=min(tm,-o.y/d.y); F a=0; for(int i=0;i<12;i++){ F q=6+(tm-6)*(i+.5f)/12; if(q>tm||tm<6)break; V p=o+d*q; if(p.z>-1.1f)continue; a+=gobo(p*.62f,L)*expf(-.10f*p.y); } a*=max(0.f,tm-6)/12; return c*(1-.030f*a)+V(.86f,.97f,1.f)*(a*.060f); }
// ---------- kamera ve kurgu ----------
struct Cam{V o,X,Y,Z;F f;} CM; void look(V o,V a,F f,F roll=0){CM.o=o;CM.Z=norm(a-o);CM.X=norm(cross(CM.Z,V(0,1,0)));CM.Y=cross(CM.X,CM.Z);if(roll){V x=CM.X*cosf(roll)+CM.Y*sinf(roll);CM.Y=CM.Y*cosf(roll)-CM.X*sinf(roll);CM.X=x;}CM.f=f;}
const F C0=0,C1=5.9f,C2=12.7f,C3=18.3f;
void setup(F t){ T=t; SHOT=t<C1?0:t<C2?1:t<C3?2:3; S=t-(SHOT==0?C0:SHOT==1?C1:SHOT==2?C2:C3);
  if(SHOT==0){ setA(); F k=ss(2.4f,5.9f,S); F u=S-2.75f; F sk=u>0?.045f*expf(-5*u)*sinf(38*u):0; look(V(.5f*(1-k),mixf(1.75f,3.4f,k)+sk,mixf(6.6f,4.3f,k)),V(0,mixf(1.45f,.05f,ss(1.3f,3.9f,S))+sk,-.2f),1.55f); }
  if(SHOT==1){ setB(); F y=dY; F k=ss(5.4f,6.8f,S); look(V(.55f*sinf(S*.35f),y+2.25f,7.6f-2.6f*k*k),V(0,y-.62f,0),1.62f); }
  if(SHOT==2){ setC(); F k=ss(.3f,5.6f,S); look(V(.25f*sinf(.5f*S),.80f,mixf(10.6f,8.3f,k)),V(0,mixf(1.15f,.80f,ss(.2f,2.4f,S)),0),1.72f); }
  if(SHOT==3){ setD(); F k=ss(0,5.5f,S); look(V(mixf(-1.5f,0,k),mixf(1.7f,2.35f,k),mixf(6.9f,9.0f,k)),V(0,mixf(2.3f,2.78f,k),0),1.72f); } }
V shade(F x,F y,int W,int H){ V d=norm(CM.X*((x-W*.5f)/(H*.5f))+CM.Y*(-(y-H*.5f)/(H*.5f))+CM.Z*(CM.f*1.0f)); return SHOT==0?volA(CM.o,d,colA(CM.o,d,0)):SHOT==1?colB(CM.o,d,0):SHOT==2?primC(CM.o,d):volD(CM.o,d,colD(CM.o,d,0)); }
F wash(F t){ F w=0; for(F c:{C1,C2})w=max(w,t<c?ss(c-.42f,c-.01f,t):ss(c+.38f,c,t)); w=max(w,t<C3?ss(C3-.30f,C3-.01f,t):ss(C3+.5f,C3,t)); return w; }

int main(int n,char**a){ std::string tx=a[1]; int W=atoi(a[2]),H=atoi(a[3]),f0=atoi(a[4]),N=atoi(a[5]),st=n>6?atoi(a[6]):1; TB.load(tx+"/base.f32");TI.load(tx+"/ink.f32"); setFL(); TI2.w=TI.w/2;TI2.h=TI.h/2;TI2.a.resize(TI2.w*TI2.h);for(int j=0;j<TI2.h;j++)for(int i=0;i<TI2.w;i++){V*q=&TI.a[2*j*TI.w+2*i];TI2.a[j*TI2.w+i]=(q[0]+q[1]+q[TI.w]+q[TI.w+1])*.25f;}
  vector<V> I(W*H),O(W*H); vector<unsigned char> out(W*H*3);
  for(int f=0;f<N;f++){ setup((f0+f*st)/60.f); for(int y=0;y<H;y++)for(int x=0;x<W;x++)I[y*W+x]=shade(x+.5f,y+.5f,W,H);
    auto L=[](V c){return sqrtf(max(0.f,min(1.5f,.3f*c.x+.6f*c.y+.1f*c.z)));};
    for(int y=0;y<H;y++)for(int x=0;x<W;x++){ V c=I[y*W+x]; F l=L(c),m=0; if(x)m=max(m,fabsf(l-L(I[y*W+x-1])));if(x<W-1)m=max(m,fabsf(l-L(I[y*W+x+1])));if(y)m=max(m,fabsf(l-L(I[(y-1)*W+x])));if(y<H-1)m=max(m,fabsf(l-L(I[(y+1)*W+x]))); if(m>.035f){ auto k=[](V v){return V(min(v.x,2.f),min(v.y,2.f),min(v.z,2.f));}; V s=k(shade(x+.125f,y+.375f,W,H))+k(shade(x+.625f,y+.125f,W,H))+k(shade(x+.875f,y+.625f,W,H))+k(shade(x+.375f,y+.875f,W,H)); c=s*.25f; } O[y*W+x]=c; }
    for(auto&p:PT){ V k=p.p-CM.o; F z=dot(k,CM.Z); if(z<.6f)continue; F q=CM.f*H*.5f/z,x=W*.5f+dot(k,CM.X)*q,y=H*.5f-dot(k,CM.Y)*q; if(SHOT==1){V b=V(0,dY,0)-CM.o;F bz=dot(b,CM.Z);if(z>bz){F e=CM.f*H*.5f/bz;if(sq(x-W*.5f-dot(b,CM.X)*e)+sq(y-H*.5f+dot(b,CM.Y)*e)<sq(.48f*e))continue;}}
      F df=fabsf(z-(SHOT==0?6.6f:SHOT==1?7.6f:9.f))*.0016f*H/z,rr=max(p.r*q,.7f)+df,am=min(1.f,sq((max(p.r*q,.7f)+.4f)/(rr))*1.0f); int x0=max(0,(int)(x-rr-1)),x1=min(W-1,(int)(x+rr+1)),y0=max(0,(int)(y-rr-1)),y1=min(H-1,(int)(y+rr+1)); for(int j=y0;j<=y1;j++)for(int i=x0;i<=x1;i++){F e=sqrtf(sq(i-x)+sq(j-y));F a=sat(rr-e+.5f)*(.55f+.45f*sq(e/rr))*am;if(a>0)O[j*W+i]+=p.c*a;} }
    // bloom
    int w=W/4,h=H/4; vector<V> b(w*h),q(w*h); for(int y=0;y<h;y++)for(int x=0;x<w;x++){V s(0);for(int j=0;j<4;j++)for(int i=0;i<4;i++){V c=O[(4*y+j)*W+4*x+i];F l=max(c.x,max(c.y,c.z));s+=c*(ss(SHOT==3?1.02f:.98f,1.7f,l)/16);}b[y*w+x]=s;} int R=max(2,W/90);
    for(int p=0;p<3;p++){ for(int y=0;y<h;y++){V s(0);for(int x=-R;x<w;x++){if(x+R<w)s+=b[y*w+x+R];if(x-R-1>=0)s+=-b[y*w+x-R-1];if(x>=0)q[y*w+x]=s*(1.f/(2*R+1));}} for(int x=0;x<w;x++){V s(0);for(int y=-R;y<h;y++){if(y+R<h)s+=q[(y+R)*w+x];if(y-R-1>=0)s+=-q[(y-R-1)*w+x];if(y>=0)b[y*w+x]=s*(1.f/(2*R+1));}} }
    F ws=wash(T); for(int y=0;y<H;y++)for(int x=0;x<W;x++){ V c=O[y*W+x]; F bx=min(max((x-1.5f)/4,0.f),w-1.001f),by=min(max((y-1.5f)/4,0.f),h-1.001f);int i=bx,j=by;bx-=i;by-=j;const V*p=&b[j*w+i];int i1=i<w-1,j1=j<h-1?w:0; c+=mix(mix(p[0],p[i1],bx),mix(p[j1],p[j1+i1],bx),by)*.75f; F vg=1-.16f*ss(.5f,1.25f,sqrtf(sq((x-W*.5f)/(W*.5f))*.55f+sq((y-H*.5f)/(H*.5f))*.65f)); c=c*vg; c=mix(c,V(.80f,.93f,.99f),ws);
      auto g=[&](F v){ v=max(v,0.f); if(v>.78f)v=.78f+.22f*(1-expf(-(v-.78f)/.22f)); v=powf(v,1/2.2f)*255+(rnd(x*3+y*1237+f0*7+f*131)-.5f)*2.2f; return (unsigned char)min(255.f,max(0.f,v+.5f)); }; unsigned char*o=&out[(y*W+x)*3]; o[0]=g(c.x);o[1]=g(c.y);o[2]=g(c.z); }
    fwrite(out.data(),1,out.size(),stdout); fflush(stdout); } }
