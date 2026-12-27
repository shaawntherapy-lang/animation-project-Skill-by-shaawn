import sys,numpy as np,onnxruntime as ort,cv2
o=ort.SessionOptions(); o.intra_op_num_threads=2
A=ort.InferenceSession('model/isnet-anime.onnx',o); D=ort.InferenceSession('model/midas.onnx',o)
print([i.shape for i in A.get_inputs()],[i.shape for i in D.get_inputs()])
for s in sys.argv[1:]:
    im=cv2.imread(f'kare/{s}.png')[:,:,::-1]; H,W=im.shape[:2]
    k=1024/max(H,W); r=cv2.resize(im,(int(W*k),int(H*k))); c=np.zeros((1024,1024,3),np.float32); x0=(1024-r.shape[1])//2; y0=(1024-r.shape[0])//2
    c[y0:y0+r.shape[0],x0:x0+r.shape[1]]=r/255.; c-=np.array([.485,.456,.406],np.float32)
    p=A.run(None,{A.get_inputs()[0].name:c.transpose(2,0,1)[None]})[0].squeeze()[y0:y0+r.shape[0],x0:x0+r.shape[1]]
    cv2.imwrite(f'm/{s}_kisi.png',cv2.resize((p.clip(0,1)*255).astype(np.uint8),(W,H),interpolation=cv2.INTER_CUBIC))
    x=cv2.resize(im,(384,384),interpolation=cv2.INTER_CUBIC)/255.; x=((x-[.485,.456,.406])/[.229,.224,.225]).astype(np.float32).transpose(2,0,1)[None]
    d=D.run(None,{D.get_inputs()[0].name:x})[0].squeeze(); d=(d-d.min())/(d.max()-d.min())
    cv2.imwrite(f'm/{s}_derin.png',cv2.resize((d*255).astype(np.uint8),(W,H),interpolation=cv2.INTER_CUBIC))
