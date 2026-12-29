# film.py: Google'ın çizdiği boyalı kareleri canlandırır (1080x1920, 60 fps). film.py tek t.. | film.py x i m
import cv2,numpy as np,sys,math,os,subprocess
import P,kus as K
os.chdir('/home/user/tas2'); cv2.setNumThreads(1)
W,H=1080,1920; ss,lerp=P.ss,P.lerp; Q=W/756; SON=26.5
YY,XX=np.mgrid[0:H,0:W].astype(np.float32)
RN=np.random.default_rng(11)
def yum(a,s): return cv2.GaussianBlur(a.astype(np.float32),(0,0),s)
def gz(x,y,rx,ry): return np.exp(-(((XX-x*Q)/(rx*Q))**2+((YY-y*Q)/(ry*Q))**2)).astype(np.float32)
IM={}; DP={}
def im(n):
    if n not in IM:
        b=f'b/{n}.png'; a=cv2.imread(f'kare/{n}.png'); c=cv2.resize(a,(2*W,2*H),interpolation=cv2.INTER_CUBIC)
        if os.path.exists(b): c=cv2.addWeighted(c,.35,cv2.resize(cv2.imread(b),(2*W,2*H)),.65,0)
        IM[n]=c
    return IM[n]
def dp(n):
    if n not in DP:
        d=cv2.imread(f'm/{n}_derin.png',0).astype(np.float32)/255; d=cv2.dilate(d,np.ones((5,5))); DP[n]=yum(cv2.resize(d,(W,H)),7)
    return DP[n]
def nz(t,s): return math.sin(t*1.7+s)*.5+math.sin(t*2.9+s*2.3)*.3+math.sin(t*5.3+s*1.1)*.2
# kamera: (yakınlık, odak x,y [756 ölçüsü], hedef x,y [çıkış oranı], kaydırma px)
def bak(n,cam,ek=None,DD=None):
    z,fx,fy,tx,ty,px,py=cam; d=dp(DD or n); zz=1+(z-1)*(.55+.75*d); u=(XX-tx*W)/zz+fx*Q; v=(YY-ty*H)/zz+fy*Q
    d2=cv2.remap(d,u,v,1,borderMode=cv2.BORDER_REPLICATE); zz=1+(z-1)*(.55+.75*d2); k=d2-.45
    return (XX-tx*W)/zz+fx*Q-px*k,(YY-ty*H)/zz+fy*Q-py*k
def orn(n,u,v): return cv2.remap(im(n),u*2+.5,v*2+.5,cv2.INTER_LINEAR if n else 1,borderMode=cv2.BORDER_REFLECT101).astype(np.float32)/255
def al(m,u,v): return cv2.remap(m,u,v,1,borderMode=cv2.BORDER_REPLICATE)
def isle(cam,x,y,d):
    z,fx,fy,tx,ty,px,py=cam; zz=1+(z-1)*(.55+.75*d); k=d-.45; return tx*W+(x*Q-fx*Q+px*k)*zz, ty*H+(y*Q-fy*Q+py*k)*zz, zz
# --- maskeler ---
def ust(cx,cy,rx,ry): return gz(cx,cy,rx,ry)
AG=np.clip(gz(60,300,190,260)+gz(700,330,190,240),0,1)*np.clip((560*Q-YY)/(200*Q),0,1)     # dallar
OT=np.clip(gz(60,1190,130,130)+gz(660,1010,110,140)+gz(700,1230,90,90)+gz(240,1200,60,60),0,1)*.9
def filiz(x,yb,yt,r): return (np.exp(-((XX-x*Q)/(r*Q))**2)*np.clip((yb*Q-YY)/((yb-yt)*Q),0,1.25)**1.4*(np.clip((YY-(yt-45)*Q)/(30*Q),0,1))).astype(np.float32)
FW=filiz(374,920,839,46); FB=filiz(335,1082,945,78); FG=filiz(331,1082,931,92)
KW=gz(427,880,46,48); KB=gz(520,870,175,195); KG=gz(500,860,175,195); KA=gz(270,960,100,120)
KF=gz(423,752,34,30)
TX=P.gur(H,W,46); TY=P.gur(H,W,40); INC=P.gur(H,W,13)
def kay(m,dx,dy,u,v): m=al(m,u,v); return u-m*dx,v-m*dy
AK={}
def morf(a,b,g,u,v):   # iki poz arasında akışla geçiş
    if g<=.001: return orn(a,u,v)
    if g>=.999: return orn(b,u,v)
    if (a,b) not in AK:
        A,B=[cv2.cvtColor(cv2.resize(im(x),(540,960),interpolation=cv2.INTER_AREA),6) for x in (a,b)]; o=cv2.DISOpticalFlow_create(2); o.setFinestScale(0); f=o.calc(A,B,None); AK[a,b]=yum(cv2.resize(f,(W,H))*2,5)
    f=AK[a,b]; fx,fy=al(f[...,0],u,v),al(f[...,1],u,v); w=ss(.25,.75,g); return orn(a,u-g*fx,v-g*fy)*(1-w)+orn(b,u+(1-g)*fx,v+(1-g)*fy)*w
