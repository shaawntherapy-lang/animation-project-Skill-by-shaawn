# hazir.py: resimleri katmanlara ayırır (u/*.png, düz alfa)
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
rd=lambda p:cv2.imread(p); G=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
def yaz(ad,im,a): cv2.imwrite(f'u/{ad}.png',np.dstack([im,(np.clip(a,0,1)*255).astype(np.uint8)])); print(ad,im.shape)
def dolu(m,enb=None):
    c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); o=np.zeros_like(m); c=sorted(c,key=cv2.contourArea)[::-1]; cv2.drawContours(o,c[:enb] if enb else c,-1,1,-1); return o
# gül: üç iç içe katman
im=rd('b/gulk.png'); h,w=im.shape[:2]; bg=np.median(im[:40].reshape(-1,3),0); d=np.abs(im.astype(np.float32)-bg); d=d.max(2)+2*np.abs((im.max(2).astype(np.float32)-im.min(2))-(bg.max()-bg.min()))
m=dolu((G(d,1.5)>26).astype(np.uint8),1); m=cv2.erode(m,np.ones((5,5),np.uint8)); a=G(m.astype(np.float32),1.4); y,x=np.where(m); yaz('gul0',im,a); print('gul',w,h,x.min(),x.max(),y.min(),y.max())
cx,cy=(365-30)/700*w,(655-350)/660*h; Y,X=np.mgrid[:h,:w].astype(np.float32); an=np.arctan2(Y-cy,X-cx); R=np.hypot(X-cx,Y-cy)
rng=np.random.default_rng(3)
for i,r0 in ((1,.115),(2,.27)):
    r=r0*w*(1+sum(.05*np.sin(k*an+rng.uniform(0,6)) for k in (3,5,8))); yaz(f'gul{i}',im,a*np.clip((R-r)/(w*.022)+.5,0,1))
