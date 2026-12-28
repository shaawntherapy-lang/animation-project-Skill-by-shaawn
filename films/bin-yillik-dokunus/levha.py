import numpy as np,os,sys
from PIL import Image
from scipy.signal import fftconvolve
from hazirla1 import lin,disk
def kay(ad,a):
    a=np.asarray(a,np.float32); 
    with open('veri/'+ad,'wb') as f: np.array([a.shape[1],a.shape[0],a.shape[2]],np.int32).tofile(f); (a.clip(0,1)*255+.5).astype(np.uint8).tofile(f)
def oku(b,k,W):
    im=Image.open(b if os.path.exists(b) else k).convert('RGB'); print(k,'büyük' if os.path.exists(b) else 'geçici'); return np.asarray(im.resize((W,round(W*im.height/im.width)),Image.LANCZOS),np.float32)/255
g=lambda l:np.where(l<=.0031308,l*12.92,1.055*np.maximum(l,1e-6)**(1/2.4)-.055)
def bul(a,r): return g(np.dstack([fftconvolve(np.pad(lin(a[...,i]),int(r)+2,mode='reflect'),disk(r),mode='same')[int(r)+2:-int(r)-2,int(r)+2:-int(r)-2] for i in range(3)]).clip(0))
p=oku('-','kare/p1.png',1344); kay('p1',bul(p,9))
kay('m1',oku('b/m1.png','kare/m1.png',1664)); kay('t1',oku('b/t1.png','kare/t1.png',1890)); kay('s1',bul(oku('-','kare/s1d.png',1080),1.2)); kay('s1b',bul(oku('-','kare/s1d.png',540),9))
u=oku('b/un.png','kaynak/un-B.jpg',2560); al=Image.open('veri/paket_a.png').convert('L').resize((2560,u.shape[0]),Image.BICUBIC); kay('un',np.dstack([u,np.asarray(al,np.float32)/255]))
kay('s1m',np.asarray(Image.open('kare/s1m.png').resize((1080,1920),Image.BICUBIC).convert('RGB').filter(__import__('PIL.ImageFilter',fromlist=['x']).GaussianBlur(5)),np.float32)/255)
