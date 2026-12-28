// Bevira logo kapanışı: gül tarlası -> filiz -> logo. 1080x1920, 60 fps. Kullanım: logo ilk son adım > rgb24
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <functional>
#include <cstring>
using namespace std; typedef float F; typedef unsigned char U8;
const int W=1080,H=1920; const F PI=3.14159265f;
struct V3{F r,g,b;}; struct V2{F x,y;};
V3 operator+(V3 a,V3 b){return{a.r+b.r,a.g+b.g,a.b+b.b};} V3 operator*(V3 a,F k){return{a.r*k,a.g*k,a.b*k};} V3 operator*(V3 a,V3 b){return{a.r*b.r,a.g*b.g,a.b*b.b};}
V2 operator+(V2 a,V2 b){return{a.x+b.x,a.y+b.y};} V2 operator-(V2 a,V2 b){return{a.x-b.x,a.y-b.y};} V2 operator*(V2 a,F k){return{a.x*k,a.y*k};}
F cl(F x,F a=0,F b=1){return x<a?a:x>b?b:x;} F ss(F a,F b,F x){x=cl((x-a)/(b-a));return x*x*(3-2*x);} F s5(F a,F b,F x){x=cl((x-a)/(b-a));return x*x*x*(x*(x*6-15)+10);}
F lp(F a,F b,F t){return a+(b-a)*t;} V3 mx(V3 a,V3 b,F t){return a*(1-t)+b*t;} V2 rot(V2 a,F q){F c=cos(q),s=sin(q);return{a.x*c-a.y*s,a.x*s+a.y*c};} F len(V2 a){return sqrt(a.x*a.x+a.y*a.y);}
F hs(int x,int y=0){unsigned n=x*374761393u+y*668265263u;n=(n^(n>>13))*1274126177u;return((n^(n>>16))&0xffffff)/16777216.f;}
F vn(F x,F y){int a=floor(x),b=floor(y);F u=x-a,v=y-b;u=u*u*(3-2*u);v=v*v*(3-2*v);return lp(lp(hs(a,b),hs(a+1,b),u),lp(hs(a,b+1),hs(a+1,b+1),u),v);}
F fbm(F x,F y,int o=4){F s=0,a=.5;for(int i=0;i<o;i++){s+=a*vn(x,y);x=x*2.03+7.1;y=y*2.03+3.7;a*=.5;}return s;}
V3 rgb(int r,int g,int b){return{r/255.f,g/255.f,b/255.f};}
vector<U8> yukU(const char*f,size_t n){vector<U8>v(n);FILE*p=fopen(f,"rb");if(!p||fread(v.data(),1,n,p)!=n){fprintf(stderr,"okunamadi %s\n",f);exit(1);}fclose(p);return v;}
vector<F> yukF(const char*f,size_t n){vector<F>v(n);FILE*p=fopen(f,"rb");if(!p||fread(v.data(),4,n,p)!=n){fprintf(stderr,"okunamadi %s\n",f);exit(1);}fclose(p);return v;}
vector<U8>pl,el,lg;vector<F>al,se;
template<int C>inline void smp(const U8*d,int w,int h,F x,F y,F*o){x=cl(x,0,w-1.001f);y=cl(y,0,h-1.001f);int a=x,b=y;F u=x-a,v=y-b;const U8*p=d+(size_t)(b*(size_t)w+a)*C,*q=p+(size_t)w*C;for(int c=0;c<C;c++)o[c]=(p[c]*(1-u)*(1-v)+p[c+C]*u*(1-v)+q[c]*(1-u)*v+q[c+C]*u*v)/255.f;}
inline void alan(F x,F y,F*o){x=cl(x*.5f,0,538.9f);y=cl(y*.5f,0,958.9f);int a=x,b=y;F u=x-a,v=y-b;const F*p=&al[(b*540+a)*4],*q=p+540*4;for(int c=0;c<4;c++)o[c]=p[c]*(1-u)*(1-v)+p[c+4]*u*(1-v)+q[c]*(1-u)*v+q[c+4]*u*v;}
vector<V3> im(W*H),em(W*H); // görüntü ve ışıma
const V3 ZEY=rgb(105,108,62),BOR=rgb(109,13,31),MARKA=rgb(244,224,217);
F LX(F x){return 540+(x-745.5f)*.9f;} F LY(F y){return 185+(y-142)*.9f;}
void nokta(F x,F y,F r,V3 c,F a){int R=ceil(r*3);for(int j=max(0,(int)y-R);j<=min(H-1,(int)y+R);j++)for(int i=max(0,(int)x-R);i<=min(W-1,(int)x+R);i++){F d=((i-x)*(i-x)+(j-y)*(j-y))/(r*r);F k=a*exp(-d*1.4f);if(k>.002f)em[j*W+i]=em[j*W+i]+c*k;}}
// --- üçgen ağ -> üst örneklemeli yerel tampon -> görüntü
struct Kose{V2 p;F s,u;V2 n;}; struct Renk{V3 c;F a;};
typedef function<Renk(F s,F u,V2 n,V2 p)> Golge;
void ciz(const vector<Kose>&k,int sat,int sut,const Golge&g,int SS=3,F blur=0,F opak=1){
  F x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;for(auto&q:k){x0=min(x0,q.p.x);y0=min(y0,q.p.y);x1=max(x1,q.p.x);y1=max(y1,q.p.y);}
  int pd=2+ceil(blur*2.5f);x0=floor(max(-60.f,x0))-pd;y0=floor(max(-60.f,y0))-pd;x1=ceil(min(W+60.f,x1))+pd;y1=ceil(min(H+60.f,y1))+pd;int w=x1-x0,h=y1-y0;if(w<=0||h<=0||w>1300||h>2100)return;
  int BW=w*SS,BH=h*SS;vector<F>b((size_t)BW*BH*4,0.f);
  auto uc=[&](const Kose&A,const Kose&B,const Kose&C){F ax=(A.p.x-x0)*SS,ay=(A.p.y-y0)*SS,bx=(B.p.x-x0)*SS,by=(B.p.y-y0)*SS,cx=(C.p.x-x0)*SS,cy=(C.p.y-y0)*SS;F D=(bx-ax)*(cy-ay)-(cx-ax)*(by-ay);if(fabs(D)<1e-5)return;
    int i0=max(0.f,floor(min({ax,bx,cx}))),i1=min(BW-1.f,ceil(max({ax,bx,cx}))),j0=max(0.f,floor(min({ay,by,cy}))),j1=min(BH-1.f,ceil(max({ay,by,cy})));const F e=-.002f;
    for(int j=j0;j<=j1;j++)for(int i=i0;i<=i1;i++){F px=i+.5f,py=j+.5f;F v=((px-ax)*(cy-ay)-(cx-ax)*(py-ay))/D,t=((bx-ax)*(py-ay)-(px-ax)*(by-ay))/D,q=1-v-t;if(q<e||v<e||t<e)continue;
      Renk r=g(A.s*q+B.s*v+C.s*t,A.u*q+B.u*v+C.u*t,A.n*q+B.n*v+C.n*t,A.p*q+B.p*v+C.p*t);F*o=&b[((size_t)j*BW+i)*4];if(r.a>=.999f){o[0]=r.c.r;o[1]=r.c.g;o[2]=r.c.b;o[3]=1;}else{o[0]=o[0]*(1-r.a)+r.c.r*r.a;o[1]=o[1]*(1-r.a)+r.c.g*r.a;o[2]=o[2]*(1-r.a)+r.c.b*r.a;o[3]=o[3]*(1-r.a)+r.a;}}};
  for(int i=0;i+1<sat;i++)for(int j=0;j+1<sut;j++){auto&A=k[i*sut+j],&B=k[i*sut+j+1],&C=k[(i+1)*sut+j],&D=k[(i+1)*sut+j+1];uc(A,B,C);uc(B,D,C);}
  vector<F>c((size_t)w*h*4);
  #pragma omp parallel for
  for(int y=0;y<h;y++)for(int x=0;x<w;x++)for(int q=0;q<4;q++){F t=0;for(int j=0;j<SS;j++)for(int i=0;i<SS;i++)t+=b[((size_t)(y*SS+j)*BW+x*SS+i)*4+q];c[((size_t)y*w+x)*4+q]=t/(SS*SS);}
  if(blur>.3f){int R=max(1,(int)round(blur));for(int n=0;n<2;n++){vector<F>t(c.size());for(int d=0;d<2;d++){int st=d?w:1;
    #pragma omp parallel for
    for(int y=0;y<h;y++)for(int x=0;x<w;x++)for(int q=0;q<4;q++){F s=0;for(int r=-R;r<=R;r++){int p=(d?y:x)+r;if(p<0||p>=(d?h:w))continue;s+=c[((size_t)y*w+x+(long)r*st)*4+q];}t[((size_t)y*w+x)*4+q]=s/(2*R+1);}swap(c,t);}}}
  for(int y=0;y<h;y++){int Y=y+(int)y0;if(Y<0||Y>=H)continue;for(int x=0;x<w;x++){int X=x+(int)x0;if(X<0||X>=W)continue;F*p=&c[((size_t)y*w+x)*4];F a=p[3]*opak;if(a<.002f)continue;V3&o=im[Y*W+X];o=o*(1-a)+V3{p[0],p[1],p[2]}*opak;}}
}
// eğri boyunca şerit
vector<Kose> serit(const vector<V2>&c,const vector<F>&w,int m){int n=c.size();vector<Kose>k(n*m);for(int i=0;i<n;i++){V2 t=c[min(n-1,i+1)]-c[max(0,i-1)];F l=max(1e-4f,len(t));V2 q={-t.y/l,t.x/l};for(int j=0;j<m;j++){F u=j*2.f/(m-1)-1;k[i*m+j]={c[i]+q*(u*w[i]),i/(n-1.f),u,q};}}return k;}
const V2 ISIK={-.62f,-.78f};
V3 yaprakRenk(F s,F u,V2 n,V2 p,F L){F d=n.x*ISIK.x+n.y*ISIK.y;F k=.80f+.34f*d*u+.12f*(1-u*u);V3 a=rgb(98,112,48),b=rgb(158,172,84);V3 c=mx(a,b,.25f+.45f*fbm(p.x*.012f,p.y*.012f,3)+.25f*fabs(u));
  c=c*V3{1.0f,.97f,1.0f};F v=fabs(sin((s*L-fabs(u)*1.7f)*PI));c=c*(1-.13f*exp(-v*v*30));c=mx(c,rgb(206,208,136),.75f*exp(-u*u*420));F ts=fbm(p.x*.09f,p.y*.09f,3);c=c*(k*(.93f+.14f*ts));c=c+V3{.30f,.27f,.14f}*(max(0.f,d*u)*ss(.55,1,fabs(u)));return c;}
