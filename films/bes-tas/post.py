# post.py: kareleri birleştirir; kar, akan kar, ışık huzmesi, ışıma, gerçek ürün, canlı yazı (1080x1920, 60 fps)
import cv2,numpy as np,sys,json,subprocess,math,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
cv2.setNumThreads(1)
W,H=1080,1920; FT='/home/user/slayt/u/'; os.chdir('/home/user/krem')
def ss(a,b,x): x=min(1,max(0,(x-a)/(b-a))); return x*x*(3-2*x)
def lerp(a,b,t): return a+(b-a)*t
BAS={'A':0,'B':4.5,'C':8.7,'D':14.9,'E':20.9}; FPS={'A':8,'B':8,'C':10,'D':8,'E':3}
GEC=[('A','B',4.55,5.75),('B','C',8.8,10.0),('C','D',14.95,16.2),('D','E',21.3,22.7)]
# --- plan okuyucu ---
class Oku:
    def __init__(s,p): s.p=p; s.c=cv2.VideoCapture(f'ara/{p}.mp4'); s.i=-1; s.f=None; s.n=int(s.c.get(7))
    def al(s,t):
        k=max(0,min(s.n-1,int(round((t-BAS[s.p])*60))))
        if k>s.i+3 or k<s.i: s.c.set(1,k); s.i=k-1
        while s.i<k:
            r,f=s.c.read()
            if not r: break
            s.f=f; s.i+=1
        return s.f.astype(np.float32)/255
# --- halka ve kavanoz ağzı ---
KA=np.array([0,-5.4,3.15]); HE=np.array([0,-.12,.33]); fz=44/36*H
def iz(P,u=1.0):
    ka=np.array([lerp(.95,0,u),lerp(-1.75,-5.4,u),lerp(1.35,3.15,u)]); he=np.array([0,lerp(0,-.12,u),.33]); fo=lerp(40,44,u)/36*H
    z=he-ka; z/=np.linalg.norm(z); x=np.cross(z,[0,0,1]); x/=np.linalg.norm(x); y=np.cross(x,z); d=P-ka; k=d@z; return W/2+fo*(d@x)/k,H/2-fo*(d@y)/k
def halka(t,r=1.02,z=.68):
    u=ss(15.2,21.6,t); a=np.linspace(0,6.2832,48,endpoint=False); q=np.array([iz(np.array([r*math.cos(b),r*math.sin(b),z]),u) for b in a]); return q
k=cv2.imread('kavanoz_b.png',-1).astype(np.float32)/255; JO=k.shape[1]/507.; k[...,:3]*=k[...,3:]
JM=np.array([250,118])*JO; JR=205*JO   # krem ağzı merkezi ve yarıçapı
JA=np.array([253,470])*JO              # yere değen orta nokta
KP=json.load(open('kap.json'))
def kap(t):
    x=max(0,min(len(KP)-1.001,(t-20.9)*3)); i=int(x); a,b=KP[str(i)],KP[str(min(i+1,len(KP)-1))]; f=x-i
    g=lambda j,m:lerp(a[j][m],b[j][m],f); w=lerp(a[1],b[1],f); return W*g(0,0),H*(1-g(0,1)),w*W