np.save('u/gulm.npy',[cx/w,cy/h])
# yapraklar
im=rd('kare/petal.png'); im=cv2.resize(im,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4); s=im.max(2).astype(int)-im.min(2); m=dolu(((G(s.astype(np.float32),1.2)>14)).astype(np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(m); j=0
for k in np.argsort(st[:,1]):
    if k==0 or st[k,4]<4000: continue
    x,y,ww,hh=st[k,:4]; b=(slice(max(0,y-6),y+hh+6),slice(max(0,x-6),x+ww+6)); mm=cv2.erode((l[b]==k).astype(np.uint8),np.ones((3,3),np.uint8)); yaz(f'y{j}',im[b],G(mm.astype(np.float32),1)); j+=1
print('yaprak',j)
# tarla: gök / dağ / tarla
im=rd('b/tarla.png'); h,w=im.shape[:2]; g=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(np.float32); g=G(g,2); y0,y1=int(h*.36),int(h*.52); ref=g[y0-60:y0].mean(0); dd=np.abs(g[y0:y1]-ref).sum(2); esik=30
r=np.array([y0+(np.argmax(dd[:,x]>esik) if (dd[:,x]>esik).any() else y1-y0-1) for x in range(w)]).astype(np.float32); r=cv2.medianBlur(r[None].astype(np.float32),5)[0]; r[int(w*.955):]=r[int(w*.94):int(w*.955)].mean(); print('sırt',r[::250].astype(int),h)
Y=np.arange(h)[:,None]; a=G(np.clip((Y-r[None]+.5),0,1).astype(np.float32),1.3); yaz('dag',im,a)
gk=im.astype(np.float32); top=int(h*.33); sat=gk[top-80:top].mean(0,keepdims=True); sat=cv2.GaussianBlur(sat,(301,1),0)
eg=(gk[top-20:top].mean((0,1))-gk[top-420:top-400].mean((0,1)))/400; 
for y in range(top,h): gk[y]=sat[0]+eg*min(y-top+40,500)
gk[top-100:top+100]=G(gk[top-160:top+160],25)[60:260]; cv2.imwrite('u/gok.png',np.dstack([np.clip(gk+rng.normal(0,.8,gk.shape),0,255).astype(np.uint8),np.full((h,w),255,np.uint8)]))
# başaklar: beyazdan ayır
im=rd('b/basak.png').astype(np.float32); mn=im.min(2); a=np.clip((250-mn)/85,0,1); c=np.where(a[...,None]>.02,(im-255*(1-a[...,None]))/np.maximum(a[...,None],.02),im); yaz('basak',np.clip(c,0,255).astype(np.uint8),a)
# un patlaması: ışık gibi eklenir
im=rd('kare/unpatla.png').astype(np.float32); im=cv2.resize(im,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC); l=np.clip((im.max(2)-14)/200,0,1); h,w=l.shape; Y,X=np.mgrid[:h,:w]; k=np.clip(np.minimum(np.minimum(X,w-X)/150,(h-Y)/200),0,1); k=k*k*(3-2*k); yaz('patla',np.full((h,w,3),(228,240,248),np.uint8),l*k)
# setler: duvar + zemin
def setb(ad,ust,maske):   # maske: zemin/taş
    im=rd(f'b/{ad}.png'); h,w=im.shape[:2]; m=maske(im,h,w); yaz(ad+'_on',im,G(m.astype(np.float32),2)); k=im.copy(); y=int(ust*h); k[y:]=k[2*y-h:y][::-1] if 2*y-h>=0 else np.concatenate([k[:y][::-1],k])[:h-y]; k[y-60:y+60]=G(k,18)[y-60:y+60] ; cv2.imwrite(f'u/{ad}_arka.png',np.dstack([k,np.full((h,w),255,np.uint8)]))
def el(h,w,cx,cy,rx,ry,yt): m=np.zeros((h,w),np.uint8); cv2.ellipse(m,(int(cx*w),int(cy*h)),(int(rx*w),int(ry*h)),0,0,360,1,-1); m[int(yt*h):]=1; return m
setb('taszemin',.655,lambda im,h,w:el(h,w,.5,.728,.42,.07,.7155))
z=rd('b/taszemin.png'); z=cv2.resize(z[int(.7155*3840):,:130],(2160,1092)); z=G(z,3); cv2.imwrite('u/zemin.png',np.dstack([z,np.full(z.shape[:2],255,np.uint8)]))
def bm(im,h,w):
    m=np.zeros((h,w),np.uint8); m[int(.688*h):]=1; hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); p=((hsv[...,0]>150)&(hsv[...,1]>40)&(hsv[...,2]>130)).astype(np.uint8); p[:int(.655*h)]=0; p[:,int(.3*w):int(.7*w)]=0; return cv2.morphologyEx(np.maximum(m,p),cv2.MORPH_OPEN,np.ones((7,7),np.uint8))
setb('buhar',.655,bm)
setb('krem',.79,lambda im,h,w:(lambda m:(m.__setitem__(slice(int(.8*h),h),1),m)[1])(el(h,w,.5,.83,.475,.035,.9)))
cv2.imwrite('u/duvar.png',np.dstack([rd('b/duvar.png'),np.full(rd('b/duvar.png').shape[:2],255,np.uint8)]))
# şişe: etiket gerçek dokusuyla, cam yarı saydam
o=cv2.imread('../senfoni/film/assets/img/gulsuyu.png',-1); H,Wd=2000,round(2000*290/826); L=cv2.resize(o,(Wd,H),interpolation=cv2.INTER_LANCZOS4); E=cv2.resize(rd('b/sise.png'),(Wd,H),interpolation=cv2.INTER_AREA)
i=(L[...,:3]*.5+E*.5); i=np.clip(i+.4*(i-G(i,2)),0,255); a=L[...,3].astype(np.float32)/255; a=G(cv2.erode(a,np.ones((5,5),np.uint8)),1.2)
et=np.zeros((H,Wd),np.float32); cv2.rectangle(et,(int(.146*Wd),int(.33*H)),(int(.822*Wd),int(.893*H)),1,-1); et=G(et,4); kp=np.clip((.262*H-np.arange(H)[:,None])/12+.5,0,1)*np.ones((1,Wd)); kati=np.maximum(et,kp)
lum=i.mean(2)/255; ed=np.abs(lum-G(lum.astype(np.float32),14))*3; cam=np.clip(.30+ed+.5*np.clip(lum-.8,0,1),0,.92); yaz('sise',np.clip(i,0,255).astype(np.uint8),a*(kati+(1-kati)*cam)); yaz('siseopak',np.clip(i,0,255).astype(np.uint8),a)
u=cv2.imread('../senfoni/u/un.png',-1); i=u[...,:3].astype(np.float32); i=np.clip(i+.25*(i-G(i,1.5)),0,255).astype(np.uint8); yaz('un',i,G(cv2.erode(u[...,3],np.ones((3,3),np.uint8)).astype(np.float32)/255,1))
# yumuşak daire (gölge, ışıma, duman)
Y,X=np.mgrid[-1:1:256j,-1:1:256j]; yaz('yum',np.full((256,256,3),255,np.uint8),np.clip(1-np.hypot(X,Y),0,1)**1.6)
# harfler
def harf(ad,s,font,px,renk,ls=0):
    f=ImageFont.truetype(f'fnt/{font}.ttf',px); xs=[]; x=0
    for ch in s: xs.append(x); x+=f.getlength(ch)+ls
    T=x-ls; up,dn=int(px*1.5),int(px*.35); out=[]
    for ch,x0 in zip(s,xs):
        if ch==' ': continue
        w=int(f.getlength(ch))+24; g=Image.new('L',(w,up+dn),0); ImageDraw.Draw(g).text((12,up),ch,font=f,fill=255,anchor='ls'); g=np.asarray(g); cv2.imwrite(f'u/h_{ad}{len(out)}.png',np.dstack([np.full((up+dn,w,3),renk[::-1],np.uint8),g])); out.append((x0-T/2+w/2-12,w))
    return dict(n=len(out),x=[float(a) for a,_ in out],w=[b for _,b in out],h=up+dn,up=up,T=T)
import json
B=dict(gul=('GÜL','anton',560,(122,20,38),6),gulsuyu=('GÜL SUYU','anton',330,(246,214,208),4),bugday=('BUĞDAY','anton',400,(122,20,38),4),un=('UN','anton',620,(240,226,190),14),
 rose=('rose','jost',64,(122,20,38),16),rosewater=('rose water','jost',58,(246,214,208),14),wheat=('wheat','jost',60,(92,50,14),16),flour=('flour','jost',62,(240,226,190),16))
json.dump({k:harf(k,*v) for k,v in B.items()},open('u/harf.json','w'))
# logo: gerçek dosyanın maskeleri
M={k:cv2.imread(f'../logo/m_{k}.png',0) for k in ('kalp','bevira','organics','cizgi')}; t=np.max(list(M.values()),0); y,x=np.where(t>8); b=(slice(y.min()-20,y.max()+20),slice(x.min()-20,x.max()+20)); oz={}
for k,m in M.items(): m=cv2.resize(m[b],None,fx=.3,fy=.3,interpolation=cv2.INTER_AREA); oz[k]=m; print(k,m.shape,np.argwhere(m>30).min(0),np.argwhere(m>30).max(0))
np.savez('u/logo.npz',**oz)
m=cv2.imread('u/krem_on.png',-1); hh,ww=m.shape[:2]; m[:int(.822*hh),:int(.075*ww),3]=0; cv2.imwrite('u/krem_on.png',m)
m=cv2.imread('u/krem_on.png',-1).astype(np.float32); x=np.arange(ww)/ww; r=np.clip((x-.075)/.05,0,1)*np.clip((.96-x)/.05,0,1); q=np.clip((np.arange(hh)/hh-.818)/.02,0,1)[:,None]; m[...,3]*=np.maximum(q,r[None]); cv2.imwrite('u/krem_on.png',np.clip(m,0,255).astype(np.uint8))
m=cv2.imread('u/siseopak.png',-1).astype(np.float32); hh=m.shape[0]; m=m[int(.5*hh):]; m[...,3]*=np.linspace(0,1,len(m))[:,None]**1.3; cv2.imwrite('u/yansi.png',m.astype(np.uint8))
