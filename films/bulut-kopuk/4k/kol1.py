# şapkaya uzanan kol: üç pozdan kol katmanı (kök saçın altına uzatılır) + kolsuz gövde (s1d yuvasına)
import cv2,numpy as np
from kontur import otur
S=20/7; X0,Y0,WW,HH=350,860,300,460
o=lambda s:cv2.imread(f'kare/{s}.png'); L=lambda q:np.array([((470+x/5)*16,(885+y/5)*16) for x,y in q],np.int32)
def pol(q,sh): m=np.zeros(sh,np.uint8); cv2.fillPoly(m,[L(q)],1,cv2.LINE_8,4); return m
k=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
def hi(s): # büyütülmüş kırpım BGR 0..1
    a=o(s)[Y0:Y0+HH,X0:X0+WW].astype(np.float32)/255; b=cv2.imread(f'b/k_{s}.png').astype(np.float32)/255; return .35*cv2.resize(a,(b.shape[1],b.shape[0]),interpolation=cv2.INTER_CUBIC)+.65*b
def kes(a,b,bolge,kok,sac):
    A,B=o(a),o(b); H,W=A.shape[:2]; r=pol(bolge,(H,W))
    d=np.abs(cv2.GaussianBlur(A,(0,0),.7).astype(np.float32)-cv2.GaussianBlur(B,(0,0),.7)).max(2)
    m=((d>13)&(r>0)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,k(5)); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,k(3)); n,l,s,_=cv2.connectedComponentsWithStats(m); m=(l==1+s[1:,4].argmax()).astype(np.uint8)
    c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); f=np.zeros_like(m); cv2.drawContours(f,c,-1,1,-1)
    g=np.full((H,W),cv2.GC_BGD,np.uint8); g[(cv2.dilate(f,k(5))>0)&(r>0)]=cv2.GC_PR_BGD; g[f>0]=cv2.GC_PR_FGD; g[cv2.erode(f,k(5))>0]=cv2.GC_FGD
    cv2.grabCut(A,g,None,np.zeros((1,65)),np.zeros((1,65)),3,cv2.GC_INIT_WITH_MASK); q=((g==1)|(g==3)).astype(np.uint8); q=cv2.morphologyEx(q,cv2.MORPH_OPEN,k(3)); n,l,s,_=cv2.connectedComponentsWithStats(q); q=(l==1+s[1:,4].argmax()).astype(np.float32)
    c=hi(a); h,w=c.shape[:2]; kr=lambda z:cv2.resize(z[Y0:Y0+HH,X0:X0+WW].astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC).clip(0,1)
    al=otur(c,np.clip((cv2.GaussianBlur(kr(q),(0,0),2)-.4)/.3,0,1),ic=1.0,dis=2.4,yum=.5)
    yb=((c[...,1]>c[...,2]+.015)|(c[...,0]>c[...,2]+.015)).astype(np.uint8); yb=cv2.morphologyEx(yb,cv2.MORPH_OPEN,k(3)); al=al*(1-cv2.GaussianBlur(cv2.dilate(yb,k(3)).astype(np.float32),(0,0),.8))
    K=kr(cv2.GaussianBlur(pol(kok,(H,W)).astype(np.float32),(0,0),.6)); sb=kr(pol(sac,(H,W)))>.5
    boz=((K>.02)&(al<.6))|(sb&(c[...,2]<.62)); boz=cv2.dilate(boz.astype(np.uint8),k(5)); kaynak=(al>.9)&(boz==0)&(c[...,2]>.72)&(c[...,0]>.55)
    t=np.median(c[kaynak&(cv2.dilate((K>.3).astype(np.uint8),k(61))>0)],0) if (kaynak&(cv2.dilate((K>.3).astype(np.uint8),k(61))>0)).sum()>50 else np.median(c[kaynak],0)
    bz=cv2.GaussianBlur(boz.astype(np.float32),(0,0),1.5)[...,None]; c=c*(1-bz)+t*bz; return c,np.maximum(al,K)
G={'s1g':('s1d',[(300,545),(345,535),(425,640),(432,720),(640,960),(620,1040),(520,1010),(340,800),(300,775),(268,700),(272,640)],[(285,425),(335,425),(352,560),(330,600),(292,590)],[(280,520),(345,520),(345,575),(330,600),(280,620)]),
 's1d':('s1f',[(300,398),(340,382),(418,345),(422,130),(455,108),(515,180),(515,420),(485,500),(370,522),(335,525),(325,470)],[(285,405),(350,392),(375,440),(352,492),(290,490)],[(290,380),(388,380),(388,540),(290,540)]),
 's1c':('s1f',[(305,380),(368,362),(385,312),(350,280),(262,170),(228,112),(245,82),(345,95),(475,280),(505,350),(480,440),(372,498),(355,440)],[(285,390),(345,382),(375,430),(365,488),(290,480)],[(290,360),(376,360),(376,520),(290,520)])}
sat=[]
for p,(b,bo,ko,sa) in G.items():
    c,al=kes(p,b,bo,ko,sa); h,w=al.shape
    np.concatenate([np.array([w,h,X0,Y0],np.float32),np.dstack([c[...,::-1],al]).astype(np.float32).ravel()]).tofile(f'veri/{p}.kat')
    sat.append((c*al[...,None]+np.array([.8,.25,.8])*(1-al[...,None]))[:720,300:])
# kolsuz gövde: saç s1f'den, bel s1d'den
m=cv2.GaussianBlur(pol([(255,625),(292,600),(312,575),(330,553),(440,540),(470,800),(700,1000),(700,1200),(255,1200)],o('s1f').shape[:2]).astype(np.float32),(0,0),.8)
F,D=o('s1f').astype(np.float32),o('s1d').astype(np.float32); cv2.imwrite('kare/s1n.png',(D*m[...,None]+F*(1-m[...,None])).astype(np.uint8))
hf,hd=hi('s1f'),hi('s1d'); M=cv2.resize(m[Y0:Y0+HH,X0:X0+WW],(hf.shape[1],hf.shape[0]))[...,None]; T=hd*M+hf*(1-M)
c=cv2.resize(cv2.imread('kare/s1n.png').astype(np.float32)/255,(2160,3840),interpolation=cv2.INTER_CUBIC); y,x=round(Y0*S),round(X0*S); c[y:y+T.shape[0],x:x+T.shape[1]]=T; c=c[...,::-1]
(c.clip(0,1)*255+.5).astype(np.uint8).tofile('veri/s1d.l0'); (cv2.resize(c,(1440,2560),interpolation=cv2.INTER_AREA).clip(0,1)*255+.5).astype(np.uint8).tofile('veri/s1d.l1')
kf,kd=[cv2.imread(f'm/{s}_kisi.png',0).astype(np.float32)/255 for s in ('s1f','s1d')]
kd=kd*(1-pol([(300,380),(340,375),(418,340),(415,90),(530,90),(530,540),(335,540)],kd.shape)); kis=np.clip((kd*m+kf*(1-m)-.3)/.45,0,1); kis=cv2.GaussianBlur(kis,(0,0),.7)
kis=kis*(1-pol([(337,553),(470,540),(470,900),(337,740)],kis.shape))
cv2.resize(kis.astype(np.float32),(540,960),interpolation=cv2.INTER_AREA).tofile('veri/s1d.kisi')
n=(c[...,::-1]*np.dstack([cv2.resize(kis,(2160,3840))]*3)+np.array([.8,.25,.8])*(1-cv2.resize(kis,(2160,3840))[...,None]))[y:y+720,x+300:x+857]; sat.append(n)
cv2.imwrite('log/kol1.jpg',np.hstack(sat)*255)
