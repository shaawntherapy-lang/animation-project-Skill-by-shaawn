import sys,os,json,math,cv2,numpy as np,subprocess
from motor import *
FPS=60; SURE=10.0; rng=np.random.default_rng(11)
_D={}
def T(ad):
    if ad not in _D: _D[ad]=Doku(cv2.imread(f'u/{ad}.png',-1))
    return _D[ad]
HF=json.load(open('u/harf.json')); GM=np.load('u/gulm.npy')
def kelime(L,ad,t,t0,y,z,olc=1,cikis=9e9,ara=.045,yon=-1,a=1,x=0,sir=None):
    # harfler tek tek, uzayıp bulanarak yerine oturur
    h=HF[ad]
    for i in range(h['n']):
        k=(sir[i] if sir else i); u=yay(t0+k*ara,t0+k*ara+.34,t); g=cik(t0+k*ara,t0+k*ara+.30,t,3)
        if t<t0+k*ara: continue
        c=gir(cikis+k*.02,cikis+k*.02+.3,t,3) if t>cikis else 0
        L.append(K(T(f'h_{ad}{i}'),x+h['x'][i]*olc,y+yon*(1-g)*620+(-c*900),z,h['w'][i]*olc,sy=(1+(1-g)*1.5),sx=1-.25*(1-g)*(1 if g<1 else 0),a=a*min(1,g*2.2)*(1-c),ax=.5,ay=h['up']/h['h'],bl=(1-g)*14,r=(1-u)*-6))
def alt(L,ad,t,t0,y,z,olc=1,a=1,x=0):
    h=HF[ad]
    for i in range(h['n']):
        g=cik(t0+i*.025,t0+i*.025+.45,t,3)
        if g>0: L.append(K(T(f'h_{ad}{i}'),x+h['x'][i]*olc*(1+.25*(1-g)),y+26*(1-g),z,h['w'][i]*olc,a=a*g,ay=h['up']/h['h'],bl=(1-g)*8))
GG=1.0
# uçuşan yapraklar: rastgele ama sabit yollar
YP=[dict(d=f'y{i%8}',x=rng.uniform(-1,1),y=rng.uniform(-1,1),z=rng.uniform(-620,250),g=rng.uniform(95,170),w=rng.uniform(.5,1.4)*rng.choice([-1,1]),f=rng.uniform(0,6.28),v=rng.uniform(.6,1.2)) for i in range(26)]
BT=[dict(x=rng.uniform(-700,700),z=rng.uniform(-500,-60),g=rng.uniform(1,1.6)) for i in range(5)]
def yaprak(L,p,x,y,z,t,a=1,g=1,renk=None):
    s=math.sin(t*2.4*p['w']+p['f']); L.append(K(T(p['d']),x,y,z,p['g']*g,r=math.degrees(p['f'])+t*70*p['w'],sx=.35+.65*abs(s),a=a,renk=renk))
def s1(t):   # GÜL: 0 – 2.03
    L=[]; k=gir(1.42,2.06,t,3.2); cam=(0,236*ss(1.22,1.86,t),lerp(-40,30,t/1.4)+k*1085,math.sin(t*1.1)*1.2+k*32,40,26*(1-k)+4)
    b=1+.05*t; L.append(K(T('duvar'),0,-60+190*ss(1.22,1.86,t),420,1680*(1+.5*k)))
    kelime(L,'gul',t,.06,-290,150,1.0,sir=[1,0,2],ara=.06); alt(L,'rose',t,.42,-915,150,1.15)
    y=250+14*math.sin(t*2.2); w=940*(.80+.20*cik(-.25,.6,t,3)); r=-26*(1-cik(-.3,1.3,t,2.4))+t*5
    L.append(K(T('yum'),60,y+120,400,1500,sy=.8,a=.42,renk=(.16,.10,.22)))
    for i,z in ((0,95),(1,45),(2,0)):
        L.append(K(T(f'gul{i}'),0,y-20,z,w*(1+z/D),r=r*(1-.12*i),sy=1,ax=GM[0],ay=GM[1]))
        if i<2: L.append(K(T('yum'),0,y-20,z-1,w*(.40,.72)[i],a=(.35,.16)[i]*(1-.6*k),renk=(.10,.03,.25)))
    for p in [p for p in YP[:14] if abs(p['x'])>.5 or p['z']>0]:
        q=max(0,t-0)+.2; yaprak(L,p,p['x']*620,((p['y']*1100+q*170*p['v']+1300)%2600)-1300,p['z']*.9-60,t,a=1-ss(1.75,1.95,t))
    return L,cam,dict(ton=(1.0,1.0,1.02),isin=.9)
