# başparmak ucu çenenin arkasında kalıyordu; el uzaklaşınca düz kesik görünmesin: aynı ten ve çizgiyle yuvarlak uç
import cv2,numpy as np
k=cv2.imread('kare/kol5_ham.png',-1).astype(np.float32); b=cv2.imread('b/k_kol5_ham.png').astype(np.float32); S=20/7
def uc(im,ox,oy,s): # im: BGR, s: 756 ölçüsünden im ölçüsüne
    h,w=im.shape[:2]; y,x=np.mgrid[0:h,0:w].astype(np.float32); X=(x+.5)/s+ox; Y=(y+.5)/s+oy
    cx,cy,rx,ry=341.6,886.5,12.1,14.5; dx=(X-cx-(cy-Y)*.10)/rx; dy=(Y-cy)/ry; d=np.sqrt(dx*dx+np.minimum(dy,0)**2); m=np.clip((1-d)*rx*s+.5,0,1)*(Y<cy+4)
    f=lambda px,py:im[int((py-oy)*s)-2:int((py-oy)*s)+3,int((px-ox)*s)-2:int((px-ox)*s)+3].mean((0,1))
    sol,sag=f(334.5,892),f(346.5,892); t=np.clip((X-331)/18,0,1)[...,None]; c=sol*(1-t)+sag*t; c=c*(1+.04*np.clip(-dy,0,1)[...,None])
    ln=np.clip((d-(1-1.5/rx))*rx*s+.5,0,1)[...,None]*(Y<cy+1)[...,None]; q=np.clip((Y-886)/12,0,1); e=329.6-2.3*q; sl=np.clip((1.0-abs(X-e-.6))*s+.5,0,1)*(Y>885)*(Y<899); sl=sl*0; m=np.where(Y>886,np.maximum(m*(Y<cy+4),np.clip((X-e+.6)*s,0,1)*(X<336)*(Y<899)*np.maximum(sl,(X<331))),m); c=c*(1-ln)+np.array([24,26,38],np.float32)*ln
    nx=(X-cx+1.0-(cy-Y)*.10)/6.2; ny=(Y-(cy-7.6))/5.2; nd=np.sqrt(nx*nx+ny*ny); nl=np.clip((1-abs(nd-1)*5.2/.75)*1,0,1)[...,None]*.0; c=c*(1-nl)+c*.75*nl
    alt=np.where(X<333,1,np.clip((cy+3-Y)/4,0,1)); return c,m*alt
c,m=uc(k[...,:3],0,0,1); k[...,:3]=k[...,:3]*(1-m[...,None])+c*m[...,None]; k[...,3]=np.maximum(k[...,3],m*255); cv2.imwrite('kare/kol5.png',k.clip(0,255).astype(np.uint8))
s=b.shape[1]/380; c,m=uc(b,90,724,s); b=b*(1-m[...,None])+c*m[...,None]; cv2.imwrite('b/k_kol5.png',b.clip(0,255).astype(np.uint8))
