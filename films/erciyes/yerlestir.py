import numpy as np,sys
from PIL import Image
from scipy.ndimage import gaussian_filter,gaussian_filter1d
B='/home/user/bugday/';L='/home/user/logo/'
lin=lambda v:np.where(v<=.04045,v/12.92,((v+.055)/1.055)**2.4); g=lambda l:np.where(l<=.0031308,l*12.92,1.055*np.maximum(l,1e-6)**(1/2.4)-.055)
def bl(a,s): return np.dstack([gaussian_filter(a[...,i],s) for i in range(a.shape[2])])
yy,xx=np.mgrid[0:756,0:1344]
# --- 1) buğday: sıcak hava perspektifi (aşağı indikçe pus), hafif odak dışı
d=np.load('e1.npy'); c=lin(d[...,:3]); pus=lin(np.array([.80,.80,.78])); h=.20+.42*np.clip((yy-330)/290,0,1)**1.2; c=c*(1-h[...,None])+pus*h[...,None]; c*=np.array([1.05,1.0,.95])
p=bl(np.dstack([c*d[...,3:],d[...,3]]),1.5).astype(np.float16)
with open(B+'veri/dag','wb') as f: np.array([1344,756],np.int32).tofile(f); p.tofile(f)
# --- paket sahnesi: aynı dağ, ufukta, küçük
s=np.asarray(Image.open(B+'kare/s1.png').convert('RGB'),np.float32)/255; hz=283; k=.60
W,H=756,1344; kw,kh=round(1344*k),round(756*k); q=np.dstack([c*np.array([1.12,1.04,.97])*d[...,3:],d[...,3]]).astype(np.float32); q=np.dstack([np.asarray(Image.fromarray(q[...,i],'F').resize((kw,kh),Image.LANCZOS)) for i in range(4)])
x0=-22; y0=round(hz+4-625*k); T=np.zeros((H,W,4),np.float32)
for i in range(4):
    X=np.arange(W)-x0; X=np.clip(X,0,kw-1); ky=max(0,-y0); T[y0+ky:y0+kh,:,i]=q[ky:,X,i]
lm=s@np.array([.25,.6,.15]); ust=gaussian_filter1d(np.median(lm[200:255],0),25); m=np.clip((lm/ust-.52)/.44,0,1); m[hz+8:]=0; m[:225]=1; m=gaussian_filter(m,.4)[...,None]
mk=(T[...,3]*m[...,0]).clip(0,1); Image.fromarray((mk*255).astype(np.uint8)).convert("RGB").save(B+"kare/s1m.png")
Sg=lin(s); o=Sg*(1-T[...,3:]*m*.93)+T[...,:3]*m*.93; Image.fromarray((g(o).clip(0,1)*255+.5).astype(np.uint8)).save(B+'kare/s1d.png')
# --- 2) logo: kış dağı + levhanın gök maskesi
d=np.load('e2.npy'); c=lin(d[...,:3]); pus=lin(np.array([.985,.905,.875])); h=.10+.62*np.clip((yy-360)/290,0,1)**1.1; c=c*(1-h[...,None])+pus*h[...,None]
c=(g(c).clip(0,1)*255+.5).astype(np.uint8); np.dstack([c,(gaussian_filter(d[...,3],.7)*255).astype(np.uint8)]).tofile(L+'veri/dag.bin')
a=np.asarray(Image.open(L+'kare/su1.png').convert('RGB'),np.float32)/255; b=bl(a,1.2); D=np.zeros(a.shape[:2]); D[2:-2]=(b[:-4]-b[4:])@np.array([.3,.5,.2])
H,W=D.shape; C=-D*25; C[:595]=9; C[722:]=9; ob=np.interp(np.arange(W),[0,250,440,500,690,755],[640,672,697,704,700,692]); C+=np.abs(np.arange(H)[:,None]-ob)*.05; K=np.zeros((H,W),int); A=C.copy()
for x in range(1,W): t=np.stack([np.roll(A[:,x-1],j)+abs(j)*.05 for j in range(-2,3)]); j=t.argmin(0); K[:,x]=j-2; A[:,x]+=t[j,np.arange(H)]
y=np.zeros(W,int); y[-1]=A[:,-1].argmin()
for x in range(W-1,0,-1): y[x-1]=y[x]-K[y[x],x]
M=np.clip((y[None]-np.arange(H)[:,None]+1)/3,0,1); M=np.asarray(Image.fromarray((M*255).astype(np.uint8)).resize((1080,1920),Image.BICUBIC)); M.tofile(L+'veri/gok.bin')
t=a.copy(); t[y,np.arange(W)]=[1,0,0]; Image.fromarray((t[500:800]*255).astype(np.uint8)).resize((1512,600)).save('m.png'); print('ufuk',y.min(),y.max())
