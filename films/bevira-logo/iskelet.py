# kalbin iki yarısı -> şerit (orta çizgi + iki kenar). Son hâl logoyla birebir aynı.
import cv2,numpy as np
S=4; m=cv2.imread('m_kalp.png',0); N=400
def yari(sol):
    a=m.copy(); mid=745*S
    if sol: a[:,mid:]=0
    else: a[:,:mid]=0; a=a[:,::-1]
    c,_=cv2.findContours((a>127).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(c,key=len)[:,0].astype(np.float64)/S
    c=np.stack([np.convolve(np.r_[c[-6:,k],c[:,k],c[:6,k]],np.ones(13)/13,'valid') for k in (0,1)],1)
    alt=c[:,1].argmax(); c=np.roll(c,-alt,0)
    xs=c[:,0].max()
    # kanca ucu: iç uç, y 250..300 arasında en alttaki sağ nokta
    k=[i for i in range(len(c)) if 240<c[i,1]<300 and c[i,0]>xs-40]; k=max(k,key=lambda i:c[i,1])
    A=c[:k+1]; B=np.r_[c[k:],c[:1]][::-1]
    def ornek(p,n):
        d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; t=np.linspace(0,d[-1],n); return np.stack([np.interp(t,d,p[:,i]) for i in (0,1)],1)
    A=ornek(A,700);B=ornek(B,700)
    # DTW eşleme
    D=np.hypot(A[:,None,0]-B[None,:,0],A[:,None,1]-B[None,:,1]); C=np.full_like(D,1e18);C[0,0]=0
    for i in range(700):
        for j in range(700):
            if i|j: C[i,j]=D[i,j]+min(C[i-1,j]+3 if i else 1e18,C[i,j-1]+3 if j else 1e18,C[i-1,j-1] if i and j else 1e18)
    p=[(699,699)]
    while p[-1]!=(0,0):
        i,j=p[-1]; o=[(C[i-1,j-1],(i-1,j-1)) if i and j else (1e19,None),(C[i-1,j]+3,(i-1,j)) if i else (1e19,None),(C[i,j-1]+3,(i,j-1)) if j else (1e19,None)]; p.append(min(o,key=lambda z:z[0])[1])
    p=np.array(p[::-1]); a_,b_=A[p[:,0]],B[p[:,1]]; o=(a_+b_)/2
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(o,axis=0).T))]; t=np.linspace(0,d[-1],N)
    # tekrar eden mesafeyi ayır
    d=d+np.arange(len(d))*1e-6
    f=lambda q:np.stack([np.interp(t,d,q[:,i]) for i in (0,1)],1)
    a_,b_=f(a_),f(b_)
    # hafif yumuşatma eşlemede (kenar üstünde kalır)
    return a_,b_,(a+0)
import sys
out=[]
for sol in (1,0):
    a,b,ref=yari(sol); g=np.zeros_like(ref)
    for i in range(N-1): cv2.fillConvexPoly(g,np.int32(np.round(np.array([a[i],a[i+1],b[i+1],b[i]])*S*16)),255,cv2.LINE_AA,4)
    r=ref>127; q=g>127; print('IoU',(r&q).sum()/(r|q).sum())
    if sol==0: a=a*[-1,1]+[m.shape[1]/S-1/S,0]; b=b*[-1,1]+[m.shape[1]/S-1/S,0]
    out.append(np.stack([a,b],1))
np.array(out,np.float32).tofile('veri/serit.bin')
im=cv2.cvtColor(m,cv2.COLOR_GRAY2BGR)//3
for r in out:
    for i in range(0,N,8): cv2.line(im,tuple(np.int32(r[i,0]*S)),tuple(np.int32(r[i,1]*S)),(0,255,255),3)
cv2.imwrite('t.png',cv2.resize(im[400:2600,1700:4300],None,fx=.35,fy=.35,interpolation=cv2.INTER_AREA))
