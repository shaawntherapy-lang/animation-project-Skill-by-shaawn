# motor.py: 2,5 boyutlu katman kamerası. Gerçek perspektif, alan derinliği ve alt karelerle hareket bulanıklığı.
import cv2,numpy as np,math
W,H=1080,1920; D=1000.; cv2.setNumThreads(1)
def ss(a,b,x): x=min(1,max(0,(x-a)/(b-a))); return x*x*(3-2*x)
def cik(a,b,x,p=4): x=min(1,max(0,(x-a)/(b-a))); return 1-(1-x)**p           # hızlı gir, yumuşak dur
def gir(a,b,x,p=4): x=min(1,max(0,(x-a)/(b-a))); return x**p                    # yavaş başla, hızlan
def yay(a,b,x,z=.42,f=1.9):                                                      # aşma ve oturma
    if x<=a: return 0.
    u=(x-a)/(b-a); return 1-math.exp(-u*5*z*2)*math.cos(u*f*math.pi) if u<3 else 1.
def lerp(a,b,u): return a+(b-a)*u
class Doku:
    def __init__(s,bgra):   # düz alfa uint8 -> ön çarpımlı piramit
        a=bgra[...,3:].astype(np.float32)/255; p=np.dstack([bgra[...,:3]*a,bgra[...,3:]]).astype(np.uint8); p=cv2.copyMakeBorder(p,2,2,2,2,cv2.BORDER_CONSTANT,value=(0,)*4)
        s.p=[p]; s.h,s.w=p.shape[:2]; s.c={}
        while min(s.p[-1].shape[:2])>32: q=s.p[-1]; s.p.append(cv2.resize(q,(max(1,q.shape[1]//2),max(1,q.shape[0]//2)),interpolation=cv2.INTER_AREA))
    def al(s,olc,bul):   # olc: ekran/doku ölçeği, bul: ekranda bulanıklık (px)
        l=0
        while l<len(s.p)-1 and olc*2**(l+1)<=1.05: l+=1
        if bul<.7: return s.p[l],2.**-l
        b=bul/max(olc,1e-4); k=round(math.log2(b)*4)
        if k not in s.c:
            b=2**(k/4); l2=0
            while l2<len(s.p)-1 and b/2**l2>4: l2+=1
            q=s.p[l2]; r=int(b/2**l2*3)+2; q=cv2.copyMakeBorder(q,r,r,r,r,cv2.BORDER_CONSTANT,value=(0,)*4); s.c[k]=(cv2.GaussianBlur(q,(0,0),b/2**l2),l2,r)
        q,l2,r=s.c[k]; return q,(2.**-l2,r)
class K:   # katman
    __slots__=('d','x','y','z','g','r','sx','sy','a','n','bl','ax','ay','renk','sab')
    def __init__(k,d,x,y,z,g,r=0,sx=1,sy=1,a=1,bl=0,ax=.5,ay=.5,renk=None,n=0,sab=False): k.d,k.x,k.y,k.z,k.g,k.r,k.sx,k.sy,k.a,k.bl,k.ax,k.ay,k.renk,k.n,k.sab=d,x,y,z,g,r,sx,sy,a,bl,ax,ay,renk,n,sab
# n: 0 normal, 1 ekle (ışık)
def mat(k,cam):
    cx,cy,cz,rol,odak,ac=cam; dz=D+k.z-cz
    if dz<40: return None
    s=D/dz; o=k.g/k.d.w*s; r=math.radians(k.r+rol); c,q=math.cos(r)*o,math.sin(r)*o; R=math.radians(rol); X,Y=(k.x-cx)*s,(k.y-cy)*s; ex=W/2+X*math.cos(R)-Y*math.sin(R); ey=H/2+X*math.sin(R)+Y*math.cos(R)
    A=np.float64([[c*k.sx,-q*k.sy,0],[q*k.sx,c*k.sy,0]]); px,py=k.d.w*k.ax,k.d.h*k.ay; A[0,2]=ex-A[0,0]*px-A[0,1]*py; A[1,2]=ey-A[1,0]*px-A[1,1]*py
    bul=k.bl*s if k.sab else k.bl*s+ac*abs(1/dz-1/(D+odak-cz))*D*D/1000
    return A,o,min(bul,90)
def ciz(o,k,cam):
    if k.a<=.004: return
    m=mat(k,cam)
    if m is None: return
    A,s,b=m; q,l=k.d.al(s*max(abs(k.sx),.05),b)
    B=A.copy()
    if isinstance(l,tuple): B[:,:2]/=l[0]; B[:,2]-=B[:,0]*l[1]+B[:,1]*l[1]
    else: B[:,:2]/=l
    h,w=q.shape[:2]; P=B@np.float64([[0,w,0,w],[0,0,h,h],[1,1,1,1]]); x0,y0=np.floor(P.min(1)).astype(int); x1,y1=np.ceil(P.max(1)).astype(int)+1; x0,y0,x1,y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
    if x1<=x0 or y1<=y0: return
    B[0,2]-=x0; B[1,2]-=y0; t=cv2.warpAffine(q,B,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT).astype(np.float32)*(k.a/255)
    c=t[...,:3]; c=c*np.float32(k.renk) if k.renk is not None else c; R=o[y0:y1,x0:x1]
    if k.n==1: R+=c*(1-np.minimum(R,1))
    else: R*=1-t[...,3:]; R+=c
def hareket(L0,c0,L1,c1):
    m=0
    for a,b in zip(L0,L1):
        if max(a.a,b.a)<.02: continue
        A,B=mat(a,c0),mat(b,c1)
        if A is None or B is None: continue
        P=np.float64([[0,a.d.w,0,a.d.w,a.d.w/2],[0,0,a.d.h,a.d.h,a.d.h/2],[1]*5]); p,q=A[0]@P,B[0]@P
        ic=((np.clip(p[0],-200,W+200)==p[0])&(np.clip(p[1],-200,H+200)==p[1])); d=np.hypot(*(np.clip(p,-300,2300)-np.clip(q,-300,2300))); f=d[4] if not ic[:4].any() else d.max(); f/=1+max(A[2],B[2])/14; m=max(m,f)
    return m
