# "Güneş Nereye Gider?": görseller -> ham doku, haritalar (derinlik, kişi, gök, su, rüzgâr), kol, ürün, yazı
import numpy as np,cv2,os,sys
from PIL import Image,ImageDraw,ImageFont
W,H=756,1344; MW,MH=540,960
B='/home/user/animation-project-skill-by-shaawn/outputs/bevira/'
oku=lambda p:cv2.imread(p)[:,:,::-1].astype(np.float32)/255
yum=lambda a,s:cv2.GaussianBlur(a.astype(np.float32),(0,0),s)
Y,X=np.mgrid[0:H,0:W].astype(np.float32); Y/=H; X/=W
gor=[]
for s in ['a1','b1','c1','e1','g1']:
    im=oku(f'kare/{s}.png'); R,G,Bl=im[...,0],im[...,1],im[...,2]; lum=im.mean(2)
    d=cv2.imread(f'm/{s}_derin.png',0)/255.; k=np.clip((cv2.imread(f'm/{s}_kisi.png',0)/255.-.3)/.45,0,1)
    if s in 'b1 c1 g1': k=k*0
    yesil=(G>Bl+.03)&(G>R-.03)&(lum<.62); z=np.zeros((H,W)); sky=water=wind=z
    if s=='a1':
        k=k*((X>.55)&(X<.8)&(Y>.64)&(Y<.94)); u=(d<.30)&(k<.2)
        sky=u&(Y<.598)&~(yesil&(Y>.38)); water=u&(Y>.602)&(Y<.80)&~yesil&(Bl>.30)
        wind=yesil*np.clip((Y-.36)/.2,0,1)*(k<.2)
        wind=np.maximum(wind*1.,0)
    if s=='b1': wind=np.where(yesil,1.,.55)*np.clip(np.hypot(X-.0,(Y-.32)*1.2)/.6,.15,1)*(d>.12)
    if s=='c1': wind=yesil*((Y>.66)|(Y<.24)|(X<.1)|(X>.92))*1.
    if s=='e1':
        yuz=np.clip(np.hypot((X-.60)/.27,(Y-.50)/.20)-.85,0,.5)*2
        wind=((lum<.40)&(k>.4))*yuz*np.clip((Y-.22)/.2,.15,1); sky=yesil*(k<.05)*1.  # e1'de "sky" kanalı = arka yaprak
    if s=='g1':
        sari=(R>.7)&(Bl<.62)&(G>.55)
        sky=(d<.25)&(Y<.498)&~yesil&~(sari&((X<.3)|(X>.75))&(Y<.27)); kenar=((X<.28)|(X>.75))
        water=(((Y>.503)&(Y<.684))&~((yesil|sari|(d>.45))&kenar&(Y>.6)))*1.
        wind=(yesil|sari)*(Y<.3)*1.
    if s=='a1' or s=='g1': sky=cv2.erode(cv2.morphologyEx(np.asarray(sky,np.uint8),cv2.MORPH_CLOSE,np.ones((9,9))),np.ones((5,5)))
    d=np.maximum(d,k*(np.percentile(d[k>.8],40) if (k>.8).any() else 0)); dd=yum(cv2.dilate(d.astype(np.float32),np.ones((9,9))),5)
    M=[dd,yum(k,.7),yum(sky,3 if s!='e1' else 8),yum(water,2.2),yum(wind,9 if s!='e1' else 7)]
    np.stack([cv2.resize(m,(MW,MH),interpolation=cv2.INTER_AREA) for m in M],-1).clip(0,1).astype(np.float32).tofile(f'veri/{s}.map')
    gor.append(np.concatenate([(m.clip(0,1)*255).astype(np.uint8)[::4,::4] for m in M],1))
cv2.imwrite('log/harita.jpg',np.concatenate([np.concatenate(gor[:3],1),np.concatenate(gor[3:]+[gor[0]*0],1)],0))
if 'harita' in sys.argv: sys.exit()
if 'urun' in sys.argv: ATLA=1
else: ATLA=0
def buyuk(p,bp,wh):
    c=cv2.resize(oku(p),wh,interpolation=cv2.INTER_CUBIC)
    if os.path.exists(bp): return .35*c+.65*cv2.resize(oku(bp),wh)
    print('gecici',p); return c