struct Yarim{vector<F>ds,th,wa,wb;vector<V2>oa,ob;F yon;V2 kok;}; Yarim Y[2];
void hazir(){for(int h=0;h<2;h++){Yarim&y=Y[h];const F*q=&se[h*400*4];vector<V2>a(400),b(400),c(400);for(int i=0;i<400;i++){a[i]={LX(q[i*4]),LY(q[i*4+1])};b[i]={LX(q[i*4+2]),LY(q[i*4+3])};c[i]=(a[i]+b[i])*.5f;}
  y.kok=c[0];F pr=0;for(int i=0;i<400;i++){V2 d=i<399?c[i+1]-c[i]:c[i]-c[i-1];F t=atan2(d.y,d.x);if(i){while(t-pr>PI)t-=2*PI;while(t-pr<-PI)t+=2*PI;}pr=t;y.th.push_back(t);y.ds.push_back(len(d));y.oa.push_back(rot(a[i]-c[i],-t));y.ob.push_back(rot(b[i]-c[i],-t));}y.yon=y.th[399]>y.th[0]?1:-1;}}
void yarim(int h,F g,F t,F duz){Yarim&y=Y[h];if(g<=0)return;const int M=17;vector<Kose>k(400*M);F G=ss(0,.44,g),Fr=g*1.4f;V2 p=y.kok;F ek=0;F bas=y.th[0];while(bas>0)bas-=2*PI;F dik=(-PI/2-bas)*(1-s5(.0,.62,g))*.75f;
  F yay=(t>3.6f?.035f*exp(-(t-3.6f)*2.6f)*sin((t-3.6f)*9):0)*y.yon;
  for(int i=0;i<400;i++){F s=i/399.f,un=ss(0,1,(Fr-s)/.4f);F th=y.th[i]+dik*(1-s*.5f)+ek+yay*s*s;F w=(.09f+.91f*un)*G;V2 a=p+rot(y.oa[i],th)*w,b=p+rot(y.ob[i],th)*w;V2 n=b-a;F l=max(1e-4f,len(n));n=n*(1/l);
    for(int j=0;j<M;j++){F v=j/(M-1.f);k[i*M+j]={a*(1-v)+b*v,s,v*2-1,n};}
    F d=y.ds[i]*(.13f+.87f*un)*G;p=p+V2{cos(th),sin(th)}*d;ek+=y.yon*(1-un)*(8.5f+5*s)/399.f;}
  ciz(k,400,M,[&](F s,F u,V2 n,V2 q)->Renk{V3 c=yaprakRenk(s,u,n,q,15);F un=ss(0,1,(Fr-s)/.4f);c=c*(.80f+.20f*un);return{mx(c,ZEY,duz),1};},3);}