def s2(t):   # GÜL SUYU: 1.95 – 4.03
    q=t-2; L=[]; g=cik(-.12,.75,q,3.4); k=gir(1.44,2.06,q,3.0)
    HX,HY=0,-44     # kameranın gireceği cam bölge
    cam=(lerp(0,HX,ss(1.2,1.75,q)),lerp(0,HY,ss(1.2,1.75,q)),-40+q*50+k*975,math.sin(q)*.8-(1-g)*16-k*10,10,20)
    L.append(K(T('buhar_arka'),30,-70,380,1700*(1.35-.35*g),ay=.5,renk=(1.05,1.05,1.12)))
    for i in range(4): L.append(K(T('yum'),-240+i*190+40*math.sin(q+i*2),-80-q*60-i*70,300,900,a=.10,renk=(.75,.72,.85)))
    kelime(L,'gulsuyu',t,2.42,-420,170,.90,ara=.03); alt(L,'rosewater',t,2.78,-745,170,1.15)
    # masa ve şişe
    zy=640; L.append(K(T('buhar_on'),0,zy,0,1160*(1.18-.18*g),ay=.80,sab=False))
    d=.5; h=0 if q>=d+.0 else ((d-q)/.42)**1.0
    H=1000; W0=H*702/2000; dus=-1500*gir(0,1,max(0,min(1,h)),1.0); ez=0
    if q>d: v=q-d; dus=-34*abs(math.sin(min(v*11,math.pi)))*math.exp(-v*6) if v<.29 else 0
    r=(-9*max(0,min(1,h)))+(2.6*math.exp(-(q-d)*5)*math.sin((q-d)*20) if q>d else 0)
    if q>.08:
        yk=1-min(1,abs(dus)/900); by=zy+18
        L.append(K(T('yansi'),0,by-4,1,W0,sy=-.40,a=.34*yk,bl=7,ay=1.0,renk=(.75,.72,.85)))
        L.append(K(T('yum'),10,by-6,0,560+(1-yk)*300,sy=.17,a=.85*yk,renk=(.02,.015,.03)))
        L.append(K(T('yum'),0,-60,60,1250,a=.34*ss(.5,.9,q),renk=(.42,.45,.95),n=1))
        L.append(K(T('sise'),0,by+dus,0,W0,r=r,ay=.996,renk=(.93,.96,1.0)))
    # çarpınca sıçrayan su
    if q>d:
        v=q-d
        for i in range(46):
            a=DR[i]; vy=a[1]*1250; x=a[0]*640*v*(1.0)+math.copysign(150,a[0]); y=by-(vy*v-1650*v*v); 
            if y<by+25: L.append(K(T('yum'),x,y,a[2]*120-40,a[3]*15,sy=1+min(1.2,abs(vy-3300*v)/900),a=.9*(1-ss(.55,.95,v)),renk=(.93,.90,1.0),n=1))
        L.append(K(T('yum'),0,by-6,-1,300+1500*cik(0,.8,v,2),sy=.13,a=.35*(1-ss(.05,.7,v)),renk=(.8,.75,.95),n=1))
    # gülden dışarı savrulan yapraklar
    for i,p in enumerate(YP):
        an=p['f']; e=cik(-.15,1.1,q,2.2); R=(150+980*e)*(.75+.4*abs(p['x'])); yy=math.sin(an)*R*1.35+q*q*90; yaprak(L,p,math.cos(an)*R,yy,p['z']*.75-60,t,a=(1-ss(1.55,1.85,q))*(1 if i%3 else 1-ss(.4,.8,q)),g=1.25,renk=(.72,.70,.84))
    if k>.0 and q>1.6: L.append(K(T('yum'),HX,HY,-20,900*k,a=.75*k,renk=(.55,.82,1.0),n=1))
    return L,cam,dict(ton=(1.0,1.0,1.0),isin=1.1)
