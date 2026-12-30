# döner şişe kareleri: gölge/ışık yerinde kalır, yalnız etiket mürekkebi silindirde kayar
import cv2,numpy as np,sys
n=sys.argv[1]; N=48
a=cv2.imread(f'b/{n}.png',-1).astype(np.float32); h,w=a.shape[:2]; al=a[...,3]; c=a[...,:3]
if n=='gulsuyu':
    bos=c.copy()
    for y in range(h):
        xs=np.where(al[y]>128)[0]
        if len(xs)<20 or y<h*.29: continue
        l,r=xs[0],xs[-1]; p,q=int(l+(r-l)*.085),int(r-(r-l)*.085); t=np.linspace(0,1,q-p)[:,None]; bos[y,p:q]=c[y,p]*(1-t)+c[y,q]*t
    bos[int(h*.29):]=cv2.GaussianBlur(bos,(41,15),0)[int(h*.29):]*.6+bos[int(h*.29):]*.4
else:
    kp=cv2.morphologyEx(c,cv2.MORPH_CLOSE,np.ones((35,35),np.uint8)); ink=((kp-c).max(2)>7)&(al>200); u,v=dict(kopuk=(.05,.82),ampul=(.44,.955),krem=(.40,.88))[n]
    ink[:int(h*u)]=0; ink[int(h*v):]=0; er=cv2.erode((al>200).astype(np.uint8),np.ones((1,25),np.uint8))>0; ink&=er
    ink=cv2.dilate(ink.astype(np.uint8),np.ones((9,9),np.uint8)); k=2
    s_=cv2.resize(c,None,fx=1/k,fy=1/k,interpolation=cv2.INTER_AREA).astype(np.uint8); i_=cv2.resize(ink,(s_.shape[1],s_.shape[0]),interpolation=cv2.INTER_NEAREST)
    f_=cv2.resize(cv2.inpaint(s_,i_,5,cv2.INPAINT_TELEA),(w,h)).astype(np.float32); f_=cv2.GaussianBlur(f_,(0,0),4); W_=cv2.GaussianBlur(ink.astype(np.float32),(0,0),2)[...,None]; bos=c*(1-W_)+f_*W_
oran=c/np.maximum(bos,4)
if n!='gulsuyu': oran[ink==0]=1
L=np.zeros(h);R=np.zeros(h)
for y in range(h):
    xs=np.where(al[y]>128)[0]
    if len(xs): L[y],R[y]=xs[0],xs[-1]
    else: L[y],R[y]=w*.4,w*.6
M=(L+R)/2; Y=np.maximum((R-L)/2,1); X=(np.arange(w)[None]-M[:,None])/Y[:,None]; X=np.clip(X,-.999,.999); fi=np.arcsin(X)
my=np.repeat(np.arange(h,dtype=np.float32)[:,None],w,1); g=round(520*w/h) if 0 else w
for i in range(N):
    f=(fi-2*np.pi*i/N+np.pi)%(2*np.pi)-np.pi; on=np.abs(f)<np.pi/2; mx=(M[:,None]+np.sin(f)*Y[:,None]).astype(np.float32)
    o=cv2.remap(oran,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); k=np.clip((np.pi/2-np.abs(f))/.08,0,1)[...,None]; o=o*k+(1-k)
    if n=='gulsuyu': o=np.where(my[...,None]<h*.29,oran,o)
    out=np.dstack([np.clip(bos*o,0,255),al]) if i else a; cv2.imwrite(f'b/d_{n}_{i:02d}.webp',out.astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,92])
