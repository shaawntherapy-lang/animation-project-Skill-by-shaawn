# mavi fondan kesme: başaklar, el, taneler -> doğrusal ışıkta, önceden çarpılmış RGBA (float16) + bulanık kademeler
import numpy as np,sys
from PIL import Image
from scipy import ndimage as nd
from scipy.signal import fftconvolve
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4).astype(np.float32)
def oku(p):return np.asarray(Image.open(p).convert('RGB'),np.float32)/255
def key(im,bg,altin=False):
    e=im[...,2]-np.maximum(im[...,0],im[...,1]); eb=bg[...,2]-np.maximum(bg[...,0],bg[...,1])
    a=1-np.clip(e/eb,0,1); a=np.clip((a-.06)/.88,0,1)
    c=(im-(1-a[...,None])*bg)/np.maximum(a[...,None],.05); c=np.clip(c,0,1); c[...,2]=np.minimum(c[...,2],c[...,1]*.92)
    if altin: c[...,2]=np.minimum(c[...,2],c[...,1]*.80); c[...,0]=np.maximum(c[...,0],c[...,1]*1.13)
    if altin: ka=nd.grey_opening(a,size=(11,11)); g=(np.clip(1-ka,0,1)*.62)[...,None]; y=c@np.array([.3,.55,.15],np.float32); c=c*(1-g)+np.clip(y[...,None]*np.array([1.30,.96,.56],np.float32),0,1)*g
    return np.dstack([lin(c)*a[...,None],a]).astype(np.float32)
def disk(r):
    n=int(np.ceil(r))+1; y,x=np.mgrid[-n:n+1,-n:n+1]; k=np.clip(r+.5-np.hypot(x,y),0,1); return (k/k.sum()).astype(np.float32)
def yaz(ad,im): # u,v başlık + float16
    with open('veri/'+ad,'wb') as f: np.array([im.shape[1],im.shape[0]],np.int32).tofile(f); im.astype(np.float16).tofile(f)
def kucult(im,k):
    h,w=im.shape[0]//k*k,im.shape[1]//k*k; return im[:h,:w].reshape(h//k,k,w//k,k,4).mean((1,3))
def bul(im,r): return np.dstack([fftconvolve(im[...,i],disk(r),mode='same') for i in range(4)]).clip(0)
if __name__=="__main__" and sys.argv[1]=='w':
    im=oku('b/w1.png')*.45+oku('b0/w1.png')*.55; H,W=im.shape[:2]
    bg=np.zeros_like(im); s=im[:,:,:]; m=(im[...,2]-im[...,0]>.45)
    for i in range(3): bg[...,i]=nd.gaussian_filter(np.where(m,im[...,i],0),60)/np.maximum(nd.gaussian_filter(m.astype(np.float32),60),1e-3)
    k=key(im,bg,True); ked=nd.binary_opening(k[::4,::4,3]>.5,iterations=3); l0,n=nd.label(ked); s0=nd.sum(ked,l0,range(1,n+1)); l0[~np.isin(l0,np.argsort(s0)[::-1][:5]+1)]=0
    ii=nd.distance_transform_edt(l0==0,return_distances=False,return_indices=True); lab=l0[ii[0],ii[1]].repeat(4,0).repeat(4,1)*(k[...,3]>.02); ob=nd.find_objects(lab); sz=nd.sum(k[...,3]>.12,lab,range(1,n+1)); ix=[i for i in range(len(ob)) if ob[i] is not None and sz[i]>5000]; ix=sorted(ix,key=lambda i:ob[i][1].start)
    print(n,[(ob[i][1].start,ob[i][1].stop,ob[i][0].start,int(sz[i])) for i in ix])
    for j,i in enumerate(ix):
        x0,x1=ob[i][1].start,ob[i][1].stop; q=k[:, x0:x1]*(lab[:,x0:x1]==i+1)[...,None]; l2,_=nd.label(nd.binary_dilation(q[...,3]>.05,iterations=3)); q=q*(l2==np.argmax(np.bincount(l2[q[...,3]>.8])))[...,None]; st=np.where(q[-12,:,3]>.5)[0].mean()
        if j==1: q[ob[i][0].start:ob[i][0].start+30,(x1-x0)//2-60:]=0
        P=130; q=np.pad(q[ob[i][0].start:H-8],((P,0),(P,P),(0,0))); st+=P
        print(j,q.shape,'sap x',st); open(f'veri/w{j}.txt','w').write(f'{st}')
        yaz(f'w{j}.0',q); yaz(f'w{j}.1',kucult(bul(q,3.5),2)); yaz(f'w{j}.2',kucult(bul(q,9),4)); yaz(f'w{j}.3',kucult(bul(q,22),8)); yaz(f'w{j}.4',kucult(bul(q,50),8))
if __name__=="__main__" and sys.argv[1]=='g':
    im=oku('kare/g1.png'); bg=np.zeros_like(im); bg[...]=im[4,4]; k=key(im,bg); lab,n=nd.label(k[...,3]>.3); sz=nd.sum(k[...,3]>.3,lab,range(1,n+1)); ob=nd.find_objects(lab)
    for j,i in enumerate(np.argsort(sz)[::-1][:6]):
        cy,cx=[int((o.start+o.stop)/2) for o in ob[i]]; q=k[cy-160:cy+160,cx-160:cx+160].copy()
        yaz(f'g{j}.0',q); yaz(f'g{j}.1',kucult(bul(q,4),2)); print(j,cx,cy)
if __name__=="__main__" and sys.argv[1]=='h':
    im=oku('b/h1.png'); bg=np.zeros_like(im); bg[...]=im[-6,6]; k=key(im,bg); yaz('h.0',k); yaz('h.1',kucult(bul(k,5),2)); print(k.shape,bg[0,0])