for s in [x for x in ['a1','a2','b1','b2','c1','e1','e2','g1'] if not ATLA]:
    c=buyuk(f'kare/{s}.png',f'b/{s}.png',(2160,3840)).clip(0,1)
    (c*255+.5).astype(np.uint8).tofile(f'veri/{s}.l0'); (cv2.resize(c,(1440,2560),interpolation=cv2.INTER_AREA)*255+.5).astype(np.uint8).tofile(f'veri/{s}.l1')
# kol katmanı
wh=(round(380*20/7),round(620*20/7)); c=buyuk('kare/k_kole.png','b/k_kole.png',wh); al=cv2.imread('kare/kole.png',-1)[724:1344,90:470,3].astype(np.float32)/255
al=np.clip((yum(cv2.resize(al,wh,interpolation=cv2.INTER_CUBIC),1.5)-.45)/.4,0,1)
open('veri/kole.kat','wb').write(np.array([*wh,90,724],np.float32).tobytes()+np.dstack([c,al]).astype(np.float32).tobytes())
# ürün: gerçek fotoğraf
u=oku('kaynak/u1.jpg'); im=Image.new('L',(4000,4000),0); dr=ImageDraw.Draw(im) # maske: ölçülen kenarlardan kapak + cam gövde (×4 kenar yumuşatma)
def yuv(p,rt,rb):
    (xl,xr,yt),(XL,XR,yb)=p; dr.polygon([(xl*4,(yt+rt)*4),((xl+rt)*4,yt*4),((xr-rt)*4,yt*4),(xr*4,(yt+rt)*4),(XR*4,(yb-rb)*4),((XR-rb)*4,yb*4),((XL+rb)*4,yb*4),(XL*4,(yb-rb)*4)],fill=255)
    for cx,cy,r in ((xl+rt,yt+rt,rt),(xr-rt,yt+rt,rt),(XL+rb,yb-rb,rb),(XR-rb,yb-rb,rb)): dr.ellipse(((cx-r)*4,(cy-r)*4,(cx+r)*4,(cy+r)*4),fill=255)
yuv(((403.5,597.5,129),(400,600,423)),5,2); yuv(((399.5,601,421),(399.5,601,870)),5,11)
a=np.asarray(im.resize((1000,1000),Image.LANCZOS)).astype(np.float32)/255; ys,xs=np.where(a>.5); y0,y1,x0,x1=ys.min()-4,ys.max()+2,xs.min()-6,xs.max()+7; o=np.dstack([u,a])[y0:y1,x0:x1]
h,w=o.shape[:2]; print('urun',w,h,y0,x0); open('veri/urun.f','wb').write(np.array([w,h],np.float32).tobytes()+o.astype(np.float32).tobytes())
g=np.full((h,w,3),(.25,.45,.6),np.float32); cv2.imwrite('log/urun.png',((o[...,:3]*o[...,3:]+g*(1-o[...,3:]))[:,:,::-1]*255).astype(np.uint8))
# yazılar
F=B+'fonts/'
im=Image.new('RGBA',(1080,420),(58,40,12,0)); ft=ImageFont.truetype(F+'serif.ttf',88); ImageDraw.Draw(im).text((540-ft.getlength('Vitamin C Serum')/2,20),'Vitamin C Serum',font=ft,fill=(58,40,12,255),stroke_width=1,stroke_fill=(58,40,12,255))
n=np.asarray(im).astype(np.float32)/255; np.dstack([n,yum(n[...,3],16)*-.95]).astype(np.float32).tofile('veri/t7.txt')
L=Image.open(B+'assets/logo_organics.png').convert('RGBA'); L=L.crop(L.getbbox()).resize((264,234),Image.LANCZOS); c=Image.new('RGBA',(1080,420),(110,20,40,0)); c.paste(L,(408,20)); q=np.asarray(c).astype(np.float32)/255
np.dstack([q,yum(q[...,3],14)*-.6]).astype(np.float32).tofile('veri/t8.txt')
