d("#include <functional>\n","#include <functional>\n#include <sys/mman.h>\n#include <fcntl.h>\n#include <unistd.h>\n")
d("const int W=1080,H=1920,MW=540,MH=960;","""#ifndef Q
#define Q 2
#endif
const int W=1080,H=1920,MW=540,MH=960,PW=W*Q,PH=H*Q; // W,H mantıksal; PW,PH gerçek piksel
#define DY(a,b) for(int yi=max(0,(int)floorf((a)*Q)),yE=min(PH-1,(int)ceilf((b)*Q+Q-1));yi<=yE;yi++)if(const float y=(yi+.5f)/Q-.5f;true)
#define DX(a,b) for(int xi=max(0,(int)floorf((a)*Q)),xE=min(PW-1,(int)ceilf((b)*Q+Q-1));xi<=xE;xi++)if(const float x=(xi+.5f)/Q-.5f;true)
#define TUM DY(0,H-1)DX(0,W-1)
template<class T>const T*esle(const string&ad,size_t n){int fd=open(ad.c_str(),O_RDONLY);if(fd<0||(size_t)lseek(fd,0,SEEK_END)!=n*sizeof(T)){fprintf(stderr,"yok %s\\n",ad.c_str());exit(1);}void*p=mmap(0,n*sizeof(T),PROT_READ,MAP_SHARED,fd,0);close(fd);return(const T*)p;}""")
d('struct Res{vector<unsigned char>a[2];vector<f>m;','struct Res{const unsigned char*a[2];vector<f>m;')
s=re.sub(r'a\[l\]\.resize\(size_t\(w\)\*h\*3\);FILE\*F=.*?fclose\(F\);\}\n','a[l]=esle<unsigned char>("veri/"+s+".l"+to_string(l),size_t(w)*h*3);}\n',s,count=1,flags=re.S)
d('const unsigned char*t=a[l].data();','const unsigned char*t=a[l];')
d('struct Fr{vector<V>c;Fr():c(W*H){}V&at(int x,int y){return c[y*W+x];}','struct Fr{vector<V>c;Fr():c(size_t(PW)*PH){}V&at(int x,int y){return c[size_t(y)*PW+x];}')
d('V s(f x,f y)const{x=cl(x,0,W-1.001f);y=cl(y,0,H-1.001f);','V s(f x,f y)const{x=cl((x+.5f)*Q-.5f,0,PW-1.001f);y=cl((y+.5f)*Q-.5f,0,PH-1.001f);')
d('const V*A=&c[j*W+i];return mx(mx(A[0],A[1],p),mx(A[W],A[W+1],p),q);','const V*A=&c[size_t(j)*PW+i];return mx(mx(A[0],A[1],p),mx(A[PW],A[PW+1],p),q);')
d('int L=k.z>1.35f?0:1;','const int L=0;')
d('for(int y=0;y<H;y++)for(int x=0;x<W;x++)F.at(x,y)=zemin','TUM F.at(xi,yi)=zemin')
# figür: kot pantolon dalgalanmaz, yalnız saç ucu
d('for(int y=max(0,(int)y0);y<min(H,(int)y1);y++)for(int x=max(0,(int)x0);x<min(W,(int)x1);x++){f u=((x+.5f)/W-k.ax)','DY(y0,y1)DX(x0,x1){f u=((x+.5f)/W-k.ax)')
d('V&c=F.at(x,y);if(glg)','V&c=F.at(xi,yi);if(glg)')
s=re.sub(r'f b=ss\(\.79f,\.875f,v\).*?v\+=kd\*\.003f\*sinf\(t\*3\.6f\+u\*70\);','f h=ss(.685f,.742f,v)*ss(.775f,.750f,v)*ss(.640f,.690f,u);u+=h*(.0055f*sinf(t*2.3f+v*46)+.0015f*sinf(t*3.7f+v*90));',s,count=1,flags=re.S)
d('r.al(u,v,k.z>1.35f?0:1)','r.al(u,v,0)')
# kabarcık
d('int x0=max(0,(int)(cx-gr)),x1=min(W-1,(int)(cx+gr)),y0=max(0,(int)(cy-gr)),y1=min(H-1,(int)(cy+gr));\n','\n')
d('for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){f dx=(x+.5f-cx)/r*wob','DY(cy-gr,cy+gr)DX(cx-gr,cx+gr){f dx=(x+.5f-cx)/r*wob')
d('e=cl((1-d)*r+.5f)','e=cl((1-d)*r*Q+.5f)')
d('V c=F.at(x,y);f kr','V c=F.at(xi,yi);f kr'); d('F.at(x,y)=mx(c,o,e*al);','F.at(xi,yi)=mx(c,o,e*al);')
# nokta, gölge
d('int x0=max(0,(int)(cx-r*3)),x1=min(W-1,(int)(cx+r*3)),y0=max(0,(int)(cy-r*3)),y1=min(H-1,(int)(cy+r*3));for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++)','DY(cy-r*3,cy+r*3)DX(cx-r*3,cx+r*3)')
d('V&p=F.at(x,y);p=scr','V&p=F.at(xi,yi);p=scr')
d('int x0=max(0,(int)(cx-rx*2.2f)),x1=min(W-1,(int)(cx+rx*2.2f)),y0=max(0,(int)(cy-ry*2.2f)),y1=min(H-1,(int)(cy+ry*2.2f));for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++)','DY(cy-ry*2.2f,cy+ry*2.2f)DX(cx-rx*2.2f,cx+rx*2.2f)')
d('V&p=F.at(x,y);p=p*mx','V&p=F.at(xi,yi);p=p*mx')
# katman
d('Kat():p(size_t(W)*H*4,0.f){}','Kat():p(size_t(PW)*PH*4,0.f){}')
d('if(x<0||y<0||x>=W||y>=H||a<=0)return;f*q=&p[(size_t(y)*W+x)*4];','if(x<0||y<0||x>=PW||y>=PH||a<=0)return;f*q=&p[(size_t(y)*PW+x)*4];')
d('int x0=max(0,(int)(min(ax,bx)-m)),x1=min(W-1,(int)(max(ax,bx)+m)),y0=max(0,(int)(min(ay,by)-m)),y1=min(H-1,(int)(max(ay,by)+m));','')
d('for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){f px=x+.5f-ax','DY(min(ay,by)-m,max(ay,by)+m)DX(min(ax,bx)-m,max(ax,bx)+m){f px=x+.5f-ax')
d('e=cl(r-d+.5f)','e=cl((r-d)*Q+.5f)'); d('K.koy(x,y,cc,e)','K.koy(xi,yi,cc,e)')
d('int x0=max(0,(int)(cx-L-3)),x1=min(W-1,(int)(cx+L+3)),y0=max(0,(int)(cy-L-3)),y1=min(H-1,(int)(cy+L+3));','')
d('for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){f px=x+.5f-cx','DY(cy-L-3,cy+L+3)DX(cx-L-3,cx+L+3){f px=x+.5f-cx')
d('f e=cl(wd-fabsf(q)+.5f)','f e=cl((wd-fabsf(q))*Q+.5f)'); d('K.koy(x,y,c,e)','K.koy(xi,yi,c,e)')
a=s.index('void bulan('); b=s.index('// ---- volumetrik'); k=s[a:b]; k=re.sub(r'\bW\b','PW',k); k=re.sub(r'\bH\b','PH',k); k=k.replace('if(rad<1)return;','if(rad<1)return;rad*=Q;').replace('for(int i=0;i<PW*PH;i++)','for(size_t i=0;i<size_t(PW)*PH;i++)'); s=s[:a]+k+s[b:]
d('V c=F.at(x*q+3,y*q+3)','V c=F.at((x*q+3)*Q,(y*q+3)*Q)')
d('for(int y=0;y<H;y++)for(int x=0;x<W;x++){f fx=cl((x+.5f)/q-.5f','TUM{f fx=cl((x+.5f)/q-.5f',2)
d('V&c=F.at(x,y);c=scr(c,renk*v)','V&c=F.at(xi,yi);c=scr(c,renk*v)'); d('V&c=F.at(x,y);c=scr(c,v*guc)','V&c=F.at(xi,yi);c=scr(c,v*guc)')
d('for(int j=0;j<q;j+=2)for(int i=0;i<q;i+=2)s=s+F.at(x*q+i,y*q+j);s=s*.25f;','for(int j=0;j<q*Q;j+=2)for(int i=0;i<q*Q;i+=2)s=s+F.at(x*q*Q+i,y*q*Q+j);s=s*(4.f/(q*Q*q*Q));')
# yazı dokuları 2 kat
d('T.resize(1080*420*5)','T.resize(size_t(2160)*840*5)')
d('int oy=roundf(y0+(1-eo(a))*26);for(int y=0;y<420;y++){int Y=y+oy;if(Y<0||Y>=H)continue;for(int x=0;x<W;x++){f*p=&T[(y*1080+x)*5];','int oy=roundf((y0+(1-eo(a))*26)*Q);for(int y=0;y<420*Q;y++){int Y=y+oy;if(Y<0||Y>=PH)continue;for(int x=0;x<PW;x++){f*p=&T[(size_t(y*2/Q)*2160+x*2/Q)*5];')
d('(a*1.7f-x/1080.f*.7f)','(a*1.7f-x/(f)PW*.7f)')
a=s.find('// ---- köpük: yükseklik'); b=s.index('void urunCiz(')
if a>0: s=s[:a]+s[b:]
# ürün 2 kat doku
d('int x0=max(0,(int)(cx-w*.5f-14)),x1=min(W-1,(int)(cx+w*.5f+14));int y0=ters?by:by-h,y1=ters?by+h:by;y0=max(0,y0-2);y1=min(H-1,y1+2);\n for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++)','f y0=(ters?by:by-h)-2,y1=(ters?by+h:by)+2;\n DY(y0,y1)DX(cx-w*.5f-14,cx+w*.5f+14)')
d('if(u<0||v<0||u>=uw-1||v>=uh-1)continue;int i=u,j=v;f p=u-i,q=v-j;f c[4];for(int k=0;k<4;k++){f*A=&UR[(j*uw+i)*4+k];c[k]=mx(mx(A[0],A[4],p),mx(A[uw*4],A[uw*4+4],p),q);}','if(u<0||v<0||u>=uw-1||v>=uh-1)continue;const int tw=uw*2;f U=cl(u*2-.5f,0,tw-1.01f),Z=cl(v*2-.5f,0,uh*2-1.01f);int i=U,j=Z;f p=U-i,q=Z-j;f c[4];for(int k=0;k<4;k++){f*A=&UR[(size_t(j)*tw+i)*4+k];c[k]=mx(mx(A[0],A[4],p),mx(A[tw*4],A[tw*4+4],p),q);}')
d('UR.resize(844*342*4)','UR.resize(844*342*16)')
d('V&o=F.at(x,y);o=mx(o,b,c[3]*al','V&o=F.at(xi,yi);o=mx(o,b,c[3]*al')
d('int x0=max(0,(int)(cx-aw*s*.5f-8)),x1=min(W-1,(int)(cx+aw*s*.5f+8)),y0=max(0,(int)(by-ah*sy-14)),y1=min(H-1,(int)by+2);\n for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++)','\n DY(by-ah*sy-14,by+2)DX(cx-aw*s*.5f-8,cx+aw*s*.5f+8)')
d('V&d=F.at(x,y);d=mx','V&d=F.at(xi,yi);d=mx')
d('f op,V ton=V(1)){for(int y=0;y<H;y++)for(int x=0;x<W;x++){','f op,V ton=V(1)){TUM{'); d('V&o=F.at(x,y);o=mx(o,V(c[0]','V&o=F.at(xi,yi);o=mx(o,V(c[0]')
if 'void figur1' in s:
    d('// ---- martılar ----','''void kolGolge(Fr&F,const Sahne&S,f d,const Kol&L,function<void(f&,f&)>ters,f op){const Kam&k=S.k;const int M=16;TUM{f u=((x+.5f)/W-k.ax)/k.z+k.u,v=((y+.5f)/H-k.ay)/k.z+k.v;f X=u*756,Y=v*1344;if(X<60||X>560||Y<680)continue;f kp=R[S.id].hr(u+k.px*.6f,v+k.py*.6f,1);if(kp<.02f)continue;X+=k.px*d*756;Y+=k.py*d*1344;ters(X,Y);f s=0,c[4];for(int i=0;i<M;i++){f a=i*2.4f,r=9*sqrtf((i+.5f)/M);if(L.al(X+cosf(a)*r,Y+sinf(a)*r,c))s+=c[3];}if(s>0){V&o=F.at(xi,yi);o=o*mx(V(1),V(.52,.36,.40),s/M*op*kp);}}}
// ---- martılar ----''')
    d('kolCiz(F,S.k,.62f,K5,Tg,.20f*(1-in),V(.35,.18,.22));','kolGolge(F,S,.62f,K5,Tg,.42f*(1-in));')
