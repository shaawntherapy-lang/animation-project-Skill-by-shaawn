# hızlandırma: yavaş değişen alanlar (kamera, rüzgâr, su, gürültü) 4 piksellik ızgarada hesaplanıp ara değerle alınır; doku yine tam 4K okunur
kopuk='void figur1' in s
s=s.replace('#include <functional>\n','#include <functional>\n#include <malloc.h>\n',1)
IZG='''
template<int N,class Fn>struct Izgara{static const int A=2;int w=W/A+2,h=H/A+2;vector<f>g;Izgara(Fn fn):g(size_t(w)*h*N){for(int j=0;j<h;j++)for(int i=0;i<w;i++)fn((i-.5f)*A+0.f,(j-.5f)*A+0.f,&g[(size_t(j)*w+i)*N]);}
 inline void operator()(f x,f y,f*o)const{f X=(x+.5f)/A+.5f,Y=(y+.5f)/A+.5f;int i=X,j=Y;f p=X-i,q=Y-j,a=(1-p)*(1-q),b=p*(1-q),c=(1-p)*q,d=p*q;const f*P=&g[(size_t(j)*w+i)*N],*R=P+w*N;for(int k=0;k<N;k++)o[k]=P[k]*a+P[k+N]*b+R[k]*c+R[k+N]*d;}};
template<int N,class Fn>Izgara<N,Fn>izgara(Fn fn){return Izgara<N,Fn>(fn);}
template<class Fn>struct Yum{static const int A=4;int w=W/A+2,h=H/A+2;vector<f>g;Yum(Fn fn):g(size_t(w)*h){for(int j=0;j<h;j++)for(int i=0;i<w;i++)g[size_t(j)*w+i]=fn(f(i*A-A/2),f(j*A-A/2));}
 inline f operator()(f x,f y)const{f X=(x+A/2)/A,Y=(y+A/2)/A;int i=X,j=Y;f p=X-i,q=Y-j;const f*P=&g[size_t(j)*w+i];return mx(mx(P[0],P[1],p),mx(P[w],P[w+1],p),q);}};
template<class Fn>Yum<Fn>yum(Fn fn){return Yum<Fn>(fn);}
'''
a=s.index('V zemin('); b=s.index('\n',s.index('void sahne(Fr&F,const Sahne&S'))
z=s[a:b]
if kopuk:
    i=z.index(' V c;\n'); on=z[:i].replace('V zemin(const Sahne&S,f x,f y,f t){','void zeminK(const Sahne&S,f x,f y,f t,f*o){')
    yeni=on+''' if(sk>.02f){f fx=(u-.5f)*.55f+(fb(u*6,v*6,3,9)-.45f)*.35f+.10f,fy=(v-.72f)*.42f+(fb(u*6+9,v*6,3,10)-.45f)*.3f;f am=.0088f*sk*(t-S.t0);u-=fx*am;v-=fy*am;}
 f gx,gy;o[0]=u;o[1]=v;o[2]=su;o[3]=su>.01f&&S.id>=S6&&S.rcx>=0?halka(u-S.rcx,(v-S.rcy)*1.78f/.36f,S.rt,gx,gy)*su:0;}
void sahne(Fr&F,const Sahne&S,f t){const Res&r=R[S.id];auto Z=izgara<4>([&](f x,f y,f*o){zeminK(S,x,y,t,o);});const bool pr=S.id==S3||S.id==S1;TUM{f o[4];Z(x,y,o);f u=o[0],v=o[1],su=o[2],h=o[3];V c=r.al(u,v,0);if(S.kar>0)c=mx(c,R[S5G].al(u,v,0),S.kar);
 if(h!=0){c=scr(c,V(.75,.9,1)*cl(h*.32f));c=c*(1-.18f*cl(-h));}
 if(pr&&su>.3f){f g=ns(u*230+t*.5f,v*900,12)*(.5f+.5f*sinf(t*3+floorf(v*900)*1.7f+floorf(u*60)));c=c+V(1,1,.95)*(ss(.80f,.97f,g)*.30f*su);}
 F.at(xi,yi)=c;}}'''
