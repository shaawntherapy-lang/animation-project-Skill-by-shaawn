import cv2,numpy as np,onnxruntime as ort,subprocess,json,os
R='/home/user/animation-project-skill-by-shaawn/outputs/bevira/'
so=ort.SessionOptions(); so.intra_op_num_threads=1; S=ort.InferenceSession(R+'v2/models/depth_anything_v2_vits.onnx',so); I=S.get_inputs()[0].name
O='film/assets/img/'
wet={'r3':.685,'d2':.712,'j1':.70,'z1':.60}; ufuk={'r2':.40,'d2':.39,'j1':.36,'z1':.30}
prev=[]
for k in ('r1','r2','r3','d1','d2','j1','z1'):
    im=cv2.imread(f'kare/{k}.png'); x=cv2.resize(im,(518,518),interpolation=cv2.INTER_AREA)[...,::-1]/255.; x=(x-[.485,.456,.406])/[.229,.224,.225]
    d=S.run(None,{I:x.transpose(2,0,1)[None].astype(np.float32)})[0].squeeze(); lo,hi=np.percentile(d,1),np.percentile(d,99.5); d=np.clip((d-lo)/(hi-lo),0,1); d=cv2.resize(d.astype(np.float32),(540,960),interpolation=cv2.INTER_CUBIC).clip(0,1)
    if k=='d1': d=np.full_like(d,.4); yy,xx=np.mgrid[0:960,0:540]; r=np.hypot(xx-270,yy-480)/540; d+=.35*(1/(1+np.exp((r-.435)*60)))
    ao=np.zeros_like(d)
    for s in (6,16,40): ao+=np.clip(cv2.GaussianBlur(d,(0,0),s)-d-.004,0,None)
    ao=1-np.clip(ao*3.2,0,.75); dd=cv2.GaussianBlur(cv2.dilate(d,np.ones((5,5))),(0,0),2.2)
    cv2.imwrite(O+k+'_d.png',(np.dstack([np.zeros_like(d),ao,dd])*255).astype(np.uint8))
    Y=np.mgrid[0:960,0:540][0]/960.; sky=np.zeros_like(d); w=np.zeros_like(d); sw=np.zeros_like(d)
    if k in ufuk: sky=((d<.035)&(Y<ufuk[k])).astype(np.float32)
    if k in wet: w=((Y>wet[k])&(d>.45)).astype(np.float32); n,l,s,_=cv2.connectedComponentsWithStats(w.astype(np.uint8)); w=(l==1+np.argmax(s[1:,4])).astype(np.float32); w=cv2.morphologyEx(w,cv2.MORPH_CLOSE,np.ones((25,25)))
    if k=='r2': w=((Y>.404)&(Y<.436)&(cv2.resize(im,(540,960)).mean(2)>118)).astype(np.float32); w=cv2.morphologyEx(w,cv2.MORPH_OPEN,np.ones((5,15)))
    if k in ('r2','d2','j1','z1'): sw=(1-cv2.dilate(sky,np.ones((9,9))))*(1-cv2.dilate(w,np.ones((13,13))))*np.clip(d*3,0,1)
    g=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
    m=np.dstack([g(w,2.5),g(sw,6),g(sky,5)]); cv2.imwrite(O+k+'_m.png',(m*255).clip(0,255).astype(np.uint8)); prev.append(np.vstack([cv2.resize((np.dstack([dd,ao,d])*255).astype(np.uint8),(270,480)),cv2.resize((m*255).astype(np.uint8),(270,480))]))