# martı
d('for(int j=Y-w-1;j<=Y+w+1;j++)for(int i=X-w-1;i<=X+w+1;i++)if(i>=0&&j>=0&&i<W&&j<H){f e=cl(w-hypotf(i+.5f-X,j+.5f-Y)+.5f);if(e>0){V&o=F.at(i,j);','DY(Y-w-1,Y+w+1)DX(X-w-1,X+w+1){f e=cl((w-hypotf(x+.5f-X,y+.5f-Y))*Q+.5f);if(e>0){V&o=F.at(xi,yi);')
# altyazı: k.w,k.h mantıksal; doku 2 kat
d('struct Kel{int w,h;','struct Kel{int w,h,tw,th;')
d('for(int y=0;y<k.h;y++)for(int x=0;x<k.w;x++){f*q=&k.p[(size_t(y)*k.w+x)*2];','for(int yt=0;yt<k.th;yt++)for(int xt=0;xt<k.tw;xt++){if(Q==1&&((yt|xt)&1))continue;f x=xt*.5f,y=yt*.5f;f*q=&k.p[(size_t(yt)*k.tw+xt)*2];')
d('int X=k.x+x,Y=roundf(k.y+y+(1-g)*8-cik*14);if(X<0||X>=W||Y<0||Y>=H)continue;','int X=roundf(k.x*Q)+xt*Q/2,Y=roundf((k.y+(1-g)*8-cik*14)*Q)+yt*Q/2;if(X<0||X>=PW||Y<0||Y>=PH)continue;')
d('for(int y=max(0,(int)(cy-k.h*.62f*z-20));y<min(H,(int)(cy+k.h*.62f*z+20));y++)for(int x=max(0,(int)(cx-R0));x<min(W,(int)(cx+R0));x++)','DY(cy-k.h*.62f*z-20,cy+k.h*.62f*z+20)DX(cx-R0,cx+R0)')
d('if(X<0||Y<0||X>=k.w-1||Y>=k.h-1)continue;int i=X,j=Y;f p=X-i,q=Y-j;f*A=&k.p[(size_t(j)*k.w+i)*2];int s=k.w*2;','if(X<0||Y<0||X>=k.w-1||Y>=k.h-1)continue;f U=X*2,Z=Y*2;int i=U,j=Z;f p=U-i,q=Z-j;f*A=&k.p[(size_t(j)*k.tw+i)*2];int s=k.tw*2;')
d('if(gl<.004f&&al<.004f)continue;V&o=F.at(x,y);','if(gl<.004f&&al<.004f)continue;V&o=F.at(xi,yi);')
d('k.w=b[0];k.h=b[1];','k.tw=b[0];k.th=b[1];k.w=k.tw/2;k.h=k.th/2;'); d('k.p.resize(size_t(k.w)*k.h*2)','k.p.resize(size_t(k.tw)*k.th*2)')
# taç yaprağı
d('for(int q=y-s*1.5f;q<=y+s*1.5f;q++)for(int p=x-s*1.5f;p<=x+s*1.5f;p++){f dx=((p-x)*ca+(q-y)*sa)/s,dy=(-(p-x)*sa+(q-y)*ca)','const f X0=x,Y0=y;DY(Y0-s*1.5f,Y0+s*1.5f)DX(X0-s*1.5f,X0+s*1.5f){f p=x-X0,q=y-Y0;f dx=(p*ca+q*sa)/s,dy=(-p*sa+q*ca)')
d('f e=cl((1-d)*s*.5f);if(e>0)K.koy(p,q,','f e=cl((1-d)*s*.5f*Q);if(e>0)K.koy(xi,yi,')
# sahneler
d('if(w>0)for(int y=0;y<H;y++)for(int x=0;x<W;x++){f n=fb(x*.0032f','if(w>0)TUM{f n=fb(x*.0032f'); d('V&o=F.at(x,y);o=mx(o,c,ss(0,.35f,w','V&o=F.at(xi,yi);o=mx(o,c,ss(0,.35f,w')
d('for(int y=0;y<H;y++)for(int x=0;x<W;x++){f u=((x+.5f)/W-S.k.ax)','TUM{f u=((x+.5f)/W-S.k.ax)'); d('F.at(x,y)=F.at(x,y)*mx(V(1.05','F.at(xi,yi)=F.at(xi,yi)*mx(V(1.05')
d('for(int i=0;i<W*H;i++){f u=((i%W+.5f)/W-S.k.ax)/S.k.z+S.k.u,v=((i/W+.5f)/H-S.k.ay)','for(int i=0;i<PW*PH;i++){f u=((i%PW+.5f)/PW-S.k.ax)/S.k.z+S.k.u,v=((i/PW+.5f)/PH-S.k.ay)')
s=re.sub(r'\n    // suda taşın önündeki yansıma.*?\(void\)m;\}\}','}',s,count=1,flags=re.S)
d('for(int y=0;y<H;y++)for(int x=0;x<W;x++){f n=fb(x*.0022f','TUM{f n=fb(x*.0022f'); d('V&o=F.at(x,y);o=mx(o,G.at(x,y),m)','V&o=F.at(xi,yi);o=mx(o,G.at(xi,yi),m)')
d('for(int y=max(0,(int)(cy-r-2));y<min(H,(int)(cy+r+2));y++)for(int x=max(0,(int)(cx-r-2));x<min(W,(int)(cx+r+2));x++)','DY(cy-r-2,cy+r+2)DX(cx-r-2,cx+r+2)')
d('F.at(x,y)=mx(F.at(x,y),G.s(X,Y),cl((1-d)*r));','F.at(xi,yi)=mx(F.at(xi,yi),G.s(X,Y),cl((1-d)*r*Q));')
d('for(int y=0;y<H;y++)for(int x=0;x<W;x++){f dx=x-500','static Fr O;O=F;TUM{f dx=x-500'); d('o=F.s(x+dx/d*w','o=O.s(x+dx/d*w'); d('F.at(x,y)=c;}for','F.at(xi,yi)=c;}for')
d('for(int y=0;y<H;y++)for(int x=0;x<W;x++){V&c=F.at(x,y);f vx','TUM{V&c=F.at(xi,yi);f vx')
# ana döngü: 120 kare/sn
a=s.index(' vector<unsigned char>o(W*H*3);static Fr F;'); s=s[:a]+''' const int n3=PW*PH;const float KS=n>4?atof(a[4]):120;vector<unsigned char>o(size_t(n3)*3);static Fr F;for(int i=0;i<N;i++){int k=F0+i*adim;cerceve(F,k/KS);for(int j=0;j<n3;j++){f d=(hs(j%PW,j/PW,k)-.5f)/255;V c=F.c[j];o[size_t(j)*3]=cl(c.x+d)*255+.5f;o[size_t(j)*3+1]=cl(c.y+d)*255+.5f;o[size_t(j)*3+2]=cl(c.z+d)*255+.5f;}fwrite(o.data(),1,o.size(),stdout);}}
'''
