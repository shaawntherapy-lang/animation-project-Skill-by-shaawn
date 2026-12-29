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
def liste(HOOK,B):
    """yalnız imleç ekrandayken: gerçek basışlar + imlecin hareket ettiği aralar; saniyede ~5-6, rahat tempo"""
    o=HOOK; out=[]; son=-99
    for L in B:
        P={o+k for k in range(1,len(L)) if L[k][2] and not L[k-1][2]}; bek=random.randint(8,13)
        for k in range(1,len(L)):
            f=o+k; g=f-son; yol=sum(abs(L[q][0]-L[q-1][0])+abs(L[q][1]-L[q-1][1]) for q in range(max(1,k-6),k+1))
            if g>=bek and (f in P or (g>=bek+3 and yol>6) or g>=24): out.append(f); son=f; bek=random.choice((8,9,9,10,11,13,15))
        o+=len(L)
    return out
if __name__=='__main__': print(len(dilimler()))
