import cv2,numpy as np,onnxruntime as ort
o=ort.SessionOptions(); o.intra_op_num_threads=3; A=ort.InferenceSession('model/isnet-anime.onnx',o)
I=lambda n:cv2.imread(f'kare/{n}.png')
def net(im,x0,y0,w,h):
    c=im[y0:y0+h,x0:x0+w][:,:,::-1]; k=1024/max(w,h); r=cv2.resize(c,(int(w*k),int(h*k))); z=np.zeros((1024,1024,3),np.float32); z[:r.shape[0],:r.shape[1]]=r/255.; z-=np.array([.485,.456,.406],np.float32)
    p=A.run(None,{A.get_inputs()[0].name:z.transpose(2,0,1)[None]})[0].squeeze()[:r.shape[0],:r.shape[1]]; o=np.zeros(im.shape[:2],np.float32); o[y0:y0+h,x0:x0+w]=cv2.resize(p,(w,h)); return o
k2,k5s,k5=I('k2'),I('k5s'),I('k5')
# filizsiz k2
d=cv2.GaussianBlur(np.abs(k5.astype(np.float32)-k5s).max(2),(0,0),1); f5=np.zeros(d.shape,np.float32); f5[905:1112,250:402]=1; f5=cv2.GaussianBlur(cv2.dilate(f5,np.ones((5,5))),(0,0),5); k2s=(k2*(1-f5[...,None])+k5s*f5[...,None]).astype(np.uint8); cv2.imwrite('kare/k2s.png',k2s)
bgd={'k0s':I('k3'),'k5s':I('k6'),'k2s':I('k6')}
for n in ('k0s','k5s','k2s'):
    im=I(n); p=net(im,120,560,636,636); print(n,p.max()); p=p/max(p.max(),1e-3)
    g=np.full(im.shape[:2],cv2.GC_BGD,np.uint8); D=np.abs(im.astype(np.float32)-bgd[n]).max(2); x0=140 if n=='k0s' else 330
    g[655:1100,x0:745]=cv2.GC_PR_BGD; g[(p>.25)&(g!=0)]=cv2.GC_PR_FGD; g[cv2.erode((p>.6).astype(np.uint8),np.ones((9,9)))>0]=cv2.GC_FGD
    e=cv2.ellipse(np.zeros(im.shape[:2],np.uint8),(520,880),(95,130),-15,0,360,1,-1); g[e>0]=1
    m=cv2.grabCut(im,g,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)[0]; a=((m==1)|(m==3)).astype(np.uint8)
    c,l,s,_=cv2.connectedComponentsWithStats(a); a=(l==1+np.argmax(s[1:,4])).astype(np.uint8); a=cv2.morphologyEx(a,3,np.ones((5,5))); cv2.imwrite(f'm/{n}_kus.png',a*255)
    cv2.imwrite(f'log/m_{n}.jpg',np.where(a[...,None]>0,im,(im*.15+np.array([150,0,150])).astype(np.uint8))[600:1140,120:756])
