# değirmen taşı: üst yüzün eğik daire izdüşümü -> düz doku; durağan ışık ile dönen ayrıntı ayrılır
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from scipy.optimize import least_squares
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4).astype(np.float32)
im=np.asarray(Image.open('kare/t1.png').convert('RGB'),np.float32)/255; L=lin(im)
# dış kenar noktaları (ölçüldü) ve delik merkezi
E=np.array([[80,690],[378,532],[678,690],[378,886],[150,800],[610,812],[140,592],[622,600]],float); C=np.array([373,664.])
def H(p):
    f,th,cx,cy,d=p; # düzlem X,Z -> görüntü; taş yarıçapı 1
    c,s=np.cos(th),np.sin(th)
    # nokta (X,0,Z): kamera uzayı x=X, y=Z*s, z=d+Z*c   (Z ileri)
    return np.array([[f,cx*c,cx*d],[0,-f*s+cy*c,cy*d],[0,c,d]])
def pr(M,q): v=M@np.vstack([q.T,np.ones(len(q))]); return (v[:2]/v[2]).T
def res(p):
    M=H(p); I=np.linalg.inv(M); q=pr(I,E); r=(np.hypot(*q.T)-1)*250; return np.r_[r,(pr(M,np.zeros((1,2)))[0]-C)*1.0]
b=min((least_squares(res,[f,th,378,672,3.5*f/1000]) for f in(700,1000,1500) for th in(.5,.6,.8)),key=lambda r:r.cost)
print(b.cost,b.x,res(b.x).round(1)); M=H(b.x); np.savetxt('veri/tas.txt',np.vstack([M,np.linalg.inv(M)]))
N=1500;R=1.06; y,x=np.mgrid[0:N,0:N]; X=(x/(N-1)*2-1)*R; Z=-(y/(N-1)*2-1)*R
v=np.stack([X,Z,np.ones_like(X)])
q=np.einsum('ij,jyx->iyx',M,v); u,w=q[0]/q[2],q[1]/q[2]
T=np.dstack([nd.map_coordinates(L[...,i],[w,u],order=3,mode='nearest') for i in range(3)]).clip(1e-3)
Image.fromarray((T.clip(0,1)**(1/2.2)*255).astype(np.uint8)).resize((750,750)).save('log/tasd.png')
lum=T@np.array([.3,.55,.15],np.float32); s=nd.zoom(lum,1/3,order=1); li=nd.median_filter(s,33); li=nd.gaussian_filter(li,5); li=nd.zoom(li,N/li.shape[0],order=1)
D=T/li[...,None]; m=np.hypot(X,Z)
D=np.clip(D,.05,2.6); ort=D[(m>.3)&(m<.95)].mean(0)
D[m>.985]=ort; D=D.astype(np.float32)
Image.fromarray((np.hstack([D/2,np.repeat(li[...,None],3,2)]).clip(0,1)**(1/2.2)*255).astype(np.uint8)).resize((1500,750)).save('log/tasi.png')
np.dstack([D,li]).astype(np.float16).tofile('veri/tas.d')
