import json,numpy as np,random
from bak import ac,R
import subprocess as sp
random.seed(4); T=30; X=np.zeros((T*R,2),np.float32); FX=X.copy()
m=ac('ses/m1.mp3'); br=1.875; dr=15.0
def koy(D,a,t,g=1.,f1=.008,f2=.02,pan=0):
    a=a.copy(); n1,n2=int(f1*R),int(f2*R); a[:n1]*=np.linspace(0,1,n1)[:,None]; a[-n2:]*=np.linspace(1,0,n2)[:,None]; a[:,0]*=1-max(0,pan); a[:,1]*=1+min(0,pan); i=int(t*R); 
    if i<0: a=a[-i:]; i=0
    a=a[:len(D)-i]; D[i:i+len(a)]+=a*g
q=m[:int(dr*R)]; g=np.linspace(1.35,1.75,len(q))[:,None]; koy(X,q*g,0,f1=.001); koy(X,m[int(dr*R):int((dr+9.375)*R)],dr,1.,.001,.12); 
koy(X,m[int(dr*R):int((dr+br)*R)],25.0,1.12,.001,.01); koy(X,m[int((dr+6*br)*R):],25.0+br,1.08,.001,.3)
def dilim(f,ts,u):
    a=ac(f); L=[]
    for t in ts:
        s=a[int((t-.006)*R):int((t+u)*R)]; L.append(s/abs(s).max())
    return L
K=dilim('ses/klavye.mp3',[.71,.83,.98,1.13,1.23,1.34,1.49,1.8,2.0,2.4,2.55,2.69],.085); C=dilim('ses/tik.mp3',[.69,1.59,2.47,4.43,5.34],.07)
v=ac('ses/vus.mp3'); v/=abs(v).max()
o=48; sonk=sonc=-1; nk=nc=0; bol=[]
for i in range(1,10):
    L=json.load(open(f'f/b{i}/log.json')); bol.append(o/60)
    for k in range(1,len(L)):
        t=(o+k)/60; p=(L[k][0]/1080-.5)*.5
        if L[k][2] and not L[k-1][2] and t-sonc>.075: koy(FX,random.choice(C),t,.20*random.uniform(.75,1),.001,.02,p); sonc=t; nc+=1
        if L[k][3] and (L[k][3]!=L[k-1][3] or L[k][4]<L[k-1][4]) and t-sonk>.06: koy(FX,random.choice(K),t,.17*random.uniform(.7,1),.001,.02,p*.4); sonk=t; nk+=1
    o+=len(L)
for t in bol: koy(FX,v[:int(.75*R)],t-.55,.10,.05,.15)
koy(FX,v,24.98-.60,.50,.02,.3); print('tuş',nk,'tık',nc,'bölüm',[round(b,2) for b in bol])
S=X+FX; S[-int(.5*R):]*=np.linspace(1,0,int(.5*R))[:,None]
sp.run('ffmpeg -v error -y -f f32le -ar 48000 -ac 2 -i - -af loudnorm=I=-14:TP=-1.8:LRA=11,aresample=48000 -t 30 ses/mix.wav'.split(),input=S.tobytes())
sp.run('ffmpeg -hide_banner -nostats -i ses/mix.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:|LRA:" | tail -3; ffmpeg -v error -y -i ses/mix.wav -lavfi showspectrumpic=s=1500x420:legend=0:stop=12000 log/mix.png',shell=True)
