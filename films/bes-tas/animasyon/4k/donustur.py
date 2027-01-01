# 1080p60 kaynaklarını (film.py, kus.py, P.py) 4K120 sürümüne çevirir. Hesap 1080 ölçüsünde, doku/yazı/kar/kavanoz 2160x3840'ta çizilir.
S='/home/user/animation-project-skill-by-shaawn/films/bes-tas/animasyon/'
def cev(ad,cik,L):
    s=open(S+ad).read()
    for a,b in L:
        assert s.count(a)==1,(ad,s.count(a),a); s=s.replace(a,b)
    open(cik,'w').write(s)
B4='''
PW,PH=2*W,2*H
def b4(a):   # küçük alan -> 2160x3840 (piksel merkezleri hizalı)
    r=cv2.resize(a.astype(np.float32),(PW,PH),interpolation=cv2.INTER_LINEAR); return r[...,None] if a.ndim==3 and r.ndim==2 else r
def wa4(im,A,fl=cv2.INTER_LINEAR):   # 1080 ölçüsündeki dönüşümü 4K'ya uygular
    M=np.float32(A)*2; M[:,2]+=.5; return cv2.warpAffine(im,M,(PW,PH),flags=fl)
'''
# ---------- P: kavanoz, kar, yazı ----------
cev('P.py','P4.py',[
("BAS={'A':0,",B4+"BAS={'A':0,"),
("j=cv2.warpAffine(k,M,(W,H),flags=cv2.INTER_AREA if s<.7 else cv2.INTER_LINEAR)","j=wa4(k,M,cv2.INTER_AREA if s<.35 else cv2.INTER_LINEAR)"),
("a=np.maximum(mk,tum)[...,None]; j=j*a","a=b4(np.maximum(mk,tum)[...,None]); j=j*a"),
("cv2.ellipse(g,(int(m1[0]/4)+6,int((m1[1]+(JA-JM)[1]*s1+ew*.05)/4)),(int(ew*.56/4),int(ew*.17/4)),0,0,360,1,-1); g=cv2.resize(cv2.GaussianBlur(g,(0,0),9),(W,H))","cv2.ellipse(g,(int((m1[0]/4+6)*16),int((m1[1]+(JA-JM)[1]*s1+ew*.05)*4)),(int(ew*.56*4),int(ew*.17*4)),0,0,360,1,-1,8,4); g=b4(cv2.GaussianBlur(g,(0,0),9))"),
("top=np.zeros((H//2,W//2),np.float32); fa=TT(t)","top=np.zeros((H,W),np.float32); fa=TT(t)"),
("g=np.zeros((H//2,W//2),np.uint8); v=L['v']","g=np.zeros((H,W),np.uint8); v=L['v']"),
("cv2.line(g,(int(x*8),int(y*8)),(int((x+dx)*8),int((y+dy)*8)),c,max(1,int(L['r']*(.7+.6*f)/1.4)),cv2.LINE_AA,4)","cv2.line(g,(int(x*16),int(y*16)),(int((x+dx)*16),int((y+dy)*16)),c,max(1,int(round(max(1,int(L['r']*(.7+.6*f)/1.4))*1.7))),cv2.LINE_AA,4)"),
("if L['b']: g=cv2.GaussianBlur(g,(0,0),L['b'])*(1+L['b']*.13)","g=cv2.GaussianBlur(g,(0,0),L['b']*2)*(1+L['b']*.13) if L['b'] else cv2.GaussianBlur(g,(0,0),.6)"),
("    return cv2.resize(top,(W,H))\n_s","    return b4(top)\n_s"),
("TT=lambda t:_k[min(1799,int(t*60))]","TT=lambda t:(lambda q,i:_k[i]+(_k[i+1]-_k[i])*(q-i))(min(1798.,t*60),int(min(1798.,t*60)))   # 120 kare: ara değer"),
("fn=F(98,400); bx=fn.getbbox(w); g=Image.new('L',(bx[2]+60,170)); ImageDraw.Draw(g).text((30,20),w","fn=F(196,400); bx=fn.getbbox(w); g=Image.new('L',(bx[2]+120,340)); ImageDraw.Draw(g).text((60,40),w"),
("x+=fn.getlength(w)+24","x+=fn.getlength(w)/2+24"),
("fn=F(38,400); g=Image.new('L',(int(fn.getlength(en))+60,80)); ImageDraw.Draw(g).text((30,10),en","fn=F(76,400); g=Image.new('L',(int(fn.getlength(en))+120,160)); ImageDraw.Draw(g).text((60,20),en"),
("q=cv2.GaussianBlur(g,(0,0),.01+(1-p)*9)","q=cv2.GaussianBlur(g,(0,0),.01+(1-p)*18)"),
("M=np.float32([[1,0,x],[0,1,y+dy]]); h,w=g.shape; y0=max(0,int(y-50)); y1=min(H,int(y+h+60)); m=cv2.warpAffine(q,M-np.float32([[0,0,0],[0,0,y0]]),(W,y1-y0))*p","M=np.float32([[1,0,2*x],[0,1,2*(y+dy)]]); h,w=g.shape; y0=max(0,int(2*y-100)); y1=min(PH,int(2*y+h+120)); m=cv2.warpAffine(q,M-np.float32([[0,0,0],[0,0,y0]]),(PW,y1-y0))*p"),
("sh=cv2.GaussianBlur(m,(0,0),10)*.34","sh=cv2.resize(cv2.GaussianBlur(cv2.resize(m,None,fx=.25,fy=.25,interpolation=3),(0,0),5),(PW,y1-y0))*.34"),
("sh=np.clip(cv2.GaussianBlur(m,(0,0),13)*.75,0,.5)","sh=np.clip(cv2.resize(cv2.GaussianBlur(cv2.resize(m,None,fx=.25,fy=.25,interpolation=3),(0,0),6.5),(PW,y1-y0))*.75,0,.5)"),
])
# ---------- kus ----------
cev('kus.py','kus4.py',[
("TX={}\n",B4.lstrip()+"TX={}\n"),
("def rem(t,u,v,b=cv2.BORDER_REFLECT101): return cv2.remap(t,","def rem(t,u,v,b=cv2.BORDER_REFLECT101):   # u,v 4K ızgarada\n    return cv2.remap(t,"),
("    x,y=x.astype(np.float32),y.astype(np.float32); o=rem(doku(c['ac']),x,y); L=p['kapak']\n    if L>.01:\n","""    # göz kapağının bulunduğu pencere
    yk=np.where((np.abs(x-c['E'][0]*Q)<38*Q)&(np.abs(y-c['E'][1]*Q)<38*Q)); x,y=b4(x),b4(y); o=rem(doku(c['ac']),x,y); L=p['kapak']; tx,ty,to=x,y,o
    if L>.01 and len(yk[0]):
        pen=(slice(2*yk[0].min(),2*yk[0].max()+2),slice(2*yk[1].min(),2*yk[1].max()+2)); x,y,o=x[pen],y[pen],o[pen]
"""),
("np.float32([18,22,30])*g[...,None]\n    return o/255,cv2.remap(alfa(n),x*2+.5,y*2+.5,1)","np.float32([18,22,30])*g[...,None]; to[pen]=o\n    return to/255,cv2.remap(alfa(n),tx*2+.5,ty*2+.5,1)"),
("y=(v-w*abs(sal)*.12*Q).astype(np.float32); return","y=(v-w*abs(sal)*.12*Q).astype(np.float32); x,y=b4(x),b4(y); return"),
])
# ---------- film ----------
R='[...,None]'
cev('film.py','film4.py',[
("# film.py: Google'ın çizdiği boyalı kareleri canlandırır (1080x1920, 60 fps). film.py tek t.. | film.py x i m","# film4.py: 4K 120 fps sürüm (donustur.py üretir, elle düzenleme). film4.py tek t.. | film4.py x ilk_kare adet"),
("import P,kus as K\nos.chdir('/home/user/tas2')","import P4 as P,kus4 as K\nb4,wa4,PW,PH=P.b4,P.wa4,2160,3840\nos.chdir('/home/user/tas4')"),
("def orn(n,u,v): return cv2.remap(im(n),u*2+.5,v*2+.5,cv2.INTER_LINEAR if n else 1,","""def kat(o,a,c): return o+(np.float32(c)-o)*b4(a)[...,None]      # 1080 maskeyle renge karıştır
def isi_(o,a,c): return o+b4(a)[...,None]*np.float32(c)           # 1080 ışık ekle
def orn(n,u,v): return cv2.remap(im(n),b4(u)*2+.5,b4(v)*2+.5,1,"""),
# taşlar
("cv2.ellipse(g,(int(gx/4),int(gy/4)),(int(lerp(95,120,hg)*Q*gZ/4),int(lerp(20,30,hg)*Q*gZ/4)),0,0,360,1,-1); g=cv2.resize(yum(g,3+17*hg),(W,H))[...,None]","cv2.ellipse(g,(int(gx*4),int(gy*4)),(int(lerp(95,120,hg)*Q*gZ*4),int(lerp(20,30,hg)*Q*gZ*4)),0,0,360,1,-1,8,4); g=b4(yum(g,3+17*hg))[...,None]"),
("m=al(_M,u4,v4)[...,None]*ye","m=b4(al(_M,u4,v4))[...,None]*ye"),
("j=cv2.warpAffine(RG,A,(W,H),flags=cv2.INTER_AREA)","j=wa4(RG,A)"),
("j=j*np.clip((ed-YY)/9,0,1)[...,None]","j=j*b4(np.clip((ed-YY)/9,0,1))[...,None]"),
("cv2.circle(g,(int(X/4),int(Y/4)),int(60*Q*Z/4),1,-1)","cv2.circle(g,(int(X*4),int(Y*4)),int(60*Q*Z*4),1,-1,8,4)"),
("o=o*(1-np.clip(e*2,0,1)[...,None]*g*.5)+np.float32([.93,.80,.72])*(np.clip(e*2,0,1)*g*.5*(1+np.clip(-n*9,-.35,.3)))[...,None]","o=o*(1-b4(np.clip(e*2,0,1))[...,None]*g*.5)+np.float32([.93,.80,.72])*b4(np.clip(e*2,0,1)*g*.5*(1+np.clip(-n*9,-.35,.3)))[...,None]"),
("G=np.zeros((H,W),np.uint8); rr","G=np.zeros((PH,PW),np.uint8); rr"),
("cv2.circle(G,(int(xx*8),int(yy*8)),int(8*rr.uniform(1.2,4.2))","cv2.circle(G,(int(xx*16),int(yy*16)),int(16*rr.uniform(1.2,4.2))"),
("G=yum(G/255.,.9)[...,None]","G=yum(G/255.,1.6)[...,None]"),
("o=o+(np.float32([.98,.93,.88])-o)*(np.clip(g,0,1)*.55*(1-f)**1.5)[...,None]","o=kat(o,np.clip(g,0,1)*.55*(1-f)**1.5,[.98,.93,.88])"),
("j=cv2.warpAffine(DAL,A,(W,H))*k","j=wa4(DAL,A)*k"),
# gölet
("r=cv2.remap(yum(o,2.2).astype(np.float32),","r=cv2.remap(yum(cv2.resize(o,(W,H),interpolation=cv2.INTER_AREA),2.2),"),
("l=r.mean(2,keepdims=True); return o*(1-m[...,None]*.42*k)+r*m[...,None]*.42*k","m=m[...,None]*.42*k; return o*(1-b4(m))+b4(r*m)"),
# A
("o=o+(w*.93-o)*(P.akan(t,isle(cam,0,790,.3)[1],.55,.42)*(.4+.6*np.clip((YY/Q-820)/200,0,1)))[...,None]; o=o+(w-o)*(dolan(t,cam,.95))[...,None]","o=kat(o,P.akan(t,isle(cam,0,790,.3)[1],.55,.42)*(.4+.6*np.clip((YY/Q-820)/200,0,1)),w*.93); o=kat(o,dolan(t,cam,.95),w)"),
("o=o+(gz(385,900,105,85)*is_)[...,None]*np.float32([.25,.62,1])","o=isi_(o,gz(385,900,105,85)*is_,[.25,.62,1])"),
# B
("cv2.remap(K.zemin('k0s','k3',['k0s']),UV[0]*2+.5,UV[1]*2+.5,1","cv2.remap(K.zemin('k0s','k3',['k0s']),b4(UV[0])*2+.5,b4(UV[1])*2+.5,1"),
("o=o+(np.float32([1,.86,.72])-o)*(np.clip(n,0,1)*.33)[...,None]","o=kat(o,np.clip(n,0,1)*.33,[1,.86,.72])"),
("return o+(gz(380,1040,220,130)*is_)[...,None]*np.float32([.2,.62,.95]),None","return isi_(o,gz(380,1040,220,130)*is_,[.2,.62,.95]),None"),
# C
("if kap<1: o=o+(w-o)*(dolan(t,cam,.95*(1-kap)**.7*ss(8.5,9,t)))[...,None]","if kap<1: o=kat(o,dolan(t,cam,.95*(1-kap)**.7*ss(8.5,9,t)),w)"),
("o=o+(w*.93-o)*(P.akan(t,isle(cam,0,790,.3)[1],.55,.40)*rz*(.25+.75*np.clip((YY/Q-960)/160,0,1)))[...,None]","o=kat(o,P.akan(t,isle(cam,0,790,.3)[1],.55,.40)*rz*(.25+.75*np.clip((YY/Q-960)/160,0,1)),w*.93)"),
("o=o+((np.exp(-d/70)*.26+np.exp(-d/330)*.17)*sz)[...,None]*np.float32([.22,.60,1])","o=isi_(o,(np.exp(-d/70)*.26+np.exp(-d/330)*.17)*sz,[.22,.60,1])"),
# güneş, K
("a=cv2.resize(yum(a,4),(W,H))[...,None]*k","a=b4(yum(a,4))[...,None]*k"),
("cv2.remap(K.zemin('k5s','k6',['k5s','k2s']),UV[0]*2+.5,UV[1]*2+.5,1","cv2.remap(K.zemin('k5s','k6',['k5s','k2s']),b4(UV[0])*2+.5,b4(UV[1])*2+.5,1"),
("g=np.zeros((H//2,W//2),np.float32)\n    for q in SR[:70]","g=np.zeros((H,W),np.uint8)\n    for q in SR[:70]"),
("cv2.circle(g,(int(x/2),int(y/2)),1 if q[4]<.7 else 2,.35+.5*q[5]*(.6+.4*math.sin(t*3+q[1]*20)),-1,cv2.LINE_AA)","cv2.circle(g,(int(x*16),int(y*16)),int(16*(2.6 if q[4]<.7 else 4.6)),int(255*(.35+.5*q[5]*(.6+.4*math.sin(t*3+q[1]*20)))),-1,cv2.LINE_AA,4)"),
("g=cv2.resize(yum(g,1)+yum(g,4)*1.5,(W,H)); return o+g[...,None]*np.float32([.35,.8,1])*.8,None","g=g/np.float32(255); return isi_(o,(yum(g,2)+yum(g,8)*1.5)*.8,[.35,.8,1]),None"),
# E
("o=o*(1-SB)+yum(o,7)*SB if True else o","o=o*(1-SB)+b4(yum(cv2.resize(o,(W,H),interpolation=cv2.INTER_AREA),7))*SB"),
("SB=np.clip(1-(YY/H-.50)/.09,0,1)[...,None]","SB=b4(np.clip(1-(YY/H-.50)/.09,0,1))[...,None]"),
("return o*(1-j[...,3:]*f)+j[...,:3]*f\nSAH","return o*(1-b4(j[...,3:]*f))+b4(j[...,:3]*f)\nSAH"),
("VG=P.VG","VG=b4(P.VG)\nGR=[np.random.default_rng(i).normal(0,.0063,(H+64,W+64)).astype(np.float32).repeat(2,0).repeat(2,1)[...,None] for i in range(3)]"),
("kn=(m*(1-m)*4)[...,None]; m=m[...,None]; o=p*(1-m)","m=b4(m)[...,None]; kn=m*(1-m)*4; o=p*(1-m)"),
("s=cv2.resize(o,(W//4,H//4),interpolation=cv2.INTER_AREA); br=","s=cv2.resize(o,(W//4,H//4),interpolation=cv2.INTER_AREA); br="),
("o=o+cv2.resize(bl,(W,H))","o=o+b4(bl)"),
("o=o+RN.normal(0,.009,(H//2,W//2)).astype(np.float32).repeat(2,0).repeat(2,1)[...,None]*.7","_f=int(round(t*120)); _r=np.random.default_rng(_f); _y,_x=_r.integers(0,128,2); o=o+GR[_f%3][_y:_y+PH,_x:_x+PW]"),
("cv2.imwrite(f'log/p_{t:05.2f}.jpg',cv2.resize(kare(t),(540,960),interpolation=cv2.INTER_AREA))","cv2.imwrite(f'log/p_{t:05.2f}.png',kare(t),[cv2.IMWRITE_PNG_COMPRESSION,1])"),
("i,m=int(sys.argv[2]),int(sys.argv[3]); n=int(SON*60); a,b=i*n//m,(i+1)*n//m","a,b=int(sys.argv[2]),int(sys.argv[2])+int(sys.argv[3])"),
("'-pix_fmt','bgr24','-s','1080x1920','-r','60','-i','-','-c:v','libx264','-preset','veryfast','-crf','12','-threads','1','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709',f'ara/_s{i}.mp4']","'-pix_fmt','bgr24','-s','2160x3840','-r','120','-i','-','-c:v','libx265','-preset','fast','-crf','16','-x265-params','log-level=error:open-gop=0:range=limited:keyint=120:min-keyint=1:pools=1:frame-threads=1:colorprim=bt709:transfer=bt709:colormatrix=bt709','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709:out_range=tv',f'pc/_{a:05d}.mkv']"),
("p.stdin.write(kare(f/60).tobytes())","p.stdin.write(kare(f/120).tobytes())"),
("os.replace(f'ara/_s{i}.mp4',f'ara/s{i:03d}.mp4')","os.replace(f'pc/_{a:05d}.mkv',f'pc/{a:05d}.mkv')"),
])
# ---------- hız: bölgesel hesap ve numexpr (sonuç aynı) ----------
def ek(ad,L):
    s=open(ad).read()
    for a,b in L:
        assert s.count(a)==1,(ad,s.count(a),a); s=s.replace(a,b)
    open(ad,'w').write(s)
