# v2 -> v3: başlık küçülür ve kayar, logo bir tık daha büyür
import re; exec(open('kapak-kus/logo_buyut.py').read().split('for ad,kutu')[0])
for ad,lk,bk,renk,olc,by,yer in (('marka',(262,584,360,720),(594,848,190,906),None,.85,650,(268,624)),('kus',(262,612,340,740),(628,874,140,1030),None,.86,668,(268,634))):
    p=f'kapak-{ad}/bevira-{ad}-kapak-'; o=cv2.imread(p+'v2-9x16.png').astype(np.float32); y0,y1,x0,x1=bk; once=o.copy(); o=sil(o,*lk)
    l=cv2.GaussianBlur(o[y0:y1,x0-20:x0].mean(1)[:,None],(1,31),0)[:,0]; g=cv2.GaussianBlur(o[y0:y1,x1:x1+20].mean(1)[:,None],(1,31),0)[:,0]; t=np.linspace(0,1,x1-x0)[None,:,None]
    r=once[y0:y1,x0:x1]; bg=l[:,None]*(1-t)+g[:,None]*t; lum=r.mean(2); koyu=lum<np.percentile(lum,4)+12; c=np.median(r[koyu],0); d=bg-c; a=np.clip(((bg-r)*d).sum(2)/(d*d).sum(2),0,1); m=cv2.dilate((a>.45).astype(np.uint8),np.ones((9,9)))
    a=np.clip((a-.12)/.8,0,1)*m; print(ad,'renk',c)
    # yalnız harflerin altı doldurulur; zeminin kendi dokusu ve ışığı kalır
    M=np.zeros((H,W),np.uint8); M[y0:y1,x0:x1]=cv2.dilate(m,np.ones((7,7))); w=(1-M).astype(np.float32); pay=np.zeros_like(o); pd=np.zeros((H,W),np.float32)
    for s,ag in ((8,1),(20,.05),(50,.002)): pay+=ag*cv2.GaussianBlur(o*w[...,None],(0,0),s); pd+=ag*cv2.GaussianBlur(w,(0,0),s)
    f=pay/np.maximum(pd,1e-6)[...,None]; rng=np.random.default_rng(1); f+=cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype(np.float32),(0,0),1)[...,None]*3; e=cv2.GaussianBlur(M.astype(np.float32),(0,0),1.5)[...,None]; o=o*(1-e)+f*e
    ys=np.where(a.max(1)>.5)[0]; xs=np.where(a.max(0)>.5)[0]; cx=(xs[0]+xs[-1])/2; print('yazi',y0+ys[0],y0+ys[-1],x0+xs[0],x0+xs[-1])
    A=np.float32([[olc,0,540-cx*olc],[0,olc,by-ys[0]*olc]]); a2=cv2.warpAffine(cv2.GaussianBlur(a,(0,0),.4).astype(np.float32),A,(W,H),flags=cv2.INTER_CUBIC)[...,None].clip(0,1); o=o*(1-a2)+c*a2
    o=np.clip(ciz(o,*yer),0,255).astype(np.uint8); cv2.imwrite(p+'v3-9x16.png',o); cv2.imwrite(p+'v3-3x4.png',o[240:1680])