DR=[(rng.normal(0,.55),rng.uniform(.25,1.0),rng.uniform(-1,1),rng.uniform(.7,2.2)) for _ in range(46)]
def s3(t):   # BUĞDAY: 3.95 – 6.06
    q=t-4; L=[]; g=cik(-.1,.9,q,3); k=gir(1.45,2.06,q,3); X=k*2500
    cam=(X*.55-45+q*45,40-30*g,lerp(-260,-40,g)+q*85,-k*3,480,15)
    gy=1700; yg=.405*gy*1.7778
    L.append(K(T('gok'),X*.45,-60,900,2900,ay=.40)); L.append(K(T('yum'),X*.45+640,30,880,2300,a=.85,renk=(.55,.86,1.0),n=1)); L.append(K(T('yum'),X*.45+640,40,880,620,a=.9,renk=(.8,.96,1.0),n=1))
    kelime(L,'bugday',t,4.22,290,640,1.30,ara=.035,yon=1) ; 
    L.append(K(T('dag'),X*.4,300,500,1980,ay=.44)); alt(L,'wheat',t,4.62,-420,640,1.75)
    L.append(K(T('yum'),X*.4,400,480,2600,sy=.16,a=.38,renk=(.62,.84,1.0)))
    s=math.sin(q*2.1)
    for z,yb,gw,a0,xo in ((40,2050,1600,1,130),(40,2050,1600,1,1660),(-240,1780,1350,1,-160),(-240,1780,1350,1,1150)):
        rk=(.9,.95,1.0) if z>0 else (.72,.84,.98); L.append(K(T('basak'),xo+X*(.35 if z>0 else .2),yb+(1-g)*(200-z*.6),z,gw,r=(1.0+.5*(z<0))*s+.4*math.sin(q*5+z),ax=.5,ay=.93,renk=rk))
    for i,b in enumerate(BT[:3]): L.append(K(T('yum'),b['x']+q*40,-100+i*170-q*30,-300,26,a=.5,renk=(.6,.88,1.0),n=1))
    for i in range(26):
        x,y,z,g0=TZ[i]; L.append(K(T('yum'),x*1100+q*70+X*.3,y*800-q*40+20*math.sin(q*2+i),z,g0,a=.55*(.6+.4*math.sin(q*4+i)),renk=(.6,.88,1.0),n=1))
    return L,cam,dict(ton=(.98,1.0,1.02),isin=1.2,kay=k)
TZ=[(rng.uniform(-1,1),rng.uniform(-1,1),rng.uniform(-300,400),rng.uniform(8,22)) for _ in range(60)]
def s4(t):   # UN: 5.9 – 8.1
    q=t-6; L=[]; g=cik(-.12,.62,q,3.4); X=-(1-g)*1500; k=gir(1.55,2.05,q,2.6)
    vur=.5; sar=0
    if q>vur: sar=math.exp(-(q-vur)*9)*math.sin((q-vur)*52)*13
    cam=(X,-20+sar,-10+q*26+k*150,-(1-g)*3,10,18)
    L.append(K(T('taszemin_arka'),X*.55,-60,380,1900))
    kelime(L,'un',t,6.36,-345,190,1.12,ara=.07); alt(L,'flour',t,6.72,-1010,190,1.15)
    zy=600; L.append(K(T('zemin'),X*.5-900,zy,2,1500,ay=0.0725)); L.append(K(T('taszemin_on'),X*.5,zy,0,1300,ay=.735))
    H=860; W0=H*913/1470; h=max(0,(vur-q)/.36) if q<vur else 0; dus=-1500*min(1,h); by=zy+34; sy=1
    if q>vur: sy=1-.045*math.exp(-(q-vur)*9)*math.cos((q-vur)*26)
    r=7*min(1,h)
    if q>.1:
        yk=1-min(1,abs(dus)/900); L.append(K(T('yum'),70,by-10,0,980,sy=.17,a=.72*yk,renk=(.03,.05,.06))); L.append(K(T('yum'),0,by-2,0,700,sy=.07,a=.9*yk,renk=(.02,.03,.04)))
    v=q-vur
    if v>0:
        e=cik(0,1.0,v,3.2); f=1-ss(.35,1.25,v)
        L.append(K(T('patla'),0,by+130,60,700+1150*e,ay=.80,a=.95*f,n=1)); 
    if q>.1: L.append(K(T('un'),0,by+dus,0,W0,r=r,sy=sy,sx=2-sy,ay=.996,renk=(.90,.95,.98)))
    if v>0:
        for s_ in (-1,1): L.append(K(T('patla'),s_*(300+130*e),by+90,-60,520+520*e,r=s_*38,ay=.80,a=.8*f,n=1))
        for i in range(16): L.append(K(T('yum'),(i-7.5)*110*(.5+e),by+20-30*abs(math.sin(i*3)),-80,300+300*e,sy=.6,a=.28*f,renk=(.86,.93,.97)))
        for i in range(60):
            x,y,z,g0=TZ[i]; L.append(K(T('yum'),x*760*(.3+.7*e),by-(y+1)*620*e+v*60,z*.5-60,g0*.55,a=.8*(1-ss(.8,1.5,v)),renk=(.86,.93,.97),n=1))
    # son: un bulutu ekranı kaplar
    if k>0:
        for i in range(9): x,y,z,_=TZ[i]; L.append(K(T('yum'),x*420,500-y*300-700*k*(.5+.5*abs(y)),-160,500+2500*k,a=min(1,k*1.5),renk=(.86,.93,.965)))
    return L,cam,dict(ton=(1,1,1),isin=.8)
