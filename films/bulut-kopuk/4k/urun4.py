# ürün fotoğrafı (gerçek, değiştirilmeden) 2 kat Lanczos; ürün adı ve logo 2 kat
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
B='/home/user/animation-project-skill-by-shaawn/outputs/bevira/'; F=B+'fonts/'; yum=lambda a,s:cv2.GaussianBlur(a.astype(np.float32),(0,0),s)
def iki(o):
    o=o.copy(); r=cv2.resize(o,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4); r[...,:3]+= .35*(r[...,:3]-yum(r[...,:3],1.6)); r[...,3]=cv2.resize(o[...,3],None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC); r[...,3]=np.clip((r[...,3]-.5)*1.6+.5,0,1); return r.clip(0,1).astype(np.float32)
u=np.fromfile('/home/user/kopuk/veri/urun.f',np.float32).reshape(844,342,4); iki(u).tofile('/home/user/kk/veri/urun.f')
q=np.fromfile('/home/user/limon/veri/urun.f',np.float32); w,h=int(q[0]),int(q[1]); r=iki(q[2:].reshape(h,w,4)); open('/home/user/ll/veri/urun.f','wb').write(np.array([w*2,h*2],np.float32).tobytes()+r.tobytes())
def yazi(p,sat,renk,g):
    im=Image.new('RGBA',(2160,840),renk+(0,)); d=ImageDraw.Draw(im)
    for t,pt,y in sat: ft=ImageFont.truetype(F+'serif.ttf',pt*2); d.text((1080-ft.getlength(t)/2,y*2),t,font=ft,fill=renk+(255,),stroke_width=2,stroke_fill=renk+(255,))
    n=np.asarray(im).astype(np.float32)/255; np.dstack([n,yum(n[...,3],32)*g]).astype(np.float32).tofile(p)
yazi('/home/user/kk/veri/t7.txt',[('Jeju Green Tea',66,10),('Foam Cleanser',66,84)],(20,46,74),-.8)
yazi('/home/user/ll/veri/t7.txt',[('Vitamin C Serum',88,20)],(58,40,12),-.95)
L=Image.open(B+'assets/logo_organics.png').convert('RGBA'); L=L.crop(L.getbbox()).resize((528,468),Image.LANCZOS); c=Image.new('RGBA',(2160,840),(110,20,40,0)); c.paste(L,(816,40)); q=np.asarray(c).astype(np.float32)/255
np.dstack([q,q[...,3]*0]).astype(np.float32).tofile('/home/user/kk/veri/t8.txt'); np.dstack([q,yum(q[...,3],28)*-.6]).astype(np.float32).tofile('/home/user/ll/veri/t8.txt')
