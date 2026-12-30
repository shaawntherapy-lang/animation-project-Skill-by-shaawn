# flaşlı şipşak: ürün + sahne; sert gölge, köşe kararması, gren
import cv2,numpy as np
rng=np.random.default_rng(3)
P={1:('serum',.60,.50,.985,2),2:('ampul',.50,.51,.80,-3),3:('goz',.80,.49,.94,-13),4:('krem',.35,.47,.86,-7)}
CR={1:(0,330),2:(0,330),3:(0,150),4:(0,170)}
W,H=760,1000
for i,(n,olc,cx,al,ac) in P.items():
    f=cv2.imread(f'kare/foto{i}.png').astype(np.float32); y=CR[i][1]; f=f[y:y+995,:]; f=cv2.resize(f,(W,H),interpolation=cv2.INTER_CUBIC)
    p=cv2.imread(f'b/{n}.png',-1).astype(np.float32); h,w=p.shape[:2]; s=olc*H/h; M=cv2.getRotationMatrix2D((w/2,h),ac,s); M[0,2]+=cx*W-w/2; M[1,2]+=al*H-h
    if i==3: M=cv2.getRotationMatrix2D((w/2,h/2),ac,s); M[0,2]+=W*.49-w/2; M[1,2]+=H*.5-h/2
    pm=p.copy(); pm[...,:3]*=p[...,3:]/255; o=cv2.warpAffine(pm,M,(W,H),flags=cv2.INTER_AREA); a=o[...,3]/255
    g=cv2.GaussianBlur(np.roll(np.roll(a,16,1),10,0),(0,0),7)*.62
    f*=(1-g)[...,None]; k=np.zeros((H,W),np.float32)
    if i!=3: cv2.ellipse(k,(int(cx*W),int(al*H)-4),(int(w*s*.52),14),0,0,360,1,-1); f*=(1-.75*cv2.GaussianBlur(k,(0,0),9))[...,None]
    f=f*(1-a[...,None])+o[...,:3]*1.02
    yy,xx=np.mgrid[0:H,0:W]; r=np.hypot((xx-W/2)/W,(yy-H/2)/H); f*=(1.06-.55*np.clip(r-.25,0,1)**1.0*1.3)[...,None]
    f=f*np.float32([1.0,1.0,1.02])+rng.normal(0,4.5,(H,W,1)); f=cv2.GaussianBlur(f,(0,0),.5); cv2.imwrite(f'b/f{i}.jpg',np.clip(f+4,0,255),[1,95])