LZ=np.load('u/logo.npz'); lh,lw=LZ['kalp'].shape
for n_ in LZ.files: _D['l_'+n_]=Doku(np.dstack([np.full((lh,lw,3),(62,108,105) if n_=='kalp' else (31,13,109),np.uint8),LZ[n_]]))
def s5(t):   # BEVIRA: 7.95 – 10
    q=t-8; L=[]; g=cik(-.1,1.5,q,3); cam=(0,0,lerp(130,-20,g)+q*26,0,20,14)
    L.append(K(T('krem_arka'),0,-60,300,1560)); zy=610
    L.append(K(T('yum'),0,-520,280,1500,sy=.8,a=.5,renk=(.93,.97,1.0),n=1))
    ly=-510
    for n_,t0 in (('kalp',.22),('bevira',.42),('cizgi',.62),('organics',.72)):
        a=cik(t0,t0+.55,q,2.5); L.append(K(T('l_'+n_),0,ly+34*(1-a),60,820,a=a,bl=(1-a)*12))
    L.append(K(T('krem_on'),0,zy,0,1150,ay=.825)); by=zy+22
    for ad,x,H,asp,z in (('un',165,690,913/1470,30),('sise',-215,640,702/2000,0)):
        W0=H*asp; y=by-(14 if ad=='un' else 0); o=(1-cik(-.1,.5,q,3))*40
        L.append(K(T('yum'),x-70,y+2,z,W0*2.6,sy=.16,a=.75,renk=(.16,.22,.30))); [L.append(K(T('yum'),x+u*W0*.27,y+4,z,W0*.95,sy=.12,a=.8,renk=(.06,.09,.13))) for u in (-1,0,1)]
        L.append(K(T('siseopak' if ad=='sise' else ad),x,y-o*0,z,W0,ay=.996,renk=(.95,.98,1.0)))
    for i,(x,yy,gg,r) in enumerate(((-425,-22,105,20),(-45,4,95,200),(440,-16,100,100),(-345,16,80,300))): L.append(K(T('yum'),x-6,by+yy+gg*.12,-10,gg*1.5,sy=.34,a=.8,renk=(.12,.16,.25))); L.append(K(T(f'y{(i*3)%8}'),x,by+yy-gg*.22,-10,gg,r=r*.2,sy=.75))
    for p in YP[:9]: yaprak(L,p,math.copysign(430+230*abs(p['x']),p['x'])+30*math.sin(q+p['f']),p['y']*900-250+q*110*p['v'],p['z']*.6-140,t*.6,a=.95*ss(.1,.5,q),g=.9)
    f=1-ss(-.12,.36,q)
    for i in range(12): x,y,z,_=TZ[i]; L.append(K(T('yum'),x*500*(1+q*1.6),-y*650-q*160,-150,2300+700*q,a=.95*f,renk=(.86,.93,.965)))
    return L,cam,dict(ton=(1,1,1),isin=.7)