def dal_salla(u,v,t,k):
    a=al(AG,u,v); e=np.sin(YY*.006+t*2.1)*.5+np.sin(XX*.011+t*3.4)*.3
    return u-a*k*(9*nz(t,1)+6*e+5),v-a*k*(3*nz(t,4)+3*e)
def kus(u,v,m,t,tit,cx,cy,ru):   # nefes, titreme, tüy ürpermesi
    a=al(m,u,v); n=.011*math.sin(t*2*math.pi*(.9 if tit>.3 else .55)); sh=tit*(1.7*math.sin(t*74)+1.1*math.sin(t*97+1))*(.45+.55*max(0,nz(t*1.3,3)+.35))
    q=ru*a; s=int(t*60*2.2)%W
    ix=np.roll(INC,-s,1)
    return u-a*((u-cx*Q)*n+sh)-q*ix*3.2, v-a*((v-cy*Q)*n*1.2+.4*sh)-q*np.roll(INC,s//2,0)*1.8
# --- taşlar ---
def pl(s): return (np.array(s,np.float32).reshape(-1,2)/3+[230,790])*2*Q
PO=dict(a=pl([175,95,230,72,340,67,430,67,520,38,640,44,720,72,768,108,787,155,768,212,700,238,560,261,470,288,420,288,340,268,240,248,158,248,121,192,121,145]),
 r=pl([150,254,270,254,370,281,443,302,454,350,449,422,402,478,330,468,240,453,158,448,131,422,110,330]),c=pl([457,298,560,262,660,247,750,227,783,258,806,320,789,402,742,438,640,458,540,473,498,463,461,412,452,350]),
 t=pl([165,462,300,462,402,482,453,543,458,610,443,692,330,723,260,693,180,683,131,652,111,585,126,508]),h=pl([500,482,600,462,700,437,742,437,783,488,804,560,783,668,700,693,600,718,500,693,457,642,457,540]))
SIRA='thrca'; KAL=[9.3,9.65,10.0,10.35,10.7]; OTR=[12.5,12.95,13.45,13.9,14.8]
BAS=dict(t=(140,1078),h=(628,1070),r=(262,1100),c=(500,1096),a=(384,1088)); HAV=dict(t=(128,800),h=(640,790),r=(205,665),c=(568,650),a=(388,585)); ACI=dict(t=-24,h=20,r=17,c=-22,a=10)
RNK=dict(t=(.42,.55,1),h=(.35,.72,1),r=(.62,.62,1),c=(.70,.88,1),a=(.38,.70,1))
TA={}
for k,p in PO.items():
    x0,y0=np.floor(p.min(0)).astype(int)-24; x1,y1=np.ceil(p.max(0)).astype(int)+24; g=np.zeros((y1-y0,x1-x0),np.uint8); cv2.fillPoly(g,[np.int32(np.round(p-[x0,y0]))],255); g=yum(g/255.,5); g=np.clip((g-.42)/.3,0,1); g=yum(g,1)
    c=im('w4')[y0:y1,x0:x1].astype(np.float32)/255; m=p.mean(0); TA[k]=(np.dstack([c*g[...,None],g]),m-[x0,y0],m/(2*Q))
    L=np.zeros((H,W),np.float32); cv2.fillPoly(L,[np.int32(p/2)],1); TA[k]+=(np.clip(yum(cv2.dilate(L,np.ones((25,25))),7)*1.15,0,1),)
def yol(k,i,t):
    T,O=KAL[i],OTR[i]; b,h,m=BAS[k],HAV[k],TA[k][2]; u=ss(T,T+1.75,t); w=ss(O-1.5,O,t); w2=w*w*(3-2*w)*.35+w*.65
    fl=ss(T+.8,T+1.8,t)*(1-w); x=lerp(b[0],h[0],u)+fl*9*math.sin(t*1.5+i*2); y=lerp(b[1]+75,h[1],u)+fl*13*math.sin(t*1.9+i*1.3)
    kv=math.sin(w2*math.pi)*(-34 if i!=4 else -6); x=lerp(x,m[0],w2); y=lerp(y,m[1],w2)+kv
    if t>O: y+=2.2*math.exp(-(t-O)*9)*math.sin((t-O)*34)
    a=ACI[k]*(1-w)*(.55+.45*math.cos((t-T)*.95)); q=1-.13*(1-w)*math.sin((t-T)*1.1+i)**2; s=lerp(1.12,1,w); return x,y,a,q,s,u,w
def taslar(o,cam,t):
    if t<KAL[0]-.1: return o,None
    isi=np.zeros((H//4,W//4,3),np.float32); ot=[]
    for i,k in enumerate(SIRA):
        T,O=KAL[i],OTR[i]
        if t<T: continue
        x,y,a,q,s,u,w=yol(k,i,t); X,Y,Z=isle(cam,x,y,.62); RG,mm,_,_M=TA[k]; ot.append((t-O,X,Y,Z))
        hg=np.clip((1085-y)/500,0,1); gx,gy,gZ=isle(cam,lerp(x,x,w),lerp(1088,1012,w),.68); ko=(1-ss(O-.1,O+.2,t))*ss(T,T+.5,t)
        if ko>0:   # uzaklaştıkça yumuşayan gölge
            g=np.zeros((H//4,W//4),np.float32); cv2.ellipse(g,(int(gx/4),int(gy/4)),(int(lerp(95,120,hg)*Q*gZ/4),int(lerp(20,30,hg)*Q*gZ/4)),0,0,360,1,-1); g=cv2.resize(yum(g,3+17*hg),(W,H))[...,None]*ko*lerp(.62,.26,hg); o=o*(1-g*np.float32([.62,.82,.95]))
        ye=ss(O-.25,O+.12,t)
        if ye>0:   # yerine oturunca çizimin kendisi görünür (temas koyuluğu orada)
            u4,v4=UV; m=al(_M,u4,v4)[...,None]*ye; o=o*(1-m)+orn('w4',u4,v4)*m
        if ye<1:
            r=math.radians(a); c_,s_=math.cos(r)*s*Z/2,math.sin(r)*s*Z/2; A=np.float32([[c_*q,-s_,0],[s_*q,c_,0]]); A[:,2]=[X,Y]-A[:,:2]@mm; j=cv2.warpAffine(RG,A,(W,H),flags=cv2.INTER_AREA)
            if t<T+1.3:   # kardan çıkış: alt kısım karın içinde
                ed=isle(cam,0,1092,.68)[1]+10*np.sin(XX*.05+i)+16*TX; j=j*np.clip((ed-YY)/9,0,1)[...,None]
            nur=.10+.10*math.sin(t*2.2+i)+.55*ss(O-.7,O,t); j[...,:3]*=np.float32([1.04,1,.97])*(1+.10*nur); o=o*(1-j[...,3:]*(1-ye))+j[...,:3]*(1-ye)
            isi+=cv2.resize(j[...,3],(W//4,H//4),interpolation=cv2.INTER_AREA)[...,None]*np.float32(RNK[k])*(.06+.16*nur)*(1-ye)
        p=math.exp(-max(0,t-O)*1.7)*(t>O); isi+=cv2.resize(_M,(W//4,H//4))[...,None]*0 if p==0 else 0
        if p>.02:
            g=np.zeros((H//4,W//4),np.float32); cv2.circle(g,(int(X/4),int(Y/4)),int(60*Q*Z/4),1,-1); isi+=yum(g,14)[...,None]*np.float32(RNK[k])*.22*p
        # kar tepeciği (kabartma) ve dökülen taneler
        if T<t<T+3:
            g=ss(T-.1,T+.3,t)*(1-ss(T+1.6,T+3,t)); mx,my,_z=isle(cam,BAS[k][0],1094,.68); e=np.clip(1-((XX-mx)/(150*g+1))**2-((YY-my)/(26*g+1))**2+.8*TX,0,1)*np.clip(1-np.abs(XX-mx)/230,0,1); n=np.gradient(yum(e,3),axis=1); o=o*(1-np.clip(e*2,0,1)[...,None]*g*.5)+np.float32([.93,.80,.72])*(np.clip(e*2,0,1)*g*.5*(1+np.clip(-n*9,-.35,.3)))[...,None]
        if T<t<T+2.4:
            G=np.zeros((H,W),np.uint8); rr=np.random.default_rng(i+3); 
            for _ in range(130):
                d0=T+rr.random()**1.6*1.5; dt=t-d0; ax,ay=rr.normal(0,42),rr.random()*40
                if 0<dt<1.1: x0,y0,_1,_2,_3,_4,_5=yol(k,i,d0); xx,yy,_z=isle(cam,x0+ax+30*dt,min(y0+ay+25*dt+300*dt*dt,1070+70*rr.random()),.66); cv2.circle(G,(int(xx*8),int(yy*8)),int(8*rr.uniform(1.2,4.2)),int(235*(1-dt/1.1)**1.5),-1,cv2.LINE_AA,3)
            G=yum(G/255.,.9)[...,None]; o=o*(1-G)+G*np.float32([1,.95,.9])
        if 0<t-O<1.3:   # oturunca kar tozu
            f=(t-O)/1.3; g=np.clip(1-np.hypot((XX-X)/(150+230*f),(YY-Y-60)/(60+90*f)),0,1)*(.5+.9*np.roll(TX,int(60*f),0)); o=o+(np.float32([.98,.93,.88])-o)*(np.clip(g,0,1)*.55*(1-f)**1.5)[...,None]
    return o,isi
# --- fraktal ön dal ---
def dalciz():
    g=np.zeros((1500,1300,4),np.float32); r=np.random.default_rng(8); kr=np.zeros((1500,1300),np.uint8); D=np.zeros_like(kr)
    def d(x,y,a,L,w,n):
        if n==0 or w<.5: return
        for s in range(6): a+=r.normal(0,.05); x2,y2=x+math.cos(a)*L/6,y+math.sin(a)*L/6; cv2.line(D,(int(x),int(y)),(int(x2),int(y2)),255,max(1,int(w)),cv2.LINE_AA); cv2.line(kr,(int(x),int(y-w*.45)),(int(x2),int(y2-w*.45)),255,max(1,int(w*.4)),cv2.LINE_AA) if abs(math.cos(a))>.75 else 0; x,y=x2,y2; w*=.965
        for da in (-.42,.36): d(x,y,a+da*r.uniform(.6,1.4),L*r.uniform(.66,.82),w*.66,n-1)
        if n>3: d(x,y,a+r.normal(0,.1),L*.7,w*.7,n-1)
    d(-20,120,.42,330,34,7); D=yum(D/255.,4.5); kr=yum(kr/255.,4)*.75
    return np.dstack([D[...,None]*np.float32([.24,.15,.11])*(1-kr[...,None])+kr[...,None]*np.float32([.80,.66,.58]),np.maximum(D,kr)])
DAL=dalciz()
def ondal(o,t,k,sx,sy,ay=1):
    if k<=0: return o
    r=.035*nz(t,2)+.02*math.sin(t*6.1)*.4; c,s=math.cos(r)*.8,math.sin(r)*.8
    A=np.float32([[c*ay,-s,sx if ay>0 else W-sx],[s*ay,c,sy]]); j=cv2.warpAffine(DAL,A,(W,H))*k; return o*(1-j[...,3:])+j[...,:3]
# --- boşluktan içeri dolan kar ---
SR=RN.random((520,6))
def dolan(t,cam,k):
    g=np.zeros((H,W),np.uint8)
    for a in SR:
        T=1.1+a[0]*1.1; f=((t/T+a[1])%1); 
        def yer(f):
            f=min(1,max(0,f)); sx=-160+a[2]*620; sy=860+a[3]*290; mx=260+a[4]*120; my=1030-110*a[3]; ex=330+a[4]*110; ey=915-75*a[5]; q=f**1.25
            return isle(cam,(1-q)**2*sx+2*q*(1-q)*mx+q*q*ex,(1-q)**2*sy+2*q*(1-q)*my+q*q*ey-14*math.sin(f*7+a[5]*9)*(1-f),.62)
        x,y,_=yer(f); x2,y2,_=yer(f+.035); c=int(255*min(1,f*5)*min(1,(1-f)*2.2)*k*(.45+.55*a[5])); cv2.line(g,(int(x*8),int(y*8)),(int(x2*8),int(y2*8)),c,1 if a[4]<.7 else 2,cv2.LINE_AA,3)
    g=g.astype(np.float32)/255; return np.clip(yum(g,1.1)*.75+yum(g,7)*1.3,0,.85)
# --- gölet: gerçek düzlemsel yansıma + akış ---
GO=np.clip(gz(415,1178,200,42)*2.2-.5,0,1)
def golet(o,cam,t,k):
    m=al(GO,*UV); ek=isle(cam,0,1095,.7)[1]; yy=2*ek-YY; mx=XX+3.5*np.sin(YY*.11+t*1.6)+3*TX; r=cv2.remap(yum(o,2.2).astype(np.float32),mx.astype(np.float32),np.maximum(yy*1.0,0).astype(np.float32),1); l=r.mean(2,keepdims=True); return o*(1-m[...,None]*.42*k)+r*m[...,None]*.42*k
UV=None
def hall(cam): return isle(cam,378,712,.42)
def sah_A(t):   # tipi, geniş
    global UV; u=ss(-1.5,7.5,t); cam=(lerp(1.02,1.22,u),378,880,.5,lerp(.655,.64,u),lerp(-16,16,u),10); UV=bak('w0',cam); a,b=dal_salla(*UV,t,1.25); a,b=kay(OT,7*nz(t*1.5,2)+5,1.5*nz(t,5),a,b); a,b=kay(FW,5.5*nz(t*2.2,1)+4,1,a,b); a,b=kus(a,b,KW,t,.35*patla(t,(1.0,.6),(2.6,.7),(3.9,.6)),427,890,.0)
    o=orn('w0',a,b); o=golet(o,cam,t,.8); s=1.0; w=np.float32([1,.95,.90])
    o=o+(w*.93-o)*(P.akan(t,isle(cam,0,790,.3)[1],.55,.42)*(.4+.6*np.clip((YY/Q-820)/200,0,1)))[...,None]; o=o+(w-o)*(dolan(t,cam,.95))[...,None]
    is_=.16+.05*nz(t*1.4,7); o=o+(gz(385,900,105,85)*is_)[...,None]*np.float32([.25,.62,1])
    return ondal(o,t,1,-60+30*u,-190-30*u),None
def blink(t,*T):   # hızlı göz kırpma: kapanış .07, bekleme .04, açılış .11
    return max([ss(x,x+.07,t)*(1-ss(x+.11,x+.22,t)) for x in T]+[0])
def baş(t,D):   # D: (zaman, süre, Ex,Ey, açı): konumlar arası çabuk geçiş, arada durur
    e=np.array(D[0][2:],float)
    for x in D[1:]:
        if t>x[0]: q=K.yay(x[0],x[0]+x[1],t); e=e+(np.array(x[2:],float)-e)*q
    return e
def sabit(cam,d):   # tek derinlikteki katmanın kamerası
    z,fx,fy,tx,ty,px,py=cam; zz=1+(z-1)*(.55+.75*d); k=d-.45; return (XX-tx*W)/zz+fx*Q-px*k,(YY-ty*H)/zz+fy*Q-py*k
def ust_uste(o,r,a): return o*(1-a[...,None])+r*a[...,None]
def der(n,x,y): return float(dp(n)[int(y*Q),int(x*Q)])
def patla(t,*T): return max([ss(x,x+.10,t)*(1-ss(x+s*.45,x+s,t)) for x,s in T]+[0])   # ürperme dalgası
def sah_B(t):   # kuş, yakın, tipi
    global UV; u=ss(3.8,11,t); cam=(lerp(1.16,1.06,u),430,900,.56,.655,lerp(16,-14,u),6); UV=bak('k3',cam)
    o=cv2.remap(K.zemin('k0s','k3',['k0s']),UV[0]*2+.5,UV[1]*2+.5,1,borderMode=cv2.BORDER_REFLECT101).astype(np.float32)/255
    e=baş(t,[(0,1,444,738,5.7),(5.75,.11,448,736,1),(6.45,.12,441,741,9.5),(7.35,.15,436,752,17),(8.25,.75,434,757,21)])
    kp=max(blink(t,5.72,6.62),.46*ss(7.72,8.05,t),ss(8.28,8.72,t)); uy=ss(8.2,9.0,t); tr=patla(t,(5.05,.6),(6.75,.8),(7.9,.5))
    p=dict(E=e[:2],a=e[2],kapak=kp,nefes=.013*math.sin(t*2*math.pi*lerp(1.0,.7,uy))+.016*uy+.010*tr,egX=1.5*ss(6.75,7.0,t)+.8*math.sin(t*.9),egY=3.5*ss(7.35,7.8,t)+2.5*uy+2*tr,tit=1.15*tr*math.sin(t*2*math.pi*12.5),kanat=-1.2+4.2*K.yay(6.8,7.05,t)*(t>6.8)+.8*nz(t*1.3,6),kuyruk=5*patla(t,(6.0,.35)),t=t,ruz=.35+.65*max(0,nz(t*1.1,3)+.4))
    a,b=sabit(cam,der('k3',490,1080)); r,m=K.ciz('k0s',a,b,p); o=ust_uste(o,r,m)
    a,b=sabit(cam,der('k3',335,1085)); r,m=K.filiz_ciz('k0','k0s',a,b,5*nz(t*2.0,1)+3+2.0*tr*math.sin(t*31),1082,945,335); o=ust_uste(o,r,m)
    n=(.5+.5*np.roll(TX,int(t*90),1))*np.exp(-((XX-90*Q)/(230*Q))**2-((YY-720*Q)/(230*Q))**2); o=o+(np.float32([1,.86,.72])-o)*(np.clip(n,0,1)*.33)[...,None]
    is_=.15+.05*math.sin(t*1.7); return o+(gz(380,1040,220,130)*is_)[...,None]*np.float32([.2,.62,.95]),None
def sah_C(t):   # beş taş
    global UV; u=ss(8,16.4,t); y=ss(14.7,16.6,t); cam=(lerp(1.03,1.15,u)+.05*y,378,900,.5,.665+.05*y,lerp(-14,14,u),8); UV=bak('w0',cam); rz=1-ss(14.4,16,t); a,b=dal_salla(*UV,t,1.1*rz+.1); a,b=kay(OT,(7*nz(t*1.5,2)+5)*rz,1,a,b); a,b=kay(FW,5*nz(t*2.2,1)+4,1,a,b); a,b=kus(a,b,KW,t,.35*patla(t,(10.6,.6),(11.9,.6)),427,890,0)
    o=orn('w0',a,b); kap=sum(ss(O-.3,O,t) for O in OTR)/5; w=np.float32([1,.95,.90])
    if kap<1: o=o+(w-o)*(dolan(t,cam,.95*(1-kap)**.7*ss(8.5,9,t)))[...,None]
    tm=ss(14.75,15.0,t)
    if tm>0: o=o*(1-tm)+orn('w4',a,b)*tm
    o,isi=taslar(o,cam,t); o=golet(o,cam,t,1)
    o=o+(w*.93-o)*(P.akan(t,isle(cam,0,790,.3)[1],.55,.40)*rz*(.25+.75*np.clip((YY/Q-960)/160,0,1)))[...,None]
    pul=ss(14.75,14.95,t)*(.55+.45*math.exp(-max(0,t-14.95)*1.6)); e=OTR; sz=sum(ss(O,O+.3,t) for O in e[:4])/4*.35+pul
    if sz>0: # derzlerden sızan ışık
        gx,gy,_=isle(cam,384,948,.62); d=np.hypot((XX-gx)/1.25,YY-gy); o=o+((np.exp(-d/70)*.26+np.exp(-d/330)*.17)*sz)[...,None]*np.float32([.22,.60,1])
    return ondal(o,t,1-ss(14.6,16,t)*.0,-60,-200,-1),isi
def cam_D(t):
    if t<19.5: u=ss(14.8,19.2,t); z=ss(16.7,18.9,t); return (lerp(1.05,1.10,u)+2.0*z**1.5,lerp(378,415,z),lerp(700,752,z),lerp(.5,.6,z),lerp(.50,.57,z)+.03*(1-ss(14.8,17,t)),lerp(-10,10,u),6)
    z=1-ss(20.05,21.9,t); return (1.03+1.7*z**1.5,lerp(378,415,z),lerp(700,752,z),lerp(.5,.6,z),lerp(.52,.57,z),0,0)
def gunes(o,t,x,y,k):   # hacimli ışık
    r=np.arctan2(YY[::4,::4]-y,XX[::4,::4]-x); d=np.hypot(YY[::4,::4]-y,XX[::4,::4]-x); n=.5*np.sin(r*17+t*.12)+.35*np.sin(r*31-t*.16+2)+.25*np.sin(r*53+t*.1+4); a=np.clip(n*.8+.2,0,1)*np.exp(-d/1250)*np.clip(d/220,0,1); a=cv2.resize(yum(a,4),(W,H))[...,None]*k; return 1-(1-np.clip(o,0,1))*(1-a*np.float32([.74,.87,1]))
def sah_D(t):   # sabah, yukarıdan
    global UV; cam=cam_D(t); UV=bak('r2',cam); a,b=dal_salla(*UV,t,.12); z=max(0,math.sin((t-15.6)*2*math.pi/1.5))**2*(15.6<t<16.35 or 17.1<t<17.85); a,b=kay(KF,1.2*math.sin(t*3),-9*z,a,b); a,b=kay(filiz(378,772,730,22) if 'fr' not in AK else AK['fr'],2*nz(t,1),0,a,b)
    o=orn('r2',a,b); return gunes(o,t,W*.52,-260,.30),None
def sah_K(t):   # filiz ve kuş, sabah, yakın
    global UV; u=ss(16.8,21.8,t); cam=(lerp(1.20,1.05,u),440,880,.57,.65,lerp(12,-12,u),5); UV=bak('k6',cam)
    o=cv2.remap(K.zemin('k5s','k6',['k5s','k2s']),UV[0]*2+.5,UV[1]*2+.5,1,borderMode=cv2.BORDER_REFLECT101).astype(np.float32)/255
    T=19.10; e=baş(t,[(0,1,413,746,30.2),(18.05,.12,409,750,34),(18.55,.12,415,745,27),(T,.13,457,720,-5.1),(19.72,.11,453,722,1),(20.35,.12,459,719,-7)])
    kp=max(blink(t,18.32,20.0),ss(T-.03,T+.04,t)*(1-ss(T+.15,T+.28,t))); ka=ss(T,T+.2,t)
    p=dict(E=e[:2],a=e[2],kapak=kp,nefes=.012*math.sin(t*2*math.pi*.62)+.010*(1-ka),egX=-2*(1-ka)+.6*math.sin(t*.8),egY=2.5*(1-ka)-1.5*ka+2.5*patla(t,(T-.08,.22)),tit=0,kanat=0,kuyruk=-7*patla(t,(19.5,.3),(20.55,.3)),t=t,ruz=0)
    a,b=sabit(cam,der('k6',490,1080)); g=ss(T+.035,T+.065,t); r,m=K.ciz('k5s' if g<.5 else 'k2s',a,b,p); o=ust_uste(o,r,m)
    a,b=sabit(cam,der('k6',331,1085)); r,m=K.filiz_ciz('k5','k5s',a,b,3.2*nz(t*.7,1)+1.5*math.exp(-max(0,t-T)*3)*math.sin((t-T)*16)*(t>T),1082,931,331); o=ust_uste(o,r,m)
    o=gunes(o,t,-120,-160,.34); g=np.zeros((H//2,W//2),np.float32)
    for q in SR[:70]: x=(q[0]*W+30*math.sin(t*.7+q[1]*9)+14*t)%W; y=(q[2]*H*.75+H*.2-16*t+20*math.sin(t+q[3]*9))%H; cv2.circle(g,(int(x/2),int(y/2)),1 if q[4]<.7 else 2,.35+.5*q[5]*(.6+.4*math.sin(t*3+q[1]*20)),-1,cv2.LINE_AA)
    g=cv2.resize(yum(g,1)+yum(g,4)*1.5,(W,H)); return o+g[...,None]*np.float32([.35,.8,1])*.8,None
# --- ürün sahnesi ---
EB=None
def kv(t): return t-.6
P.kap=lambda t:(W*.5,H*.690,430.)
P.halka=lambda t:np.array([(lambda q:(q[0]+242*Q*q[2]*math.cos(a),q[1]+113*Q*q[2]*math.sin(a)))(hall(cam_D(t+.6))) for a in np.linspace(0,6.2832,48,endpoint=False)])
def sah_E(t):
    global UV; u=ss(21.5,27,t); cam=(lerp(1.42,1.34,u),378,958,.5,.722,lerp(-12,10,u),0); d=DP.setdefault('e0',np.clip((YY/H-.35)*1.4,0,1).astype(np.float32)); UV=bak('e0',cam); o=orn('e0',*UV); o=o*(1-SB)+yum(o,7)*SB if True else o; return gunes(o,t,-140,-200,.17),None
SB=np.clip(1-(YY/H-.50)/.09,0,1)[...,None]
BUZ=np.clip(gz(378,958,150,70)*2.4-.7,0,1)
def yansima(o,t):   # kavanozun buzdaki yansıması
    k=ss(23.0,24.0,t)
    if k<=0: return o
    s=430*1.24/(507*P.JO); ex,ey=W*.5,H*.690; m=np.array([ex,ey+430*.13])+(P.JM-P.JA)*s; yb=ey+430*.13; A=np.float32([[s,0,m[0]-P.JM[0]*s],[0,-s*.8,yb+ (yb-(m[1]-P.JM[1]*s))*.8-6]]); j=cv2.warpAffine(P.k,A,(W,H)); j=cv2.GaussianBlur(j,(0,0),5); f=np.clip(1-(YY-yb+20)/260,0,1)[...,None]*.42*k*np.clip(al(BUZ,*UV)*1.2,0,1)[...,None]; return o*(1-j[...,3:]*f)+j[...,:3]*f
SAH=dict(A=sah_A,B=sah_B,C=sah_C,D=sah_D,K=sah_K,E=sah_E)
NY=P.gur(H,W,210)
def halk(u,x,y,ters=False):   # yumuşak ışık halkası geçişi
    d=np.hypot((XX-x)/W,(YY-y)/W)/1.55+NY*.07
    if ters: d=1-d
    f=.30; e=lerp(-.08-f,1.12,u); return 1-np.clip((d-e)/f,0,1)**1*1.0
def sup(u,yon=1): d=(YY/H*.85+XX/W*.15)+NY*.10; e=lerp(-.6,1.1,u); return 1-np.clip((d-e)/.5,0,1)
GM=dict(AB=lambda u:halk(u,W*.5,H*.64),BC=lambda u:halk(u,W*.5,H*.62,True),CD=lambda u:halk(u,W*.5,H*.70),DK=lambda u:halk(u,W*.6,H*.57),KD=lambda u:halk(u,W*.6,H*.57,True),DE=lambda u:halk(u,W*.5,H*.62))
G=[('A','B',4.55,5.85),('B','C',8.7,10.0),('C','D',14.95,16.3),('D','K',17.4,18.7),('K','D',20.3,21.5),('D','E',21.9,23.3)]
VG=P.VG
def kare(t):
    isi=None; o=None
    for a,b,x,y in G:
        if x<t<y: 
            u=ss(x,y,t); p,i1=SAH[a](t); q,i2=SAH[b](t); l=min(1,max(0,(t-x)/(y-x))); l=l*.65+u*.35; m=GM[a+b](l); m=m*m*(3-2*m); kn=(m*(1-m)*4)[...,None]; m=m[...,None]; o=p*(1-m)+q*m+kn*(.05 if a+b!='DE' else 0)*np.float32([.7,.9,1]); isi=i1 if i1 is not None else i2; isi=isi*(u if b=='C' else 1-u) if isi is not None else None
    if o is None:
        s='A'
        for a,b,x,y in G:
            if t>=y: s=b
        o,isi=SAH[s](t)
    gun=ss(15,16.3,t); kk=ss(17.4,18.7,t)*(1-ss(20.3,21.5,t)); ur=ss(21.9,23.3,t)
    if t>23 : o=yansima(o,t)
    if t>21.1: o=P.kavanoz(o,kv(t))
    s=cv2.resize(o,(W//4,H//4),interpolation=cv2.INTER_AREA); br=np.clip(s-np.float32([.80,.76,.72]),0,1)*np.float32([.6,.85,1.1])*lerp(1,.25,gun)*(1-.7*ur)
    if isi is not None: br=br+isi
    bl=yum(br,6)*.6+yum(br,24)*.6; o=o+cv2.resize(bl,(W,H))
    yog=lerp(1,.20,gun)*(1-.55*(ss(4.6,5.8,t)-ss(8.8,10,t)))*(1-kk)*(1-.45*ur)
    if yog>.01:
        q=None
        if 15<t<22.6: X,Y,Z=hall(cam_D(t)); ic=gun; q=lambda x,y:1-ic*(((x-X)/(300*Q*Z))**2+((y-Y-20)/(150*Q*Z))**2<1)
        K=P.kar(t,P._s(t),yog,q); o=o+(np.float32([1,.98,.96])-o)*(K*lerp(.82,.85,gun))[...,None]
    o=o*lerp(VG,1,.55*gun); o=np.clip(o,0,1); c=lerp(1.10,1.05,gun); o=np.clip((o-.45)*c+.45,0,1)
    o=o+RN.normal(0,.009,(H//2,W//2)).astype(np.float32).repeat(2,0).repeat(2,1)[...,None]*.7
    o=P.yazi(o,t); return (np.clip(o*(.62+.38*ss(0,.6,t)),0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='tek':
        for t in map(float,sys.argv[2:]): cv2.imwrite(f'log/p_{t:05.2f}.jpg',cv2.resize(kare(t),(540,960),interpolation=cv2.INTER_AREA))
    else:
        i,m=int(sys.argv[2]),int(sys.argv[3]); n=int(SON*60); a,b=i*n//m,(i+1)*n//m
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','60','-i','-','-c:v','libx264','-preset','veryfast','-crf','12','-threads','1','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709',f'ara/_s{i}.mp4'],stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(kare(f/60).tobytes())
        p.stdin.close(); p.wait(); os.replace(f'ara/_s{i}.mp4',f'ara/s{i:03d}.mp4')
