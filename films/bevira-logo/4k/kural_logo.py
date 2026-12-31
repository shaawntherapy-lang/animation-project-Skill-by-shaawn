d("const int W=1080,H=1920;","""#ifndef Q
#define Q 2
#endif
const int W=1080,H=1920,PW=W*Q,PH=H*Q;
#define DY(a,b) for(int yi=max(0,(int)floorf((a)*Q)),yE=min(PH-1,(int)ceilf((b)*Q+Q-1));yi<=yE;yi++)if(const float y=(yi+.5f)/Q-.5f;true)
#define DX(a,b) for(int xi=max(0,(int)floorf((a)*Q)),xE=min(PW-1,(int)ceilf((b)*Q+Q-1));xi<=xE;xi++)if(const float x=(xi+.5f)/Q-.5f;true)
#define PI_ ((size_t)yi*PW+xi)
#define TUM DY(0,H-1)DX(0,W-1)
""")
d("im(W*H),em(W*H)","im((size_t)PW*PH),em((size_t)PW*PH)")
d("{int R=ceil(r*3);for(int j=max(0,(int)y-R);j<=min(H-1,(int)y+R);j++)for(int i=max(0,(int)x-R);i<=min(W-1,(int)x+R);i++){F d=((i-x)*(i-x)+(j-y)*(j-y))/(r*r);F k=a*exp(-d*1.4f);if(k>.002f)em[j*W+i]=em[j*W+i]+c*k;}}","{const F X0=x,Y0=y;DY(Y0-r*3,Y0+r*3)DX(X0-r*3,X0+r*3){F d=((x-X0)*(x-X0)+(y-Y0)*(y-Y0))/(r*r);F k=a*exp(-d*1.4f);if(k>.002f)em[PI_]=em[PI_]+c*k;}}")
# üçgen ağ: SS yalnız kenar yumuşatma
d("int w=x1-x0,h=y1-y0;if(w<=0||h<=0||w>1300||h>2100)return;","int w=(x1-x0)*Q,h=(y1-y0)*Q;if(w<=0||h<=0||w>1300*Q||h>2100*Q)return;if(Q>1)SS=2;blur*=Q;const F SQ=SS*Q;")
d("F ax=(A.p.x-x0)*SS,ay=(A.p.y-y0)*SS,bx=(B.p.x-x0)*SS,by=(B.p.y-y0)*SS,cx=(C.p.x-x0)*SS,cy=(C.p.y-y0)*SS;","F ax=(A.p.x-x0)*SQ,ay=(A.p.y-y0)*SQ,bx=(B.p.x-x0)*SQ,by=(B.p.y-y0)*SQ,cx=(C.p.x-x0)*SQ,cy=(C.p.y-y0)*SQ;")
d("int Y=y+(int)y0;if(Y<0||Y>=H)continue;for(int x=0;x<w;x++){int X=x+(int)x0;if(X<0||X>=W)continue;","int Y=y+(int)y0*Q;if(Y<0||Y>=PH)continue;for(int x=0;x<w;x++){int X=x+(int)x0*Q;if(X<0||X>=PW)continue;")
d("V3&o=im[Y*W+X];o=o*(1-a)+V3","V3&o=im[(size_t)Y*PW+X];o=o*(1-a)+V3")
d("vector<U8>out(W*H*3);","vector<U8>out((size_t)PW*PH*3);"); d("F t=fr/60.f;","F t=fr/120.f;")
d("for(int y=0;y<H;y++)for(int x=0;x<W;x++){F A[4];","TUM{F A[4];"); d("(q.x-dx)*2,(q.y-dy)*2,c)","(q.x-dx)*2+.5f,(q.y-dy)*2+.5f,c)")
d("em[y*W+x]=em[y*W+x]+V3{.22f","em[PI_]=em[PI_]+V3{.22f"); d("im[y*W+x]=o;}","im[PI_]=o;}")
d("for(int y=880;y<1420;y++)for(int x=0;x<W;x++){auto al2","DY(880,1419)DX(0,W-1){auto al2"); d("q.x*2,q.y*2-1640,r)","q.x*2+.5f,q.y*2-1639.5f,r)")
d("im[y*W+x]=im[y*W+x]*V3{1-.20f*q","im[PI_]=im[PI_]*V3{1-.20f*q"); d("im[y*W+x]=im[y*W+x]*(1-r[3])+c*r[3]","im[PI_]=im[PI_]*(1-r[3])+c*r[3]")
# çiy damlası
d("int R=r*uz+3;vector<V3>es;int bx=p.x,by=p.y;for(int j=-R;j<=R;j++)for(int i=-R;i<=R;i++){int X=bx+i,Y1=by+j;if(X<0||Y1<0||X>=W||Y1>=H)continue;F u=(X-p.x)/r,v=(Y1-p.y)/(r*uz);","F R=r*uz+3;DY(p.y-R,p.y+R)DX(p.x-R,p.x+R){F i=x-p.x,j=y-p.y;F u=i/r,v=j/(r*uz);")
import re as _r
a=s.index("V3 c=im[cl(by-j*1.5f"); b=s.index(";c=c*(.72f+.30f*v)"); s=s[:a]+"V3 c=im[(size_t)(cl(p.y-j*1.5f,0,H-1)*Q)*PW+(size_t)(cl(p.x-i*1.5f,0,W-1)*Q)]"+s[b:]
d("im[Y1*W+X]=mx(im[Y1*W+X],c,a*.95f)","im[PI_]=mx(im[PI_],c,a*.95f)")
d("for(int y=170;y<960;y++)for(int x=0;x<W;x++){F m[6];","DY(170,959)DX(0,W-1){F m[6];"); d("V3&o=im[y*W+x];\n","V3&o=im[PI_];\n")
s=s.replace("em[y*W+x]=em[y*W+x]","em[PI_]=em[PI_]").replace("im[y*W+x]=mx(im[y*W+x]","im[PI_]=mx(im[PI_]")
d("for(int y=780;y<1000;y++)for(int x=560;x<960;x++)","DY(780,999)DX(560,959)")
d("for(int j=0;j<4;j++)for(int i=0;i<4;i++){int k=(y*4+j)*W+x*4+i;","for(int j=0;j<4*Q;j++)for(int i=0;i<4*Q;i++){size_t k=(size_t)(y*4*Q+j)*PW+x*4*Q+i;"); d("b[y*w+x]=s*(1/16.f)","b[y*w+x]=s*(1/16.f/Q/Q)")
d("for(int y=0;y<H;y++)for(int x=0;x<W;x++){F X=cl((x-1.5f)/4","TUM{F X=cl((x-1.5f)/4"); d("V3 o=im[y*W+x]+em[y*W+x]*.8f","V3 o=im[PI_]+em[PI_]*.8f")
d("hs(x+fr*131,y+fr*57)","hs(xi+fr*131,yi+fr*57)"); d("&out[(y*W+x)*3]","&out[PI_*3]")