def kavanoz(im,t):
    if t<20.55: return im
    q=halka(min(t,21.6)); c0=np.array([(q[:,0].min()+q[:,0].max())/2,(q[:,1].min()+q[:,1].max())/2]); r0=(q[:,0].max()-q[:,0].min())/2
    ex,ey,ew=kap(t); s1=ew*1.24/(507*JO); m1=np.array([ex,ey+ew*.13])+(JM-JA)*s1
    u=ss(21.35,23.35,t); s=lerp(r0/JR,s1,u); m=c0*(1-u)+m1*u
    M=np.float32([[s,0,m[0]-JM[0]*s],[0,s,m[1]-JM[1]*s]]); j=cv2.warpAffine(k,M,(W,H),flags=cv2.INTER_AREA if s<.7 else cv2.INTER_LINEAR)
    kr=ss(20.6,21.75,t); tum=ss(21.45,22.35,t)
    if tum<1:
        yy,xx=np.mgrid[0:H,0:W].astype(np.float32); e=np.sqrt(((xx-m[0])/(JR*s))**2+((yy-m[1])/(95*JO*s))**2); n=NZ[:H,:W]*.10
        mk=np.clip((kr*1.45-e-n+.0)/.30,0,1)*np.clip((1.04-e)/.06,0,1); tep=np.clip((m[1]-yy)/(140*JO*s),0,1)*np.clip(1.25-np.abs(xx-m[0])/(JR*s)*1.6,0,1); mk=np.maximum(mk,np.clip(tep*3,0,1)*np.clip((kr-.55)/.4,0,1)*(yy>m[1]-125*JO*s))
        a=np.maximum(mk,tum)[...,None]; j=j*a
    else:
        a=1
    if u>0:   # yere değme gölgesi
        g=np.zeros((H//4,W//4),np.float32); cv2.ellipse(g,(int(m1[0]/4)+6,int((m1[1]+(JA-JM)[1]*s1+ew*.05)/4)),(int(ew*.56/4),int(ew*.17/4)),0,0,360,1,-1); g=cv2.resize(cv2.GaussianBlur(g,(0,0),9),(W,H))*.42*ss(22.2,23.3,t); im=im*(1-g[...,None]*np.float32([.75,.9,1]))
    return im*(1-j[...,3:])+j[...,:3]*np.float32([.985,.985,.99])
# --- gürültü ---
R=np.random.default_rng(5)
def gur(h,w,s): 
    o=np.zeros((h,w),np.float32); a=1;tp=0
    for i in range(4): o+=a*cv2.resize(R.random((max(2,int(h/s*2**i)),max(2,int(w/s*2**i)))).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC); tp+=a; a*=.55
    return (o/tp-.5)*2.2
NZ=gur(H,W,160); T0=gur(512,512,64); T0=(T0+T0[::-1]+T0[:,::-1]+T0[::-1,::-1])*.6   # aynalı, dikişsiz döşenir
yy,xx=np.mgrid[0:H//2,0:W//2].astype(np.float32)
def akan(t,uf,hiz,k):   # akış haritası: rüzgâr yerdeki karı sürükler
    d=np.maximum(yy-uf/2,2); z=9000/d; x=(xx-W/4)*z*.012; q=np.zeros_like(xx)
    fl=.35*np.sin(z*.05+t*.7)
    for a,v,g in ((1,hiz,.6),(2.3,hiz*1.7,.4)): q+=g*cv2.remap(T0,((x*a*.35+v*t*60+fl*30)%511).astype(np.float32),((z*a*1.7+fl*18)%511).astype(np.float32),1,borderMode=cv2.BORDER_WRAP)
    q=np.clip(q*1.5-.18,0,1)*np.clip((yy-uf/2)/60,0,1); return cv2.resize(cv2.GaussianBlur(q,(0,0),2.0,sigmaY=.8),(W,H))*k
# --- kar taneleri: 4 derinlik ---
N=[(2000,1.0,1.1,0),(950,1.9,1.8,.6),(300,3.3,3.0,2.0),(60,6.,8,9)]
KR=[dict(p=R.random((n,2)),f=R.random((n,3)),v=v,r=r,b=b) for n,v,r,b in N]
def kar(t,sid,yog,q=None):
    # sid: rüzgâr 0..1
    top=np.zeros((H//2,W//2),np.float32); fa=TT(t)
    for L in KR:
        n=max(1,int(len(L['p'])*yog)); g=np.zeros((H//2,W//2),np.uint8); v=L['v']; vx,vy=lerp(18,620,sid)*v**.75,lerp(62,235,sid)*v**.75
        X=(L['p'][:n,0]*(W+400)+vx/max(1e-3,1)*0+fa[0]*v**.75*(.85+.3*L['f'][:n,0])+18*np.sin(t*1.3+L['f'][:n,1]*9)*v**.5)%(W+400)-200
        Y=(L['p'][:n,1]*(H+200)+fa[1]*v**.75*(.85+.3*L['f'][:n,2])+22*np.sin(t*.9+L['f'][:n,0]*8)*sid)%(H+200)-100
        dx,dy=vx/60*.9,vy/60*.9
        for x,y,f in zip(X,Y,L['f'][:n,0]):
            c=int(120+135*f)
            if q is not None and q(x,y)<f: continue
            cv2.line(g,(int(x*8),int(y*8)),(int((x+dx)*8),int((y+dy)*8)),c,max(1,int(L['r']*(.7+.6*f)/1.4)),cv2.LINE_AA,4)
        g=g.astype(np.float32)/255
        if L['b']: g=cv2.GaussianBlur(g,(0,0),L['b'])*(1+L['b']*.13)
        top=1-(1-top)*(1-np.clip(g*(.8 if L['b']<9 else .42),0,1))
    return cv2.resize(top,(W,H))
_s=lambda t:lerp(1,.10,ss(14.6,17.0,t))
_k=np.cumsum([[lerp(18,620,_s(i/60))/60,lerp(62,235,_s(i/60))/60] for i in range(1800)],0)
TT=lambda t:_k[min(1799,int(t*60))]
# --- yazı ---
F=lambda s,w=400:(lambda f:(f.set_variation_by_axes([w]),f)[1])(ImageFont.truetype(FT+'jost.ttf',s))
vo=lambda t0,a:(lambda x:t0+x-a)
a0,a1,a2,a3,a4,a5=vo(1.2,.20),vo(5.5,3.64),vo(10.2,7.45),vo(13.95,10.60),vo(16.4,12.5),vo(18.5,14.4)
AC,KO=(255,255,255),(24,38,58)
Y=[(1.15,4.7,AC,[[('Soğuk,',a0(.24))],[('önce',a0(1.04)),('en',a0(1.52)),('küçük',a0(1.76))],[('boşluğu',a0(2.08)),('bulur.',a0(2.56))]],'Cold always finds the smallest gap.'),
(5.5,9.15,AC,[[('Cildinin',a1(3.68)),('de',a1(4.12))],[('bir',a1(4.24)),('duvarı',a1(4.36)),('var.',a1(4.76))],[('Adı,',a1(5.36)),('cilt',a1(6.0)),('bariyeri.',a1(6.24))]],'Your skin has a wall too: the skin barrier.'),
(10.2,13.7,AC,[[('Beş',a2(7.488)),('tür',a2(7.6)),('seramid,',a2(7.84))],[('hafif',a2(8.64)),('bir',a2(9.0)),('dokunuşla',a2(9.12))],[('yerini',a2(9.68)),('bulur',a2(10.08))]],'Five ceramides settle in with a light touch,'),
(13.92,15.85,AC,[[('ve',a3(10.64)),('bariyeri',a3(10.8))],[('güçlendirir.',a3(11.28))]],'and strengthen the barrier.'),
(16.35,18.35,KO,[[('Dışarıda',a4(12.544)),('kış',a4(13.12)),('sürer.',a4(13.36))]],'Outside, winter goes on.'),
(18.5,20.75,KO,[[('İçeride,',a5(14.448)),('sakinlik.',a5(15.28))]],'Inside, calm.'),
(22.45,27.2,KO,[[('EcoBe',22.5)],[('Ceramide',23.22),('Cream',23.86)]],'Üretim yeri: Kore. Made in Korea.')]
VURGU={'boşluğu','duvarı','bariyeri.','seramid,','güçlendirir.','sakinlik.'}
def hazirla():
    O=[]
    for a,b,c,sat,en in Y:
        S=[]; y=206
        for l in sat:
            x=78
            for w,t in l:
                fn=F(98,400); bx=fn.getbbox(w); g=Image.new('L',(bx[2]+60,170)); ImageDraw.Draw(g).text((30,20),w,font=fn,fill=255); S.append((np.asarray(g,np.float32)/255,x-30,y-20,t)); x+=fn.getlength(w)+24
            y+=101
        fn=F(38,400); g=Image.new('L',(int(fn.getlength(en))+60,80)); ImageDraw.Draw(g).text((30,10),en,font=fn,fill=255); S.append((np.asarray(g,np.float32)/255,80-30,y+24,a+.2 if a<22 else 24.8)); O.append((a,b,np.float32(c[::-1])/255,S))
    return O
YZ=hazirla()
def yazi(im,t):
    for a,b,c,S in YZ:
        if not a-.1<=t<b: continue
        ck=1-ss(b-.42,b,t)
        for g,x,y,t0 in S:
            p=ss(t0-.1,t0+.42,t)*ck
            if p<=0: continue
            q=cv2.GaussianBlur(g,(0,0),.01+(1-p)*9) if p<.98 else g; dy=(1-ss(t0-.1,t0+.5,t))*34-(1-ck)*22
            M=np.float32([[1,0,x],[0,1,y+dy]]); h,w=g.shape; y0=max(0,int(y-50)); y1=min(H,int(y+h+60)); m=cv2.warpAffine(q,M-np.float32([[0,0,0],[0,0,y0]]),(W,y1-y0))*p
            if c[0]>.5: sh=cv2.GaussianBlur(m,(0,0),10)*.34; im[y0:y1]*=1-sh[...,None]
            else: sh=np.clip(cv2.GaussianBlur(m,(0,0),13)*.75,0,.5)[...,None]; im[y0:y1]=im[y0:y1]*(1-sh)+np.float32([.97,.96,.95])*sh
            im[y0:y1]=im[y0:y1]*(1-m[...,None])+c*m[...,None]
    return im
# --- kare ---
OK={}
YX=np.mgrid[0:H//4,0:W//4].astype(np.float32); RA=np.arctan2(YX[0]-(-70),YX[1]-290); RD=np.hypot(YX[0]+70,YX[1]-290)
VG=1-.30*np.clip((np.hypot((np.arange(W)[None]-W/2)/W*1.25,(np.arange(H)[:,None]-H/2)/H)-.38)/.45,0,1)[...,None].astype(np.float32)**1.6
def plan(p,t):
    if p not in OK: OK[p]=Oku(p)
    im=OK[p].al(t)
    if p=='A': im=im+(np.float32([1,.97,.93])*.85-im)*akan(t,lerp(1060,1090,t/6),.55,.42)[...,None]
    if p=='C': im=im+(np.float32([1,.97,.93])*.85-im)*akan(t,1160,.55*_s(t),.40*lerp(.35,1,_s(t)))[...,None]
    return im
def kare(t):
    act=[p for p in 'ABCDE' if BAS[p]<=t]; im=None
    for a,b,x,y in GEC:
        if x<t<y: u=ss(x,y,t); im=plan(a,t)*(1-u)+plan(b,t)*u
    if im is None: p='A' if t<=4.55 else 'B' if t<=8.8 else 'C' if t<=14.95 else 'D' if t<=21.3 else 'E'; im=plan(p,t)
    sak=ss(15,17,t)
    # hacimli ışık: açık havada güneş huzmeleri; taşların arasından sızan sıcak ışık
    if sak>0:
        n=sum(a*np.sin(RA*f+o+t*v) for a,f,o,v in ((.5,17,0,.10),(.35,31,2,-.13),(.25,53,4,.09))); ra=np.clip(n*.8+.15,0,1)*np.exp(-RD/330)*np.clip(RD/60,0,1); ra=cv2.resize(cv2.GaussianBlur(ra,(0,0),3),(W,H))*.30*sak; im=1-(1-np.clip(im,0,1))*(1-ra[...,None]*np.float32([.62,.84,1]))
    if sak>0:   # sabah karı: gölge serin, ışık temiz beyaz
        gg=np.float32([1.20,1.115,1.045]); y2=im*(1+(gg-1)*sak); im=np.where(y2>.8,.8+.2*np.tanh((y2-.8)/.2),y2)
    im=kavanoz(im,t)
    # ışıma
    s=cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA); br=np.clip(s-np.float32([.86,.74,.60]),0,1)*np.float32([.5,.8,1.25]) if t<15.6 else np.clip(s-.90,0,1)*.5
    bl=cv2.GaussianBlur(br,(0,0),7)*.7+cv2.GaussianBlur(br,(0,0),26)*.6; im=im+cv2.resize(bl,(W,H))*(1.1 if t<15.6 else .7)
    # kar
    yog=lerp(1,.17,ss(14.8,17,t)); yog*=1-.62*(ss(4.6,5.8,t)-ss(8.8,10,t)); q=None
    if 15.5<t<22:
        h=halka(min(t,21.6)); cx,cy,rx,ry=(h[:,0].min()+h[:,0].max())/2,(h[:,1].min()+h[:,1].max())/2,np.ptp(h[:,0])/2,np.ptp(h[:,1])/2; ic=ss(16,18,t); q=lambda x,y:1-ic*(1 if ((x-cx)/rx)**2+((y-cy)/ry)**2<1.15 else 0)
    if t>22: yog=.11
    K=kar(t,_s(t),yog,q); im=im+(np.float32([1,.985,.965])*lerp(.92,1,sak)-im)*(K*lerp(.80,.72,sak))[...,None]
    im=im*VG if t<15 else im*lerp(1,VG,.55)
    # renk: gece mavisi biraz koyu ve temiz, sabah sıcak
    im=np.clip(im,0,1); c=lerp(1.34,1.10,sak); im=np.clip((im-.44)*c+lerp(.425,.44,sak),0,1)
    im=im+R.normal(0,.011,(H//2,W//2)).astype(np.float32).repeat(2,0).repeat(2,1)[...,None]*.7
    im=yazi(im,t); g=ss(0,.5,t); return (np.clip(im*g,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='tek':
        for t in map(float,sys.argv[2:]): cv2.imwrite(f'log/p_{t:05.2f}.jpg',cv2.resize(kare(t),(432,768),interpolation=cv2.INTER_AREA))
    else:
        i,m,son=int(sys.argv[2]),int(sys.argv[3]),26.5; n=int(son*60); a,b=i*n//m,(i+1)*n//m
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','60','-i','-','-c:v','libx264','-preset','veryfast','-crf','12','-threads','1','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709',f'ara/son{i}.mp4'],stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(kare(f/60).tobytes())
        p.stdin.close(); p.wait()