// gül yaprağı
void petal(V2 m,F boy,F a,F b,F c,V3 dip,V3 uc,F blur,F opak){const int N=13;vector<Kose>k(N*N);for(int i=0;i<N;i++)for(int j=0;j<N;j++){F v=i/(N-1.f),u=j*2.f/(N-1)-1;F w=pow(sin(PI*pow(v*.93f+.03f,.62f)),.62f)*.56f;F x=u*w,y=v-.5f-.07f*ss(.55,1,v)*(1-u*u*1.6f)*.0f+.05f*v*v*fabs(u)-.05f*exp(-u*u*18)*ss(.8,1,v);F z=.42f*u*u*w*2+.22f*(v-.5f)*(v-.5f)*4*.5f+.03f*sin(u*7+v*5);
    F X=x,Y1=y*cos(a)-z*sin(a),Z=y*sin(a)+z*cos(a);F X2=X*cos(b)+Z*sin(b);V2 p=rot({X2,Y1},c)*boy+m;F nz=cos(a)*cos(b)-.9f*u*w*sin(b)+.5f*(v-.5f)*sin(a);k[i*N+j]={p,v,u,{nz,Z}};}
  ciz(k,N,N,[&](F v,F u,V2 n,V2 p)->Renk{V3 q=mx(dip,uc,ss(.05,.8,v));F l=fabs(n.x);F tr=n.x<0?1.f:0.f;q=q*(.72f+.34f*l);q=q+V3{.16f,.07f,.06f}*(tr*.6f+.4f*(1-l));F dm=fabs(sin(u*11+sin(v*6)));q=q*(1-.05f*exp(-dm*dm*14));return{q,.97f};},2,blur,opak);}
