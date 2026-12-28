# su çarkı: ön jant elipsi -> birim daire (elips + merkez -> izdüşüm), kutupsal açılım
import numpy as np,sys
from PIL import Image
from scipy import ndimage as nd
from scipy.optimize import least_squares
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4).astype(np.float32)
def elips(P):
    x,y=P[:,0]-P[:,0].mean(),P[:,1]-P[:,1].mean(); s=max(x.std(),y.std()); x/=s;y/=s
    A=np.c_[x*x,x*y,y*y,x,y]; a,b,c,d,e=np.linalg.lstsq(A,np.ones(len(x)),rcond=None)[0]
    Q=np.array([[a,b/2],[b/2,c]]); c0=-np.linalg.solve(2*Q,[d,e]); k=1+c0@Q@c0; w,V=np.linalg.eigh(Q/k)
    L=V@np.diag(1/np.sqrt(w))@V.T; return P.mean(0)+c0*s,L*s
def matris(P,C):
    c,L=elips(P); q=np.linalg.solve(L,C-c); b=np.hypot(*q); g=1/np.sqrt(1-b*b); n=q/b
    # Klein birim daire otomorfizmi: 0 -> q
    B=np.eye(3); B[:2,:2]+= (g-1)*np.outer(n,n); B[:2,2]=g*q; B[2,:2]=g*q; B[2,2]=g
    A=np.eye(3); A[:2,:2]=L; A[:2,2]=c; return A@B
def pr(M,x,y): v=M@np.stack([x.ravel(),y.ravel(),np.ones(x.size)]); return (v[0]/v[2]).reshape(x.shape),(v[1]/v[2]).reshape(x.shape)
G={
 'k2':dict(o=(280,235),k=1/3,P=[(228,650),(246,500),(303,345),(380,210),(480,118),(640,80),(800,118),(925,225),(1030,385),(1088,540),(250,800),(312,950),(400,1062)],C=(678,665)),
 'et':dict(o=(680/4,520/4),k=.75/4,P=[(190,630),(210,480),(262,330),(345,195),(445,105),(600,68),(760,105),(890,215),(985,350),(1045,520),(1062,640),(205,770),(270,920),(370,1040)],C=(637,632)),
}
if __name__=='__main__':
    for ad,src in(('k2','kare/k2.png'),('et','kaynak/etiket.png')):
        g=G[ad]; P=np.array(g['P'],float)*g['k']+g['o']; C=np.array(g['C'],float)*g['k']+g['o']; M=matris(P,C); np.save(f'veri/cark_{ad}.npy',M)
        im=lin(np.asarray(Image.open(src).convert('RGB'),np.float32)/255); N=900; t=np.linspace(-1.1,1.1,N); x,y=np.meshgrid(t,t); u,v=pr(M,x,y)
        o=np.dstack([nd.map_coordinates(im[...,i],[v,u],order=3) for i in range(3)]).clip(0,1); Image.fromarray((o**(1/2.2)*255).astype(np.uint8)).save(f'log/duz_{ad}.png')
        print(ad,M.round(3).tolist())
