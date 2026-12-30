# Kapaktaki logoyu siler, sahneyi aşağı kaydırır, gerçek logoyu büyük çizer.
import cv2,numpy as np
W,H=1080,1920; L='/home/user/logo/'
def sil(o,y0,y1,x0,x1):
    l=cv2.GaussianBlur(o[y0:y1,x0-30:x0].mean(1)[:,None],(1,31),0)[:,0]; g=cv2.GaussianBlur(o[y0:y1,x1:x1+30].mean(1)[:,None],(1,31),0)[:,0]; t=np.linspace(0,1,x1-x0)[None,:,None]; d=l[:,None]*(1-t)+g[:,None]*t
    u=o[y0:y1,50:x0-15]; r=np.concatenate([u,u[:,::-1]]*4,1)[:,:x1-x0]; d=d+r-cv2.GaussianBlur(r,(0,0),5); e=np.zeros((y1-y0,x1-x0),np.float32); e[8:-6,10:-10]=1; e=cv2.GaussianBlur(e,(0,0),3)[...,None]; o[y0:y1,x0:x1]=o[y0:y1,x0:x1]*(1-e)+d*e; return o
def kay(o,n,b=240): return np.vstack([cv2.resize(o[:b],(W,b+n),interpolation=cv2.INTER_CUBIC),o[b:H-n]])
def ciz(o,ust,alt):
    lo=cv2.imread('kapak-kus/logo.png'); M=[(cv2.imread(L+f'm_{n}.png',0),c) for n,c in (('kalp',(105,108,62)),('bevira',(109,13,31)),('organics',(109,13,31)),('cizgi',(105,108,62)))]
    q=M[0][0].shape[1]/lo.shape[1]; yy,xx=np.where(np.max([m for m,_ in M],0)>128); r=(xx.min()/q,xx.max()/q,yy.min()/q,yy.max()/q); s=(alt-ust)/(r[3]-r[2]); print('genislik',(r[1]-r[0])*s)
    for k,c in M:
        A=np.float32([[s*3/q,0,(540-(r[0]+r[1])/2*s)*3],[0,s*3/q,(ust-r[2]*s)*3]]); k=cv2.GaussianBlur(k,(0,0),max(.3,q/s/6)); k=cv2.resize(cv2.warpAffine(k,A,(W*3,H*3)),(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)[...,None]/255; o=o*(1-k)+np.float32(c[::-1])*k
    return o
for ad,kutu,n,yer in (('marka',(300,496,410,670),72,(276,568)),('kus',(288,544,330,750),62,(278,596))):
    p=f'kapak-{ad}/bevira-{ad}-kapak-'; o=cv2.imread(p+'9x16.png').astype(np.float32); o=ciz(kay(sil(o,*kutu),n),*yer); o=np.clip(o,0,255).astype(np.uint8)
    cv2.imwrite(p+'v2-9x16.png',o); cv2.imwrite(p+'v2-3x4.png',o[240:1680])