const F HB[6][2]={{0,0}};
int main(int ac,char**av){int f0=atoi(av[1]),f1=atoi(av[2]),st=ac>3?atoi(av[3]):1;
  pl=yukU("veri/plaka.bin",2160u*3840*3);el=yukU("veri/el.bin",2160u*800*4);lg=yukU("veri/logo.bin",2160u*2000*6);al=yukF("veri/alan.bin",540*960*4);auto dg=yukU("veri/dag.bin",1344u*756*4),gm=yukU("veri/gok.bin",1080u*1920);se=yukF("veri/serit.bin",2*400*4);hazir();
  // harf merkezleri
  F hx[6],hy=(LY(638)+LY(752))/2;{FILE*p=fopen("veri/harf.txt","r");for(int i=0;i<6;i++)if(fscanf(p,"%f",&hx[i])!=1)return 1;fclose(p);}
  vector<U8>out(W*H*3);
  for(int fr=f0;fr<f1;fr+=st){F t=fr/60.f;fill(em.begin(),em.end(),V3{0,0,0});
    // kamera
    F z=.15f*(1-s5(-.8f,5.2f,t))+.006f*sin(t*.5f);V2 pv={400,1230};
    // el: okşama ve çıkış
    F g=s5(.25f,3.15f,t);F ex=-34+18*ss(0,.9,t)+860*g,ey=20-5*sin(PI*cl(t/1.2f))+16*sin(PI*g)-60*g*g,ea=.030f*sin(t*2.1f)-.05f*g;F parmak=.10f*sin(t*2.6f+.4f)*(1-g)-.16f*ss(.2,1.4,t)*(1-g)+.10f*g;
    auto elx=[&](F tt){return 395+(-34+18*ss(0,.9,tt)+860*s5(.25f,3.15f,tt));};F ucx=elx(t);
    static vector<F>gec;if(gec.empty()){gec.assign(W,9.f);for(int x=0;x<W;x++)for(F q=0;q<3.3f;q+=.01f)if(elx(q)>=x){gec[x]=q;break;}}
    F marka=ss(2.6f,4.6f,t),isin=.75f+.25f*sin(t*.7f);
    F dt=t-4.58f;
    #pragma omp parallel for schedule(dynamic,16)
    for(int y=0;y<H;y++)for(int x=0;x<W;x++){F A[4];alan(x,y,A);F zm=1+z*(.45f+1.0f*A[0]);V2 q={pv.x+(x-pv.x)/zm,pv.y+(y-pv.y)/zm};alan(q.x,q.y,A);F su=A[1],ca=A[2],gk=A[3];
      // rüzgâr + elin itmesi
      F dx=0,dy=0;if(ca>.01f){F n=fbm(q.x*.006f-t*.55f,q.y*.006f,2)-.375f;dx=ca*(13*n+2.6f*sin(t*1.7f+q.x*.011f+q.y*.007f));dy=ca*(1.6f*sin(t*2.1f+q.x*.017f)+4*n);
        F gx=(q.x-ucx)/105,gy=(q.y-1150)/120;F it=exp(-gx*gx-gy*gy)*(1-ss(2.7,3.1,t));dx+=it*ca*17*ss(0,.7,t);dy+=it*ca*11;
        F ta=t-gec[(int)cl(q.x,0,W-1)]-.12f;if(ta>0){F e=(q.y-1160)/170;F s=exp(-ta*1.9f)*exp(-e*e)*ss(0,.12,ta)*ca;dx-=s*15*sin(ta*8.2f);dy-=s*5*sin(ta*8.2f+.6f);}}
      F par=0;if(su>.01f){F p=(q.y-1690)/230;dx+=su*(3.2f*sin(q.y*.16f+t*2.3f)+2.2f*sin(q.y*.07f-t*1.3f+q.x*.01f))*(.4f+p);if(dt>0){F rx=q.x-540,ry=(q.y-1812)*3.4f,r=sqrt(rx*rx+ry*ry);F e=exp(-dt*1.05f)*exp(-pow((r-dt*235)/(46+dt*52),2));F s=sin((r-dt*235)*.13f);dy+=su*e*s*13;dx+=su*e*s*5*rx/(r+8);par=su*e*max(0.f,s)*.42f;}}
      F c[3];smp<3>(pl.data(),2160,3840,(q.x-dx)*2,(q.y-dy)*2,c);V3 o={c[0],c[1],c[2]};
      if(su>0)o=o+V3{.9f,.78f,.72f}*par;
      // yaprak gölgesi (gobo) + yer ışığı
      if(ca>.02f){F gb=fbm(q.x*.009f+t*.10f,q.y*.007f-t*.05f,3);o=o*(1-ca*.20f*ss(.52f,.34f,gb));F yl=ca*ss(.5f,.68f,gb);o=o+o*V3{.42f,.30f,.16f}*yl;}
      // gökyüzü markanın pudra rengine
      if(gk>0){V3 h=mx(MARKA,rgb(252,238,230),.55f*exp(-((x-250)*(x-250)+(y-620.f)*(y-620))/(520.f*520)));o=mx(o,h,gk*(.25f+.55f*marka));}
      // Erciyes (doğu yüzü, karlı): gül tarlasının arkasında, kendi derinliğinde; logo gelince sise çekilir
      if(y<1100){F zd=1+z*.42f;F mx1=(pv.x+(x-pv.x)/zd-700)/1.06f+672,my=(pv.y+(y-pv.y)/zd-566)/1.06f+304;if(mx1>1&&mx1<1342&&my>1&&my<754){F gk1;smp<1>(gm.data(),1080,1920,q.x,q.y,&gk1);F d[4];smp<4>(dg.data(),1344,756,mx1,my,d);V3 dc={d[0],d[1],d[2]};F si=fbm(x*.0032f-t*.05f,y*.009f+t*.02f,3);F yk=ss(330,640,my);F pu=cl(.04f+.54f*marka+yk*(.18f+.25f*marka)+(si-.42f)*.7f*(.35f+yk));dc=mx(dc,o,pu);o=mx(o,dc,d[3]*gk1);}}
      // ışık huzmeleri
      {F ax=x+240,ay=y-420;F an=atan2(ay,ax),r=sqrt(ax*ax+ay*ay);F b=fbm(an*5.5f+t*.05f,t*.09f+2,2);F k=ss(.22f,.70f,b)*exp(-r/1000)*ss(-.35f,.15f,an)*isin;em[y*W+x]=em[y*W+x]+V3{.22f,.15f,.09f}*(k*(.75f-.35f*marka*gk));}
      // sis
      {F yb=(y-985)/120.f;F s=exp(-yb*yb)*.30f*fbm(x*.004f+t*.12f,y*.012f,3);o=mx(o,rgb(250,226,214),s);}
      im[y*W+x]=o;}
    // el gölgesi + el
    if(ex<760){V2 bl={660,1085};F zm=1+z*1.12f;
      #pragma omp parallel for
      for(int y=880;y<1420;y++)for(int x=0;x<W;x++){auto al2=[&](F X,F Y,F*r){V2 q={pv.x+(X-pv.x)/zm-ex,pv.y+(Y-pv.y)/zm-ey};V2 d=rot(q-V2{1080,1010},-ea);q=d+V2{1080,1010};V2 w=q-bl;F k=ss(20,-235,w.x);V2 e=rot(w,-parmak*k);q=bl+e;if(q.x<2||q.y<822||q.y>1218){r[3]=0;return;}if(q.x>1078)q.x=1078;smp<4>(el.data(),2160,800,q.x*2,q.y*2-1640,r);};
        F r[4];F A[4];alan(x,y,A);F g2=0;if(A[2]>.05f){for(int s=0;s<5;s++){al2(x-14+(s-2)*9,y-46-(s%3)*13,r);g2+=r[3]/5;}{F q=g2*A[2];im[y*W+x]=im[y*W+x]*V3{1-.20f*q,1-.27f*q,1-.30f*q};}}
        al2(x,y,r);if(r[3]>.003f){V3 c={r[0],r[1],r[2]};im[y*W+x]=im[y*W+x]*(1-r[3])+c*r[3];}}
      }
    // filizin gövdesi
    F sg=s5(1.0f,2.45f,t),sc=ss(4.0f,5.0f,t);V2 K0={572,1262},K3={540,LY(604)-14};
    auto bez=[&](F s){F e=7*sin(t*1.5f+s*2)*s*(1-s)*4;V2 a=K0,b={470,1080},c={610,860},d=K3;F q=1-s;V2 p=a*(q*q*q)+b*(3*q*q*s)+c*(3*q*s*s)+d*(s*s*s);p.x+=e;return p;};
    if(sg>0&&sc<1){
      auto erit=[&](F s,V2 p,F al0)->F{F n=fbm(p.x*.05f,p.y*.05f,3);return al0*(1-ss(n*.7f+.0f,n*.7f+.25f,sc*1.25f-s*.18f));};
      // dal-bıyıklar (yinelemeli)
      function<void(V2,F,F,int,F)>dal=[&](V2 p,F an,F L,int d,F gg){if(gg<=.01f)return;const int n=46;vector<V2>c;vector<F>w;F yo=d%2?1:-1;V2 q=p;F a=an;for(int i=0;i<n;i++){F s=i/(n-1.f);c.push_back(q);w.push_back((2.6f-1.7f*s)*(.6f+.4f*gg)*(d>1?.7f:1));a+=yo*(.015f+.20f*s*s*s*(1.5f-.5f*gg))*1.15f;q=q+V2{cos(a),sin(a)}*(L*gg/n);if(d<2&&i==20)dal(q,a-yo*.75f,L*.55f,d+1,cl(gg*1.7f-.7f));}
        ciz(serit(c,w,5),n,5,[&](F s,F u,V2 nn,V2 pp)->Renk{V3 c=mx(rgb(126,146,70),rgb(176,186,104),s)*(.85f+.3f*u*(nn.x*ISIK.x+nn.y*ISIK.y)+.1f);return{c,erit(.5f,pp,1)};},3);};
      auto yaprakcik=[&](V2 p,F an,F L,F gg){if(gg<=.02f)return;const int n=26;vector<V2>c;vector<F>w;V2 q=p;F a=an;for(int i=0;i<n;i++){F s=i/(n-1.f);c.push_back(q);w.push_back(L*.24f*gg*pow(sin(PI*pow(s*.97f+.015f,.75f)),.85f)+.4f);a+=.022f*(an>-PI/2?1:-1)*(1.6f-gg);q=q+V2{cos(a),sin(a)}*(L*gg/n);}
        ciz(serit(c,w,9),n,9,[&](F s,F u,V2 nn,V2 pp)->Renk{return{yaprakRenk(s,u,nn,pp,8),erit(.5f,pp,1)};},3);};
      F yr[5]={.20f,.36f,.50f,.65f,.80f};for(int i=0;i<5;i++){F gg=ss(yr[i]+.01f,yr[i]+.20f,sg);V2 p=bez(yr[i]);F yo=i%2?-1:1;if(i%2==0)yaprakcik(p,-PI/2+yo*.95f+.06f*sin(t*2+i),74-i*7,gg);else dal(p,-PI/2+yo*.8f,120-i*9,0,gg);if(i==2)yaprakcik(p,-PI/2-1.05f,56,gg*.95f);}
      const int n=130;vector<V2>c;vector<F>w;for(int i=0;i<n;i++){F s=i/(n-1.f);c.push_back(bez(s*sg));w.push_back((5.6f-2.9f*s)*(.35f+.65f*sg));}
      ciz(serit(c,w,9),n,9,[&](F s,F u,V2 nn,V2 pp)->Renk{F d=(nn.x*ISIK.x+nn.y*ISIK.y)*u;V3 c=mx(rgb(98,116,52),rgb(140,152,76),s*sg)*(.86f+.42f*d);c=c+V3{.22f,.2f,.1f}*pow(max(0.f,d),3);return{c,erit(s*sg,pp,ss(1268,1190,pp.y))};},3);
      if(sc>0)for(int i=0;i<90;i++){F s=hs(i,5);F q=sc*1.3f-hs(i,6)*.5f-s*.1f;if(q<=0||q>1)continue;V2 p=bez(s);nokta(p.x+30*(hs(i,7)-.5f)+50*q*(hs(i,8)-.35f),p.y-70*q*hs(i,9),2.2f+2*hs(i,3),{1,.78f,.42f},.55f*sin(PI*q));}}
    // logonun iki yarısı
    F duz=ss(4.15f,5.05f,t);F g0=(t-2.12f)/1.80f;auto eg=[](F x){x=cl(x);return x*x*(3-2*x)*.5f+.5f*x;};
    if(t<5.1f){yarim(0,eg(g0),t,duz);yarim(1,eg(g0-.03f)*1.0f,t,duz);}
    // çiy damlası
    {F b=ss(3.35f,3.95f,t),d=t-4.02f;V2 p={540,LY(604)+4};F r=8.5f*b;bool var=b>0;if(d>0){p.y+=.5f*3950*d*d*1.0f;}else p.y+=b*6;if(p.y>1812)var=false;if(var){F uz=1+min(.7f,max(0.f,d)*1.6f);int R=r*uz+3;vector<V3>es;int bx=p.x,by=p.y;for(int j=-R;j<=R;j++)for(int i=-R;i<=R;i++){int X=bx+i,Y1=by+j;if(X<0||Y1<0||X>=W||Y1>=H)continue;F u=(X-p.x)/r,v=(Y1-p.y)/(r*uz);if(v<0)u*=1+.55f*v*v;F q=u*u+v*v;F a=ss(1.15f,.85f,q);if(a<=0)continue;V3 c=im[cl(by-j*1.5f,0,H-1)*1.f<0?0:(int)cl(by-j*1.5f,0,H-1)*W+(int)cl(bx-i*1.5f,0,W-1)];c=c*(.72f+.30f*v)+V3{.10f,.09f,.08f};F h=exp(-((u+.35f)*(u+.35f)+(v+.4f)*(v+.4f))*16);c=c+V3{1,1,.96f}*h+V3{.3f,.26f,.2f}*(ss(.45f,.95f,q)*max(0.f,v));im[Y1*W+X]=mx(im[Y1*W+X],c,a*.95f);}}
      if(dt>0&&dt<.55f)for(int i=0;i<16;i++){F an=-PI*(.1f+.8f*hs(i,40)),v=130+190*hs(i,41);F x=540+cos(an)*v*dt*1.1f,y=1808+sin(an)*v*dt*1.5f+520*dt*dt;if(y<1816)nokta(x,y,1.8f+1.6f*hs(i,42),{1,.93f,.88f},.8f*(1-dt/.55f));}}
    // yazı ve düz logo
    F gm=exp(-pow((t-3.98f)/.34f,2));
    #pragma omp parallel for
    for(int y=170;y<960;y++)for(int x=0;x<W;x++){F m[6];smp<6>(lg.data(),2160,2000,x*2+.5f,y*2+.5f,m);V3&o=im[y*W+x];
      if(m[0]>0){if(t>=4.95f)o=mx(o,ZEY,m[0]*ss(4.95f,5.1f,t));F bd=(x*.8f+y*.6f)-(260+(t-3.75f)*980);em[y*W+x]=em[y*W+x]+V3{.36f,.27f,.15f}*(m[0]*exp(-bd*bd/5200)*ss(3.7,3.9,t));}
      if(t>3.8f&&y>600){// BEVIRA: her harf kendi yaprağından yayılan pigment
        F fx=(fbm(x*.022f,y*.022f,3)-.44f),fy=(fbm(x*.022f+40,y*.022f,3)-.44f);
        if(y<770){int h=0;F e=1e9;for(int i=0;i<6;i++)if(fabs(x-hx[i])<e){e=fabs(x-hx[i]);h=i;}F p=(t-(3.74f+.13f*h))/1.05f;if(p>0){F ak=(1-ss(.25f,.9f,p))*13;F n[6];smp<6>(lg.data(),2160,2000,(x+fx*ak)*2+.5f,(y+fy*ak)*2+.5f,n);F D=sqrt(pow(x-hx[h],2)+pow((y-hy)*1.1f,2))/72+fx*1.5f+.25f;F r=(1-pow(1-cl(p),1.8f))*2.0f;F a=ss(0,.30f,r-D);F is=1-ss(.1f,.75f,r-D);V3 c=mx(BOR,rgb(206,74,112),is*(1-ss(.7f,1,p)));o=mx(o,c,lp(n[1],m[1],ss(.8f,1,p))*a);}}
        else if(y<840){F p=(t-4.86f)/.85f;if(p>0){F D=fabs(x-540)/205+fx*.7f+.15f;F r=p*1.75f;F a=ss(0,.35f,r-D);F ak=(1-ss(.2f,.9f,r-D))*12;F n[6];smp<6>(lg.data(),2160,2000,(x+fx*ak)*2+.5f,(y+fy*ak)*2+.5f,n);V3 c=mx(BOR,rgb(196,80,104),1-ss(.1f,.7f,r-D));o=mx(o,c,n[2]*a);
            F li=ss(0,30,(250+190*s5(5.1f,6.1f,t))-fabs(x-540));o=mx(o,BOR,m[3]*li*ss(5.1f,5.3f,t));}}
        else{F p=(t-6.42f)/1.55f;if(p>0){F D=(x-240)/600.f;F a=ss(0,.22f,p*1.25f-D);F ky=(1-a)*9;F n[6];smp<6>(lg.data(),2160,2000,x*2+.5f,(y-ky)*2+.5f,n);o=mx(o,BOR,n[4]*a);F gl=ss(8.0f,8.7f,t),ga=ss(0,.35f,(t-7.88f)/.85f-(x-700)/220.f*.65f);F nb=.86f+.14f*sin((t-8.4f)*2.6f);V3 altin=mx(BOR,rgb(150,60,12),gl);o=mx(o,altin,n[5]*ga);F bd=(x-(690+(t-8.15f)*210));em[y*W+x]=em[y*W+x]+V3{.55f,.38f,.16f}*(n[5]*ga*gl*(.0f*nb+.65f*exp(-bd*bd/420)));}}}
    }
    // Glow halesi
    {F gl=ss(7.95f,8.65f,t)*(.85f+.15f*sin((t-8.4f)*2.6f));if(gl>0){
      #pragma omp parallel for
      for(int y=780;y<1000;y++)for(int x=560;x<960;x++){F u=(x-GLX)/92.f,v=(y-886)/44.f;F k=exp(-(u*u+v*v))*gl*.42f;im[y*W+x]=mx(im[y*W+x],rgb(255,226,158),k);}}}
    if(gm>.01f)nokta(540,LY(604),95,{1,.80f,.50f},.26f*gm);
    // polen
    for(int i=0;i<150;i++){F dg=3.0f+3*hs(i,1),fz=fmod(t*(.7f+.5f*hs(i,4))+hs(i,2)*dg,dg)/dg;F x=W*(hs(i,3)*1.3f-.15f)+70*t*.35f+38*sin(t*(.6f+hs(i,5))+i),y=1500-hs(i,6)*420-fz*330;if(y<930)continue;F r=1.4f+2.4f*hs(i,7)*hs(i,8);nokta(x,y,r,{1,.84f,.52f},.62f*sin(PI*fz)*(.6f+.4f*sin(t*3+i)));}
    for(int i=0;i<46;i++){F t0=.3f+2.3f*hs(i,20),q=(t-t0)/(1.3f+.8f*hs(i,21));if(q<=0||q>=1)continue;F x=elx(t0)-10+40*hs(i,22)+90*q*(hs(i,23)-.1f)+16*sin(q*6+i),y=1130-(150+220*hs(i,24))*q*(1.4f-.4f*q);nokta(x,y,1.8f+2.6f*hs(i,25),{1,.80f,.46f},.75f*sin(PI*q));}
    // harflere dönüşen altı yaprak
    static const F BG[6][2]={{221,1264},{378,1146},{428,1290},{578,1258},{521,1478},{750,1386}};
    for(int i=0;i<6;i++){F t0=1.0f+.30f*i,tv=3.80f+.13f*i,q=(t-t0)/(tv-t0);if(q<=0||t>tv+.75f)continue;F e=cl(q);e=e*e*(3-2*e)*.75f+.25f*e;V2 a={BG[i][0],BG[i][1]-20},d={hx[i],hy},b={a.x+(i%2?-190.f:210.f),a.y-190},c={d.x+(i<3?-190.f:200.f),d.y+40-90*(i%2)};F k=1-e;V2 p=a*(k*k*k)+b*(3*k*k*e)+c*(3*k*e*e)+d*(e*e*e);F s=ss(.75f,1,q),o=ss(tv,tv+.45f,t);
      F B=lp(52,34,s)*ss(0,.10,q)*(1+.5f*sin(PI*cl(q)));petal(p,B,.55f+1.1f*sin(t*1.9f+i*2)*(1-s*.7f),.9f*sin(t*2.3f+i)*(1-s*.7f),i*1.1f+t*1.1f,mx(rgb(252,226,214),rgb(168,40,72),s),mx(rgb(236,140,172),rgb(118,16,38),s),0,1-o);}
    // serbest yapraklar
    for(int i=0;i<20;i++){F t0=.35f+hs(i,60)*7.0f-(i<4?1.2f:0),om=3.4f+1.6f*hs(i,61),q=(t-t0)/om;if(q<=0||q>=1)continue;bool on=false;F x0=on?-120:140+hs(i,62)*640,y0=on?1500+hs(i,63)*200:1110+hs(i,63)*330;F x=x0+(on?1450:330+260*hs(i,64))*q+30*sin(t*1.6f+i),y=y0-(on?160:210*hs(i,65)+60)*sin(q*2.2f)+(on?0:210*q*q)+16*sin(t*2.2f+i*1.7f);
      F B=on?150:30+26*hs(i,66);F op=ss(0,.08,q)*(1-ss(.86f,1,q));petal({x,y},B*(on?1:ss(0,.12,q)),1.2f*sin(t*(1.2f+hs(i,67))+i),1.1f*sin(t*(1.4f+hs(i,68))+i*2),i+t*(hs(i,69)-.3f)*1.6f,rgb(252,228,216),mx(rgb(238,150,180),rgb(214,92,136),hs(i,70)),on?11:0,op*(on?.8f:1));}
    // ışıma (bloom) ve bitiriş
    int w=W/4,h=H/4;vector<V3>b(w*h,V3{0,0,0}),b2(w*h);
    #pragma omp parallel for
    for(int y=0;y<h;y++)for(int x=0;x<w;x++){V3 s={0,0,0};for(int j=0;j<4;j++)for(int i=0;i<4;i++){int k=(y*4+j)*W+x*4+i;s=s+em[k];F l=(im[k].r+im[k].g+im[k].b)/3;if(y>h*.5f)s=s+im[k]*(.30f*ss(.72f,1,l));}b[y*w+x]=s*(1/16.f);}
    for(int n=0;n<3;n++){int R=3+n*3;for(int d=0;d<2;d++){
      #pragma omp parallel for
      for(int y=0;y<h;y++)for(int x=0;x<w;x++){V3 s={0,0,0};for(int r=-R;r<=R;r++){int X=d?x:cl(x+r,0,w-1),Y1=d?cl(y+r,0,h-1):y;s=s+b[Y1*w+X];}b2[y*w+x]=s*(1.f/(2*R+1));}swap(b,b2);}}
    #pragma omp parallel for
    for(int y=0;y<H;y++)for(int x=0;x<W;x++){F X=cl((x-1.5f)/4,0,w-1.001f),Y1=cl((y-1.5f)/4,0,h-1.001f);int a=X,c=Y1;F u=X-a,v=Y1-c;V3 B=(b[c*w+a]*(1-u)+b[c*w+a+1]*u)*(1-v)+(b[(c+1)*w+a]*(1-u)+b[(c+1)*w+a+1]*u)*v;V3 o=im[y*W+x]+em[y*W+x]*.8f+B*.85f;
      F vx=(x-540)/540.f,vy=(y-960)/960.f;F vg=1-.10f*ss(.6f,1.5f,sqrt(vx*vx+vy*vy))*(y>900?1:.35f);F gr=(hs(x+fr*131,y+fr*57)-.5f)*.010f;U8*p=&out[(y*W+x)*3];F q[3]={o.r*vg+gr,o.g*vg+gr,o.b*vg+gr};if(t>4.9f&&y>170&&y<845){F m[6];smp<6>(lg.data(),2160,2000,x*2+.5f,y*2+.5f,m);F k0=ss(5.1f,5.9f,t);F k1=m[0]*k0,k2=max(m[1],max(m[2],m[3]))*ss(6.0f,6.6f,t);V3 z0=mx({q[0],q[1],q[2]},ZEY,k1);z0=mx(z0,BOR,k2);q[0]=z0.r;q[1]=z0.g;q[2]=z0.b;}
      for(int k=0;k<3;k++){F e=q[k];if(e>.94f)e=.94f+.06f*(1-exp(-(e-.94f)/.06f));p[k]=cl(e)*255+.5f;}}
    fwrite(out.data(),1,out.size(),stdout);fflush(stdout);}
}
