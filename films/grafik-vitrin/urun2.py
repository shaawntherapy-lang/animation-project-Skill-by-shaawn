import cv2,numpy as np
def yaz(n,a): cv2.imwrite(f'b/{n}.png',np.clip(a,0,255).astype(np.uint8))
# kutular: ön ve yan yüz ayrı düzeltilir (2x kırpım pikseli)
K={'aloe':[(43,53),(582,77),(563,806),(43,768),(606,58),(592,783)],
'cica':[(42,70),(570,87),(566,797),(48,772),(600,67),(595,775)],
'collagen':[(35,59),(576,73),(572,781),(50,767),(588,46),(588,757)],
'hyaluronic-acid':[(49,51),(574,78),(565,804),(50,767),(609,58),(604,777)]}
W,H,D=720,980,120
for n,q in K.items():
    im=cv2.imread(f'ara/x_mk-{n}.png'); s=im.shape[1]/760; q=(np.float32(q)*1.1863-2)*s; e=3*s
    f=q[[0,1,2,3]]+np.float32([(e,e),(-e,e),(-e,-e),(e,-e)])
    r=cv2.warpPerspective(im,cv2.getPerspectiveTransform(f,np.float32([(0,0),(W,0),(W,H),(0,H)])),(W,H),flags=cv2.INTER_AREA)
    y=cv2.warpPerspective(im,cv2.getPerspectiveTransform(q[[1,4,5,2]],np.float32([(0,0),(D,0),(D,H),(0,H)])),(D,H),flags=cv2.INTER_AREA)
    yaz('mk_'+n,r); yaz('my_'+n,y)
# tüpler, şişeler
HH={'krem':760}
for n in 'ampul goz gulsuyu gulyagi2 kopuk krem serum toner'.split():
    rgb=cv2.imread(f'ara/x_{n}.png'); al=cv2.imread(f'ara/a_{n}.png',0); h=HH.get(n,1300); w=round(al.shape[1]*h/al.shape[0])
    rgb=cv2.resize(rgb,(w,h),interpolation=cv2.INTER_AREA); al=cv2.resize(al,(w,h),interpolation=cv2.INTER_CUBIC).astype(float)
    al=np.clip((cv2.GaussianBlur(al,(0,0),1.2)-150)*255/70,0,255); yaz(n,np.dstack([rgb,al]))
u=cv2.imread('/home/user/senfoni/u/un.png',-1); yaz('un',cv2.resize(u,None,fx=1300/u.shape[0],fy=1300/u.shape[0],interpolation=cv2.INTER_AREA))
g=cv2.imread('../on/u/siseopak.png',-1); yaz('gulsuyu',cv2.resize(g,None,fx=1300/g.shape[0],fy=1300/g.shape[0],interpolation=cv2.INTER_AREA))
DOLU={('yesil',1),('yesil',3),('yesil',7),('meyve',0),('meyve',4)}
# nesneler
for f in ('yesil','meyve','kol'):
    im=cv2.imread(f'kare/{f}.png').astype(np.float32); im=cv2.resize(im,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC)
    sat=im.max(2)-im.min(2); d=255-im.min(2); a=np.clip((d-10)/28,0,1)
    if f!='kol': a=np.maximum(np.clip((sat-(16 if f=='meyve' else 30))/26,0,1),np.clip((d-105)/40,0,1)*1)
    m=(a>.3).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((41,41),np.uint8)) if f=='kol' else cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((13,13),np.uint8))
    n,l,st,c=cv2.connectedComponentsWithStats(cv2.dilate(m,np.ones((45,45),np.uint8)) if f!='kol' else m); k=0
    ob=sorted([i for i in range(1,n) if st[i][4]>9000],key=lambda i:(round(c[i][1]/330),c[i][0]))
    for i in ob:
        x,y,w,h,_=st[i]; M=(l[y:y+h,x:x+w]==i); cn,_=cv2.findContours((m[y:y+h,x:x+w]*M).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
        ic=np.zeros((h,w),np.uint8); cv2.drawContours(ic,cn,-1,1,-1); ic=cv2.erode(ic,np.ones((5,5),np.uint8)).astype(np.float32)
        dolu=f=='kol' or (f,k) in DOLU; A=(np.maximum(a[y:y+h,x:x+w]*M,cv2.GaussianBlur(ic,(0,0),1.3)) if dolu else cv2.GaussianBlur(a[y:y+h,x:x+w]*M,(0,0),.8)); A=A[...,None]
        if f=='meyve' and k==3: A=(np.clip(d[y:y+h,x:x+w]/60,0,1)*M)[...,None]
        C=np.where(A>.02,(im[y:y+h,x:x+w]-255*(1-A))/np.maximum(A,.02),255); yaz(f'o_{f}{k}',np.dstack([C,A*255])); k+=1
    print(f,k)