else:
    i=z.index(' V c=r.al(u-fx*am'); on=z[:i].replace('V zemin(const Sahne&S,f x,f y,f t){','void zeminK(const Sahne&S,f x,f y,f t,f*o){')
    j=z.index(' if(S.id==A1&&S.sg>0)'); son=z[j:z.index(' return c;}')].replace('r.al(u,v,1)','r.al(u,v,0)')
    yeni=on+''' o[0]=u-fx*am;o[1]=v-fy*am;o[2]=u0;o[3]=v0;o[4]=sk;o[5]=su;o[6]=S.id2>=0&&S.id!=C1?cl(S.mk(u0,v0,V())):0;}
void sahne(Fr&F,const Sahne&S,f t){const Res&r=R[S.id];auto Z=izgara<7>([&](f x,f y,f*o){zeminK(S,x,y,t,o);});TUM{f o[7];Z(x,y,o);f u=o[0],v=o[1],u0=o[2],v0=o[3],sk=o[4],su=o[5];V c=r.al(u,v,0);
 if(S.id2>=0){f m=S.id==C1?cl(S.mk(u0,v0,c)):o[6];if(m>0)c=mx(c,R[S.id2].al(u,v,0),m);}
'''+son+' F.at(xi,yi)=c;}}'
s=s[:a]+IZG.lstrip('\n')+yeni+s[b:]
# bulanık katman: 2 kat küçültülüp bulanıklaşır, ara değerle geri büyür
a=s.index('void bulan('); b=s.index('// ---- volumetrik')
s=s[:a]+'''void bulan(vector<f>&p,int PWx,int PHx,int ch,int rad){if(rad<1)return;static vector<f>q;q.resize(p.size());f k=1.f/(2*rad+1);for(int gec=0;gec<2;gec++){
  for(int y=0;y<PHx;y++){f*pp=&p[size_t(y)*PWx*ch],*qq=&q[size_t(y)*PWx*ch];f s[4]={0,0,0,0};auto X=[&](int x){return pp+min(max(x,0),PWx-1)*ch;};for(int x=-rad;x<=rad;x++)for(int c=0;c<4;c++)s[c]+=X(x)[c];for(int x=0;x<PWx;x++){f*A=X(x+rad+1),*B=X(x-rad);for(int c=0;c<4;c++){qq[x*4+c]=s[c]*k;s[c]+=A[c]-B[c];}}}
  vector<f>s(PWx*ch,0.f);auto QQ=[&](int y){return &q[size_t(min(max(y,0),PHx-1))*PWx*ch];};for(int y=-rad;y<=rad;y++){f*a=QQ(y);for(int i=0;i<PWx*ch;i++)s[i]+=a[i];}for(int y=0;y<PHx;y++){f*o=&p[size_t(y)*PWx*ch];f*a=QQ(y+rad+1),*b=QQ(y-rad);for(int i=0;i<PWx*ch;i++){o[i]=s[i]*k;s[i]+=a[i]-b[i];}}}}
void bas(Fr&F,Kat&K,int bl,f op=1){
 if(bl<=0){for(size_t i=0;i<size_t(PW)*PH;i++){f a=K.p[i*4+3];if(a<.002f)continue;F.c[i]=mx(F.c[i],V(K.p[i*4],K.p[i*4+1],K.p[i*4+2]),a*op);}return;}
 static vector<f>h;h.resize(size_t(W)*H*4);const f kq=1.f/(Q*Q);for(int y=0;y<H;y++)for(int x=0;x<W;x++){f*o=&h[(size_t(y)*W+x)*4];o[0]=o[1]=o[2]=o[3]=0;for(int j=0;j<Q;j++)for(int i=0;i<Q;i++){const f*p=&K.p[(size_t(y*Q+j)*PW+x*Q+i)*4];if(p[3]>0)for(int c=0;c<4;c++)o[c]+=p[c]*kq;}}
 bulan(h,W,H,4,bl);TUM{f X=cl(x,0,W-1.001f),Y=cl(y,0,H-1.001f);int i=X,j=Y;f p=X-i,q=Y-j;const f*A=&h[(size_t(j)*W+i)*4],*B=A+W*4;f c[4];if(A[3]+A[7]+B[3]+B[7]<.004f)continue;for(int k=0;k<4;k++)c[k]=mx(mx(A[k],A[k+4],p),mx(B[k],B[k+4],p),q);V&o=F.at(xi,yi);o=o*(1-c[3]*op)+V(c[0],c[1],c[2])*op;}}
'''+s[b:]
def once(a,b): d(a,b,1)
if kopuk:
    once('if(w>0)TUM{f n=fb(x*.0032f,y*.0032f-t*.12f,4,61),l=fb(x*.0032f-.05f,y*.0032f-.06f-t*.12f,4,61);','if(w>0){auto N1=yum([&](f x,f y){return fb(x*.0032f,y*.0032f-t*.12f,4,61);});auto N2=yum([&](f x,f y){return fb(x*.0032f-.05f,y*.0032f-.06f-t*.12f,4,61);});TUM{f n=N1(x,y),l=N2(x,y);')
    once('o=mx(o,c,ss(0,.35f,w*1.35f-n*.6f));}','o=mx(o,c,ss(0,.35f,w*1.35f-n*.6f));}}')
    a=s.index('   TUM{f u=((x+.5f)/W-S.k.ax)'); b=s.index('} // yumuşak bulut',a)
    s=s[:a]+'''   {auto Gk=yum([&](f x,f y){f v=((y+.5f)/H-S.k.ay)/S.k.z+S.k.v,u=((x+.5f)/W-S.k.ax)/S.k.z+S.k.u;f g=ss(.44f,.52f,v);if(g<=0)return 0.f;f per=1/(.25f+(v-.44f)*2.2f);f n=fb(u*2.3f*per-t*.23f,v*5.5f*per*.7f+t*.05f,4,81);return ss(.42f,.64f,n)*g*.85f*ss(.44f,.62f,v);});
   TUM{f v=((y+.5f)/H-S.k.ay)/S.k.z+S.k.v;if(v<=.44f)continue;V&o=F.at(xi,yi);o=o*mx(V(1.05,1.04,1.0),V(.58,.69,.78),Gk(x,y));}'''+s[b:]
    once('TUM{f n=fb(x*.0022f,y*.0022f+t*.05f,3,77);','auto N1=yum([&](f x,f y){return fb(x*.0022f,y*.0022f+t*.05f,3,77);});TUM{f n=N1(x,y);')
    # kol gölgesi ızgarada
    a=s.index('const int M=16;TUM{'); b=s.index('\n',a)
    s=s[:a]+'''const int M=16;auto Gz=yum([&](f x,f y){f u=((x+.5f)/W-k.ax)/k.z+k.u,v=((y+.5f)/H-k.ay)/k.z+k.v;f X=u*756,Y=v*1344;if(X<40||X>580||Y<660)return 0.f;X+=k.px*d*756;Y+=k.py*d*1344;ters(X,Y);f s=0,c[4];for(int i=0;i<M;i++){f a=i*2.4f,r=9*sqrtf((i+.5f)/M);if(L.al(X+cosf(a)*r,Y+sinf(a)*r,c))s+=c[3];}return s/M;});
 TUM{f g=Gz(x,y);if(g<.002f)continue;f u=((x+.5f)/W-k.ax)/k.z+k.u,v=((y+.5f)/H-k.ay)/k.z+k.v;f kp=R[S.id].hr(u+k.px*.6f,v+k.py*.6f,1);V&o=F.at(xi,yi);o=o*mx(V(1),V(.52,.36,.40),g*op*kp);}}'''+s[b:]
    once('f X=u*756,Y=v*1344;ters(X,Y);f c[4];if(!L.al(X,Y,c))continue;V&o','f X=u*756,Y=v*1344;if(X<KB[0]||X>KB[1]||Y<KB[2]||Y>KB[3])continue;ters(X,Y);f c[4];if(!L.al(X,Y,c))continue;V&o')
    s=s.replace('void kolCiz(','static f KB[4]={-1e9,1e9,-1e9,1e9};\nvoid kolCiz(',1)
    once('for(int yn=0;yn<2;yn++)for(int i=bas0;i<3;i++)if(i==bas0||o[i]>0)kolCiz(','for(int yn=0;yn<2;yn++)for(int i=bas0;i<3;i++)if(KB[0]=130,KB[1]=640,KB[2]=yn?600:760,KB[3]=yn?1220:1380,i==bas0||o[i]>0)kolCiz(')
    once('    if(q>1.7f){f hx=ex','    KB[0]=KB[2]=-1e9;KB[1]=KB[3]=1e9;\n    if(q>1.7f){f hx=ex')
