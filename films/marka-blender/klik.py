# gerçek fare kayıtlarından tek tek klik dilimleri + kare listesi
import glob,json,numpy as np,random
from bak import ac,R
random.seed(7)
def dilimler():
    S=[]
    for f in sorted(glob.glob('ses/k/*.mp3')):
        a=ac(f); m=abs(a).max(1); e=np.array([m[i:i+240].max() for i in range(0,len(m)-240,240)]); t=.28*np.percentile(e,99.5); L=[]; i=2
        while i<len(e)-22:
            if e[i]>t and e[i]>2.5*max(e[max(0,i-3):i-1].max(),1e-4): p=i*240+int(np.argmax(m[i*240:i*240+240]))-96; s=a[max(0,p):p+int(.075*R)].copy(); s/=abs(s).max(); n=len(s); s[-1200:]*=np.linspace(1,0,1200)[:,None]; s[:24]*=np.linspace(0,1,24)[:,None]; L.append(s); i+=14
            else: i+=1
        print(f,round(len(a)/R,1),len(L)); S+=L[:14]
    return S
def liste(HOOK,B,TOP):
    """gerçek basışlar + aralar dolar: hiç susmaz, saniyede ~14"""
    K=set(); o=HOOK
    for L in B:
        for k in range(1,len(L)):
            if L[k][2] and not L[k-1][2]: K.add(o+k)
        o+=len(L)
    k=2; out=[]; son=-9
    while k<TOP-14:
        g=[q for q in range(k,k+6) if q in K]; q=g[0] if g else k+random.choice((3,4,4,5,6)); 
        if q-son<3: k+=1; continue
        out.append(q); son=q; k=q+2
    return out
if __name__=='__main__': print(len(dilimler()))