cv2.imwrite('log/dm.jpg',np.hstack(prev))
# sprite atlası: 4x3 hücre 256
p=cv2.imread('kare/p1.png').astype(np.float32); H,W=p.shape[:2]; b,gc,r=p[...,0],p[...,1],p[...,2]; k=b-np.maximum(gc,r); a=1-np.clip((k-18)/(70),0,1)
a=np.where((b>90)&(k>95),0,a); at=np.zeros((768,1024,4),np.uint8); m=(a>.5).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); n,l,s,c=cv2.connectedComponentsWithStats(m); ids=[i for i in range(1,n) if s[i,4]>1500]; ids.sort(key=lambda i:(round(c[i][1]/200),c[i][0])); print(len(ids),[tuple(s[i]) for i in ids])
rows=[[],[],[]]; ys=sorted(ids,key=lambda i:c[i][1])
for q in range(3): rows[q]=sorted(ys[q*4:q*4+4],key=lambda i:c[i][0])
for q in range(3):
    for j,i in enumerate(rows[q]):
        x,y,w,h=s[i][:4]; e=6; A=(a*(cv2.dilate((l==i).astype(np.uint8),np.ones((5,5)))))[y-e:y+h+e,x-e:x+w+e]; C=p[y-e:y+h+e,x-e:x+w+e].copy(); C[...,0]=np.minimum(C[...,0],np.maximum(C[...,1],C[...,2])*(.93 if q==0 else .75))
        solid=cv2.erode((A>.95).astype(np.uint8),np.ones((3,3),np.uint8)); C=np.where(solid[...,None]>0,C,cv2.inpaint(C.astype(np.uint8),1-solid,3,cv2.INPAINT_TELEA)) if q<2 else C
        f=236/max(A.shape); w2,h2=int(A.shape[1]*f),int(A.shape[0]*f); C=cv2.resize(C.astype(np.float32),(w2,h2),interpolation=cv2.INTER_CUBIC); A=cv2.resize(A.astype(np.float32),(w2,h2),interpolation=cv2.INTER_CUBIC); X=j*256+(256-w2)//2; Yy=q*256+(256-h2)//2
        cell=at[q*256:q*256+256,j*256:j*256+256]; cell[...,:3]=C[A>.9].mean(0) if q!=2 else (60,130,190); at[Yy:Yy+h2,X:X+w2,:3]=C.clip(0,255); at[Yy:Yy+h2,X:X+w2,3]=(A.clip(0,1)*255)
cv2.imwrite(O+'sprite.png',at)
# döşenebilir gürültü
rng=np.random.default_rng(7)
def fb(o0):
    z=np.zeros((512,512),np.float32)
    for o in range(6):
        n=o0*2**o
        if n>256: break
        q=rng.random((n,n)).astype(np.float32); q=np.pad(q,2,'wrap'); f=512/n; q=cv2.resize(q,None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC); e=int(2*f); z+=q[e:e+512,e:e+512]*.55**o
    return (z-z.min())/(z.max()-z.min())
cv2.imwrite(O+'noise.png',(np.dstack([fb(4),fb(8),fb(4)])*255).astype(np.uint8))
# ürünler: gölge alfa + önizleme
from scipy.ndimage import median_filter,gaussian_filter1d
q=cv2.imread('u/gulyagi.png',-1); A=q[...,3]>128; h,w=A.shape; L=np.array([np.where(r)[0][0] if r.any() else 0 for r in A],float); Rr=np.array([np.where(r)[0][-1] if r.any() else 0 for r in A],float)
cut=int(h*.445); mm=np.zeros((h,w),np.float32); X=np.arange(w)
for v in (L,Rr):
    for (i0,i1,n) in ((26,cut-2,81),(cut+2,h-22,121)): v[i0:i1]=gaussian_filter1d(median_filter(v[i0:i1],n,mode='nearest'),4,mode='nearest')
for y in range(h): mm[y]=np.clip(X-L[y]-1.5,0,1)*np.clip(Rr[y]-1.5-X,0,1)
q[...,3]=(cv2.GaussianBlur(mm,(0,0),.9)*255*(1 if True else 0)).astype(np.uint8); cv2.imwrite('u/gulyagi2.png',q)
P={}
for n,f in dict(gulsuyu='gulsuyu',gulyagi='gulyagi2',un='un',kopuk='kopuk',toner='toner',ampul='ampul',serum='serum',krem='krem',goz='goz').items():
    q=cv2.imread(f'u/{f}.png',-1)
    if q.shape[0]>1000: s=1000/q.shape[0]; q=cv2.resize(q,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
    y,x=np.where(q[...,3]>12); q=q[y.min():y.max()+1,x.min():x.max()+1]; cv2.imwrite(O+n+'.png',q); P[n]=[q.shape[1],q.shape[0]]
json.dump(P,open('film/assets/urun.json','w')); print(P)
# müzik zarfı 60 fps (2.0 s'den)
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss','2.0','-i','ses/m1.mp3','-ac','1','-ar','24000','-f','f32le','-'],capture_output=True).stdout,np.float32)
e=np.array([np.sqrt((a[max(0,i*400-600):i*400+600]**2).mean()) for i in range(60*30)]); e=gaussian_filter1d(e/np.percentile(e,99),2.5).clip(0,1.1); json.dump([round(float(v),3) for v in e],open('film/assets/env.json','w'))
