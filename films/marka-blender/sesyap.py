# ses: müzik + klavye + BAŞTAN SONA fare kliği (klik.json ekrandaki halkalarla aynı kareler)
import json,numpy as np,random,subprocess as sp,sys
from bak import ac,R
import klik
random.seed(4); HOOK=48; TOP=1950
B=[json.load(open(f'f/b{i}/log.json')) for i in range(1,10)]; KL=klik.liste(HOOK,B,TOP); json.dump(KL,open('klik.json','w'))
T=TOP/60; n=int(T*R); X=np.zeros((n,2),np.float32); FX=X.copy(); CL=X.copy()
def koy(D,a,t,g=1.,f1=.001,f2=.02,pan=0):
    a=a.copy(); n1,n2=int(f1*R),int(f2*R); a[:n1]*=np.linspace(0,1,n1)[:,None]; a[-n2:]*=np.linspace(1,0,n2)[:,None]; a[:,0]*=1-max(0,pan); a[:,1]*=1+min(0,pan); i=int(t*R)
    if i<0: a=a[-i:]; i=0
    a=a[:len(D)-i]; D[i:i+len(a)]+=a*g
# müzik: filmin kendi bestesi, final render müziğin zirvesine denk gelir
m=ac('ses/m1.mp3'); REN=(HOOK+sum(map(len,B)))/60; bas=max(0.,31.2-T+.6); m=m[int(bas*R):int(bas*R)+n]; g=np.interp(np.arange(len(m))/R,[0,8,17,T],[2.3,1.7,1.1,1.]); koy(X,m*g[:,None],0,1.,.25,.4)
def dilim(f,ts,u):
    a=ac(f); L=[]
    for t in ts: s=a[int((t-.006)*R):int((t+u)*R)]; L.append(s/abs(s).max())
    return L
K=dilim('ses/klavye.mp3',[.71,.83,.98,1.13,1.23,1.34,1.49,1.8,2.0,2.4,2.55,2.69],.085); C=klik.dilimler(); C=[c/np.sqrt((c[:1600]**2).mean()) for c in C]
v=ac('ses/vus.mp3'); v/=abs(v).max()
o=HOOK; sonk=-1; bol=[]; px={}
for L in B:
    bol.append(o/60)
    for k in range(len(L)):
        t=(o+k)/60; px[o+k]=(L[k][0]/1080-.5)*.6
        if k and L[k][3] and (L[k][3]!=L[k-1][3] or L[k][4]<L[k-1][4]) and t-sonk>.06: koy(FX,random.choice(K),t,.13*random.uniform(.7,1),pan=px[o+k]*.4); sonk=t
    o+=len(L)
son=None
for k in KL:
    c=random.choice([q for q in C if q is not son]); son=c; a=.074*random.uniform(.78,1.12)*(1 if k<REN*60+20 else .72); koy(CL,c,k/60,a,pan=px.get(k,random.uniform(-.2,.2)))
# ikinci, daha hafif klik katmanı: ana kliklerin arasını doldurur ("binlerce klik")
t=.06; say2=0
while t<T-.12:
    if min(abs(t-k/60) for k in KL)>.018: koy(CL,random.choice(C),t,.036*random.uniform(.6,1.2),pan=random.uniform(-.55,.55)); say2+=1
    t+=random.uniform(.045,.095)
print('ikinci katman',say2,'toplam sn başı',round((len(KL)+say2)/T,1))
CL=np.tanh(CL*1.6)/1.6
for t in bol: koy(FX,v[:int(.75*R)],t-.55,.07,.05,.15)
koy(FX,v,REN-.60,.35,.02,.3)
CL0=CL
# müzik kliğin altında hafifçe çekilir (2-6 kHz) ki klik hep duyulsun
from scipy.signal import butter,sosfilt
bnd=sosfilt(butter(2,[2000,7000],'band',fs=R,output='sos'),X,axis=0); X=X-.55*bnd
rm=lambda a:np.sqrt((a**2).mean()); print('klik',len(KL),'sn başı',round(len(KL)/T,1),'en uzun ara',max(b-a for a,b in zip(KL,KL[1:]))/60,'müzik/klik dB',round(20*np.log10(rm(X)/rm(CL)),1),'render',round(REN,2))
S=X*.40+FX*.9+CL; S[-int(.45*R):]*=np.linspace(1,0,int(.45*R))[:,None]
gn=0.
import re
for _ in range(4):
    sp.run(f'ffmpeg -v error -y -f f32le -ar 48000 -ac 2 -i - -af volume={gn:.2f}dB,aresample=192000,alimiter=limit=.60:attack=1:release=40:level=0,aresample=48000 -t {T} ses/mix.wav'.split(),input=S.astype(np.float32).tobytes())
    e=sp.run('ffmpeg -hide_banner -nostats -i ses/mix.wav -af ebur128 -f null -',shell=True,capture_output=True,text=True).stderr; gn+=-14-float(re.findall(r'I:\s+(-[\d.]+) LUFS',e)[-1])
sp.run(f'ffmpeg -v error -y -f f32le -ar 48000 -ac 2 -i - ses/klik.wav'.split(),input=CL.astype(np.float32).tobytes())
sp.run('ffmpeg -hide_banner -nostats -i ses/mix.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:|LRA:" | tail -3',shell=True)

h=lambda a:sosfilt(butter(3,[2000,7000],'band',fs=R,output='sos'),a.mean(1)); w=int(.25*R); a,b=h(CL),h(X*.40+FX*.9); d=[20*np.log10((abs(a[i:i+w]).max()+1e-9)/(np.sqrt((b[i:i+w]**2).mean())+1e-9)) for i in range(0,n-w,w)]
print('klik tepe / müzik bandı dB: en az',round(min(d[:-2]),1),'ortanca',round(float(np.median(d)),1))
