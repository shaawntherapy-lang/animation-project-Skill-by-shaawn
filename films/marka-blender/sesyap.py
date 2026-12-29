# ses v2: klik yalnız imleç ekrandayken; sonda filmin KENDİ sesi (müzik + anlatım)
import json,numpy as np,random,subprocess as sp,re
from bak import ac,R
import klik,yavas as Y
from scipy.signal import butter,sosfilt
random.seed(4); B=Y.B(); HOOK=Y.HOOK; REC=sum(map(len,B)); REN=(HOOK+REC)/60; T=REN+Y.SON/60; n=int(T*R)
KL=klik.liste(HOOK,B); json.dump(KL,open('klik.json','w'))
X=np.zeros((n,2),np.float32); FX=X.copy(); CL=X.copy(); FI=X.copy(); rm=lambda a:np.sqrt((a**2).mean()+1e-12); db=lambda v:10**(v/20)
def koy(D,a,t,g=1.,f1=.001,f2=.02,pan=0):
    a=a.copy(); n1,n2=int(f1*R),int(f2*R); a[:n1]*=np.sin(np.linspace(0,np.pi/2,n1))[:,None]; a[-n2:]*=np.cos(np.linspace(0,np.pi/2,n2))[:,None]; a[:,0]*=1-max(0,pan); a[:,1]*=1+min(0,pan); i=int(t*R)
    if i<0: a=a[-i:]; i=0
    a=a[:len(D)-i]; D[i:i+len(a)]+=a*g
m=ac('ses/m1.mp3'); film=ac('/home/user/senfoni/ses/son.wav'); F0=Y.FILM0/60
# film anı t'de: müzik konumu = t-REN+F0+2.0. Öncesine müzik yetmez: en benzer yerden bir kez geri atla
def oz(p,u=1.6):
    a=m[int(p*R):int((p+u)*R)].mean(1); h=2048; W=np.hanning(4096); S=np.array([np.log1p(50*abs(np.fft.rfft(a[i:i+4096]*W))[4:600]) for i in range(0,len(a)-4096,h)]); return S/np.linalg.norm(S)
kay=REN-F0-2.0; en=(-1,)
for tj in np.arange(13,24,.25):
    b=oz(tj-kay)if tj-kay>=0 else None
    if b is None: continue
    for c0 in np.arange(0,2.5,.05):
        if tj+c0+1.7<30:
            s=float((oz(tj+c0)*b).sum())
            if s>en[0]: en=(s,tj,c0)
print('müzik geçişi benzerlik %.2f, sn %.2f'%(en[0],en[1])); _,tj,c0=en; cf=1.4
koy(X,m[int(c0*R):int((tj+c0+cf)*R)],0,1,.3,cf); FS=20.80; tf=REN+FS-F0
koy(X,m[int((tj-kay)*R):int((FS+2.0+.15)*R)],tj,1,cf,.15)
# film sesi 20,80 -> 24,72; sonra yalnız müzik (logo sesi girmeden)
koy(FI,film[int(FS*R):int(24.76*R)],tf,1,.15,.12)
g=rm(film[int(20.62*R):int(20.84*R)])/rm(m[int(22.62*R):int(22.84*R)]); print('müzik->film kazancı dB',round(20*np.log10(g),1)); g=np.clip(g,.3,2.)
koy(FI,m[int(26.64*R):int((26.64+T-(tf+24.64-FS))*R)],tf+24.64-FS,g*.8,.12,1.3)
t=np.arange(n)/R; X*=(g*np.interp(t,[0,1,2,REN-2.2,REN+.3,T],[.85,.85,.52,.52,1.,1.]))[:,None]
def dilim(f,ts,u):
    a=ac(f); L=[]
    for q in ts: s=a[int((q-.006)*R):int((q+u)*R)]; L.append(s/abs(s).max())
    return L
K=dilim('ses/klavye.mp3',[.71,.83,.98,1.13,1.23,1.34,1.49,1.8,2.0,2.4,2.55,2.69],.085); C=klik.dilimler(); C=[c/rm(c[:1600]) for c in C]; v=ac('ses/vus.mp3'); v/=abs(v).max()
o=HOOK; sonk=-1; bol=[]; px={}
for L in B:
    bol.append(o/60)
    for k in range(len(L)):
        q=(o+k)/60; px[o+k]=(L[k][0]/1080-.5)*.6
        if k and L[k][3] and (L[k][3]!=L[k-1][3] or L[k][4]<L[k-1][4]) and q-sonk>.16: koy(FX,random.choice(K),q,.13*random.uniform(.7,1),pan=px[o+k]*.4); sonk=q
    o+=len(L)
son=None
for k in KL: c=random.choice([q for q in C if q is not son]); son=c; koy(CL,c,k/60,.112*random.uniform(.8,1.1),pan=px[k])
CL=np.tanh(CL*1.5)/1.5
for q in bol[1:]: koy(FX,v[:int(.75*R)],q-.55,.05,.05,.15)
koy(FX,v,REN+.05,.30,.02,.3)
S=X+FX+CL+FI
sp.run(f'ffmpeg -v error -y -f f32le -ar 48000 -ac 2 -i - -af aresample=192000,alimiter=limit=.74:attack=2:release=60:level=0,aresample=48000 -t {T} ses/mix.wav'.split(),input=S.astype(np.float32).tobytes())
sp.run(f'ffmpeg -v error -y -f f32le -ar 48000 -ac 2 -i - ses/klik.wav'.split(),input=CL.astype(np.float32).tobytes())
def olc(a,b): e=sp.run(f'ffmpeg -hide_banner -nostats -ss {a} -to {b} -i ses/mix.wav -af ebur128=peak=true -f null -',shell=True,capture_output=True,text=True).stderr; return re.findall(r'I:\s+(-[\d.]+)',e)[-1],re.findall(r'Peak:\s+(-?[\d.]+)',e)[-1]
print('yapım',olc(1,REN),'film',olc(REN,T),'hepsi',olc(0,T)); print('klik',len(KL),'ilk/son sn',round(KL[0]/60,2),round(KL[-1]/60,2),'imleç biter',round(REN,2),'toplam',round(T,2))
w=int(.25*R); h=lambda a:sosfilt(butter(3,[2000,7000],'band',fs=R,output='sos'),a.mean(1)); a,b=h(CL),h(X+FX); d=[20*np.log10(abs(a[int(k/60*R):int(k/60*R)+4000]).max()/rm(b[int(k/60*R):int(k/60*R)+w])) for k in KL]; print('klik/müzik bandı dB en az',round(min(d),1),'ortanca',round(float(np.median(d)),1))
