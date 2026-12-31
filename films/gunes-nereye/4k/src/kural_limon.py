exec(open('/home/user/kk/src/kural_kopuk.py').read().split('# ana döngü')[0])
print('--- limon'); 
d('int L=k.z>1.35f?0:1;','const int L=0;',0)
# ürün: 2 kat doku
d('int x0=max(0,(int)(cx-w*.5f-20)),x1=min(W-1,(int)(cx+w*.5f+20)),y0=max(0,(int)(ters?by-2:by-h-2)),y1=min(H-1,(int)(ters?by+h:by+2));\n for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++)','\n DY(ters?by-2:by-h-2,ters?by+h:by+2)DX(cx-w*.5f-20,cx+w*.5f+20)')
d('int i=u,j=v;f p=u-i,q=v-j,c[4];for(int k=0;k<4;k++){f*A=&UR[(size_t(j)*uw+i)*4+k];c[k]=mx(mx(A[0],A[4],p),mx(A[uw*4],A[uw*4+4],p),q);}','const int tw=uw*2;f U=cl(u*2-.5f,0,tw-1.01f),Z=cl(v*2-.5f,0,uh*2-1.01f);int i=U,j=Z;f p=U-i,q=Z-j,c[4];for(int k=0;k<4;k++){f*A=&UR[(size_t(j)*tw+i)*4+k];c[k]=mx(mx(A[0],A[4],p),mx(A[tw*4],A[tw*4+4],p),q);}')
d('uw=h[0];uh=h[1];UR.resize(size_t(uw)*uh*4)','uw=h[0]/2;uh=h[1]/2;UR.resize(size_t(uw)*uh*16)')
# damla
d('for(int y=max(0,(int)(cy-ust-3));y<=min(H-1,(int)(cy+r+3));y++)for(int x=max(0,(int)(cx-r-3));x<=min(W-1,(int)(cx+r+3));x++)','DY(cy-ust-3,cy+r+3)DX(cx-r-3,cx+r+3)')
d('f e=cl((1-d)*r*max(g,.3f)+.5f)','f e=cl((1-d)*r*max(g,.3f)*Q+.5f)'); d('V&c=F.at(x,y);c=mx(c,o,e*al)','V&c=F.at(xi,yi);c=mx(c,o,e*al)')
# kot pantolon dalgalanmaz, saç ucu dalgalanır
d('f b=ss(.80f,.90f,v)*ss(.955f,.89f,v)*ss(.60f,.66f,u),h=ss(.685f,.74f,v)*ss(.80f,.745f,v)*ss(.655f,.70f,u);','f h=ss(.685f,.742f,v)*ss(.775f,.750f,v)*ss(.640f,.690f,u);')
d('u+=kk*(b*(.010f*sinf(t*2.0f+v*30)+.004f*sinf(t*3.4f+v*70+u*40))+h*(.006f*sinf(t*2.3f+v*46)+.003f*sinf(t*3.9f+v*80)));','u+=kk*h*(.005f*sinf(t*2.3f+v*46)+.0015f*sinf(t*3.7f+v*80));')
# sahneler
d('for(int y=0;y<H;y++){f v=((y+.5f)/H-S.k.ay)','DY(0,H-1){f v=((y+.5f)/H-S.k.ay)'); d('for(int x=0;x<W;x++)F.at(x,y)=F.at(x,y)*m;}','DX(0,W-1)F.at(xi,yi)=F.at(xi,yi)*m;}')
d('f k=karl(F.at(x,y));f s=','f k=karl(F.at((int)(x*Q),(int)(y*Q)));f s=')
d('static Fr QQ;QQ=F;if(da','static Fr QQ;QQ=F;if(da')
d(',{.625f,.400f,.026f,.11f}}',',{.548f,.592f,.012f,.10f}}')
d('for(int y=0;y<H;y++)for(int x=0;x<W;x++){f u=((x+.5f)/W-S.k.ax)','TUM{f u=((x+.5f)/W-S.k.ax)',0)
d('m=ss(-.03f,gn,a);V&c=F.at(x,y);','m=ss(-.03f,gn,a);V&c=F.at(xi,yi);')
d('for(int y=max(0,(int)(cy-r-90));y<min(H,(int)(cy+r+90));y++)for(int x=max(0,(int)(cx-r-90));x<min(W,(int)(cx+r+90));x++)','DY(cy-r-90,cy+r+90)DX(cx-r-90,cx+r+90)')
d('F.at(x,y)=scr(F.at(x,y),V(1,.76,.32)*e)','F.at(xi,yi)=scr(F.at(xi,yi),V(1,.76,.32)*e)')
d('for(int y=1330;y<1600;y++)for(int x=0;x<W;x++)','DY(1330,1599)DX(0,W-1)'); d('F.at(x,y)=F.at(x,y)*mx(V(1),V(.62','F.at(xi,yi)=F.at(xi,yi)*mx(V(1),V(.62')
s=s.replace('for(int y=0;y<H;y++)for(int x=0;x<W;x++){f d=hypotf','TUM{f d=hypotf').replace('V&o=F.at(x,y);o=mx(o,G.at(x,y),m)','V&o=F.at(xi,yi);o=mx(o,G.at(xi,yi),m)')
d('for(int y=0;y<H;y++){f Y=y+P;for(int x=0;x<W;x++){f nn','DY(0,H-1){f Y=y+P;DX(0,W-1){f nn'); d('F.at(x,y)=c;}}','F.at(xi,yi)=c;}}')
d('for(int y=0;y<H;y++)for(int x=0;x<W;x++){V&o=F.at(x,y);f u=','TUM{V&o=F.at(xi,yi);f u='); d('o=mx(o,G.at(x,y),m)','o=mx(o,G.at(xi,yi),m)')
d('for(int y=0;y<H;y++)for(int x=0;x<W;x++){V&c=F.at(x,y);f vx','TUM{V&c=F.at(xi,yi);f vx',0)
a=s.index(' vector<unsigned char>o(W*H*3);static Fr F;'); t=open('/home/user/kk/src/kural_kopuk.py').read().split("s=s[:a]+'''")[1].split("'''")[0]; s=s[:a]+t.replace('\\n','\n')