# geçişler: (başlangıç, süre)
yy,xx=np.mgrid[:H,:W].astype(np.float32)
def ciz_sahne(s,t):
    L,cam,_=s(t); o=np.zeros((H,W,3),np.float32)
    for k in L: ciz(o,k,cam)
    return o
def anlik(t):
    if t<1.94: return ciz_sahne(s1,t)
    if t<2.06:     # gülün göbeğinden içeri
        u=(t-1.94)/.12; a,b=ciz_sahne(s1,t),ciz_sahne(s2,t); r=np.hypot(xx-W/2,yy-H/2); m=np.clip((u*1500-r)/320+.2,0,1)[...,None]; m=m*m*(3-2*m); return a*(1-m)+b*m
    if t<3.93: return ciz_sahne(s2,t)
    if t<4.06:     # şişenin camından içeri
        u=(t-3.93)/.13; a,b=ciz_sahne(s2,t),ciz_sahne(s3,t); r=np.hypot(xx-W/2,(yy-H/2)*.8); m=np.clip((u*1500-r)/320+.2,0,1)[...,None]; m=m*m*(3-2*m); return a*(1-m)+b*m
    if t<5.90: return ciz_sahne(s3,t)
    if t<6.07:     # başak perdesiyle yana süpürme
        u=(t-5.90)/.17; a,b=ciz_sahne(s3,t),ciz_sahne(s4,t); m=np.clip((xx-(W+350)+u*(W+700))/300,0,1)[...,None]; o=a*(1-m)+b*m; c=(0,0,0,0,0,0); e=W/2+350-u*(W+700)
        for dx,gw in ((-60,2300),(200,2700)): ciz(o,K(T('basak'),e+dx,1500,-200,gw,r=-9,ay=.93,renk=(.62,.76,.92),bl=5),c)
        return o
    if t<7.95: return ciz_sahne(s4,t)
    if t<8.06: u=ss(7.95,8.06,t); return ciz_sahne(s4,t)*(1-u)+ciz_sahne(s5,t)*u
    return ciz_sahne(s5,t)
def sahne(t): return s1 if t<2 else s2 if t<4 else s3 if t<6 else s4 if t<8 else s5
OB=.72/FPS   # örtücü
def kare(i,hiz=False):
    t=i/FPS
    if hiz: n=1
    else:
        s=sahne(t); L0,c0,_=s(t); L1,c1,_=s(t+OB); m=hareket(L0,c0,L1,c1) if len(L0)==len(L1) else 70; n=30 if 5.86<t<6.12 else int(np.clip(m/5,2,22))
    o=np.zeros((H,W,3),np.float32)
    for j in range(n): x=anlik(t+OB*(j+.5)/n if n>1 else t); o+=(x*x)
    o=np.sqrt(o/n); return son(o,t,i),n
vg=1-.30*np.clip(np.hypot((xx-W/2)/W,(yy-H/2)/H)*1.35-.35,0,1)[...,None]**1.5
GR=[cv2.GaussianBlur(np.random.default_rng(j).normal(0,1,(H,W)).astype(np.float32),(0,0),.8)[...,None] for j in range(6)]
def son(o,t,i):
    _,_,p=sahne(t)(t); s=cv2.resize(o,(W//4,H//4),interpolation=cv2.INTER_AREA); b=np.clip(s-.72,0,1); b=cv2.GaussianBlur(b,(0,0),9)+.7*cv2.GaussianBlur(b,(0,0),28); b=cv2.resize(b,(W,H),interpolation=cv2.INTER_LINEAR); o=o+b*.55*p['isin']*(1-np.clip(o,0,1))
    # vuruş parlaması
    o=o*np.float32(p['ton']); x=np.clip(o,0,1); x=x+.10*(x*x*(3-2*x)-x); x=x*vg+GR[i%6]*.011
    return (np.clip(x,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='dene':
        for v in sys.argv[2:]: im,n=kare(round(float(v)*FPS)); cv2.imwrite(f'g/{float(v):05.2f}.jpg',im,[1,92]); print(v,n,flush=True)
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]); os.makedirs('p',exist_ok=True); p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -preset veryfast -qp 8 -pix_fmt yuv444p p/{a:04d}.mkv'.split(),stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(kare(i)[0].tobytes()); (i%10==0) and print(i,flush=True)
        p.stdin.close(); p.wait(); print('TAMAM')