else:
    once('TUM{f d=hypotf(x-540.f,(y-985.f)*.80f)/1000,n=fb(x*.0045f,y*.0045f-t*.2f,3,79);','auto N1=yum([&](f x,f y){return fb(x*.0045f,y*.0045f-t*.2f,3,79);});TUM{f d=hypotf(x-540.f,(y-985.f)*.80f)/1000,n=N1(x,y);')
    once('ku=.5f+.0008f*(t-18.2f);TUM{V&o','ku=.5f+.0008f*(t-18.2f);auto N1=yum([&](f x,f y){return fb(x*.0030f,y*.0030f+t*.06f,3,77);});TUM{V&o')
    once('n=fb(x*.0030f,y*.0030f+t*.06f,3,77)','n=N1(x,y)')
once('int main(int n,char**a){','int main(int n,char**a){mallopt(M_MMAP_THRESHOLD,1<<30);mallopt(M_TRIM_THRESHOLD,2000000000);mallopt(M_TOP_PAD,64<<20);')

if '/*KB1*/' in s: s=s.replace('/*KB1*/','KB[0]=480;KB[1]=640;KB[2]=870;KB[3]=1110;').replace('/*KB0*/','KB[0]=KB[2]=-1e9;KB[1]=KB[3]=1e9;')