ek('P4.py',[("import cv2,numpy as np,sys","import cv2,numpy as np,numexpr as ne,sys"),
("return im*(1-j[...,3:])+j[...,:3]*np.float32([.985,.985,.99])","a_,b_,c_=j[...,3:],j[...,:3],np.float32([.985,.985,.99]); return ne.evaluate('im*(1-a_)+b_*c_')"),
("g=cv2.GaussianBlur(g,(0,0),.6)","g=cv2.GaussianBlur(g,(0,0),.6)") if 0 else ("else cv2.GaussianBlur(g,(0,0),.6)","else cv2.GaussianBlur(g,(0,0),.85)"),
("im[y0:y1]=im[y0:y1]*(1-m[...,None])+c*m[...,None]","bx=cv2.boundingRect((m>.002).astype(np.uint8)); sl=(slice(y0+bx[1],y0+bx[1]+bx[3]),slice(bx[0],bx[0]+bx[2])); m=m[bx[1]:bx[1]+bx[3],bx[0]:bx[0]+bx[2],None]; im[sl]=im[sl]*(1-m)+c*m"),
("im[y0:y1]*=1-sh[...,None]","s_=sh[...,None]; o_=im[y0:y1]; im[y0:y1]=ne.evaluate('o_*(1-s_)')"),
("im[y0:y1]=im[y0:y1]*(1-sh)+np.float32([.97,.96,.95])*sh","o_=im[y0:y1]; c_=np.float32([.97,.96,.95]); im[y0:y1]=ne.evaluate('o_*(1-sh)+c_*sh')"),
])
ek('film4.py',[("import cv2,numpy as np,sys","import cv2,numpy as np,numexpr as ne,sys"),
("def kat(o,a,c): return o+(np.float32(c)-o)*b4(a)[...,None] ","def kat(o,a,c): a=b4(a)[...,None]; c=np.float32(c); return ne.evaluate('o+(c-o)*a') "),
("def isi_(o,a,c): return o+b4(a)[...,None]*np.float32(c) ","""def bolge(cx,cy,hx,hy):   # 1080 ölçüsünde merkez ve yarım boy -> 4K dilim
    f=lambda c,h,n:slice(int(min(n,max(0,2*(c-h)))),int(min(n,max(0,2*(c+h))))); return f(cy,hy,PH),f(cx,hx,PW)
def kutu(m):   # dolu alanın 4K dilimi
    x,y,w,h=cv2.boundingRect((m>.001).astype(np.uint8)); k=PW//m.shape[1]; return slice(max(0,k*y-4),min(PH,k*(y+h)+4)),slice(max(0,k*x-4),min(PW,k*(x+w)+4))
def orns(n,u,v,s): return cv2.remap(im(n),b4(u)[s]*2+.5,b4(v)[s]*2+.5,1,borderMode=cv2.BORDER_REFLECT101).astype(np.float32)/255
def isi_(o,a,c): a=b4(a)[...,None]; c=np.float32(c); return ne.evaluate('o+a*c') """),
("o=o*(1-g*np.float32([.62,.82,.95]))","s_=bolge(gx,gy,120*Q*gZ+260,30*Q*gZ+260); o[s_]*=1-g[s_]*np.float32([.62,.82,.95])"),
("m=b4(al(_M,u4,v4))[...,None]*ye; o=o*(1-m)+orn('w4',u4,v4)*m","m=al(_M,u4,v4); s_=kutu(m); m=b4(m)[s_][...,None]*ye; o[s_]=o[s_]*(1-m)+orns('w4',u4,v4,s_)*m"),
("o=o*(1-j[...,3:]*(1-ye))+j[...,:3]*(1-ye)","o[s_]=o[s_]*(1-j[...,3:]*(1-ye))+j[...,:3]*(1-ye)"),
("j=wa4(RG,A)","j=wa4(RG,A); s_=kutu(j[::2,::2,3]); J=j[...,3]; j=j[s_]"),
("j=j*b4(np.clip((ed-YY)/9,0,1))[...,None]","q_=b4(np.clip((ed-YY)/9,0,1)); J=J*q_; j=j*q_[s_][...,None]"),
("isi+=cv2.resize(j[...,3],(W//4,H//4)","isi+=cv2.resize(J,(W//4,H//4)"),
("o=o*(1-b4(np.clip(e*2,0,1))[...,None]*g*.5)+np.float32([.93,.80,.72])*b4(np.clip(e*2,0,1)*g*.5*(1+np.clip(-n*9,-.35,.3)))[...,None]","s_=kutu(e); o[s_]=o[s_]*(1-b4(np.clip(e*2,0,1))[s_][...,None]*g*.5)+np.float32([.93,.80,.72])*b4(np.clip(e*2,0,1)*g*.5*(1+np.clip(-n*9,-.35,.3)))[s_][...,None]"),
("G=yum(G/255.,1.6)[...,None]; o=o*(1-G)+G*np.float32([1,.95,.9])","s_=kutu(cv2.dilate(G[::2,::2],np.ones((9,9)))); G=yum(G[s_]/255.,1.6)[...,None]; o[s_]=o[s_]*(1-G)+G*np.float32([1,.95,.9])"),
("o=kat(o,np.clip(g,0,1)*.55*(1-f)**1.5,[.98,.93,.88])","s_=kutu(g); g=b4(np.clip(g,0,1)*.55*(1-f)**1.5)[s_][...,None]; o[s_]+=(np.float32([.98,.93,.88])-o[s_])*g"),
("return o*(1-j[...,3:])+j[...,:3]\n# --- boşluktan","a_,b_=j[...,3:],j[...,:3]; return ne.evaluate('o*(1-a_)+b_')\n# --- boşluktan"),
("return o*(1-b4(m))+b4(r*m)","s_=kutu(m[...,0]); o[s_]=o[s_]*(1-b4(m)[s_])+b4(r*m)[s_]; return o"),
("def ust_uste(o,r,a): return o*(1-a[...,None])+r*a[...,None]","def ust_uste(o,r,a): s_=kutu(a[::2,::2]); a=a[s_][...,None]; o[s_]=o[s_]*(1-a)+r[s_]*a; return o"),
("return 1-(1-np.clip(o,0,1))*(1-a*np.float32([.74,.87,1]))","c=np.float32([.74,.87,1]); return ne.evaluate('1-(1-where(o<0,0,where(o>1,1,o)))*(1-a*c)')"),
("o=p*(1-m)+q*m+kn*(.05 if a+b!='DE' else 0)*np.float32([.7,.9,1])","c_=np.float32([.7,.9,1])*np.float32(.05 if a+b!='DE' else 0); o=ne.evaluate('p*(1-m)+q*m+kn*c_')"),
("o=o+b4(bl)\n","bl=b4(bl); o=ne.evaluate('o+bl')\n"),
("o=o+(np.float32([1,.98,.96])-o)*(K*lerp(.82,.85,gun))[...,None]","K=(K*np.float32(lerp(.82,.85,gun)))[...,None]; c_=np.float32([1,.98,.96]); o=ne.evaluate('o+(c_-o)*K')"),
("    o=o*lerp(VG,1,.55*gun); o=np.clip(o,0,1); c=lerp(1.10,1.05,gun); o=np.clip((o-.45)*c+.45,0,1)\n",""),
("o=o+GR[_f%3][_y:_y+PH,_x:_x+PW]","""gr=GR[_f%3][_y:_y+PH,_x:_x+PW]; ge=np.float32(.55*gun); c=np.float32(lerp(1.10,1.05,gun)); z,bi,or_=np.float32(0),np.float32(1),np.float32(.45)
    o=ne.evaluate('o*(VG+(bi-VG)*ge)'); o=ne.evaluate('(where(o<z,z,where(o>bi,bi,o))-or_)*c+or_'); o=ne.evaluate('where(o<z,z,where(o>bi,bi,o))+gr').astype(np.float32,copy=False)"""),
("return (np.clip(o*(.62+.38*ss(0,.6,t)),0,1)*255+.5).astype(np.uint8)","return cv2.convertScaleAbs(np.maximum(o,0,out=o),alpha=255*(.62+.38*ss(0,.6,t)))"),
])
