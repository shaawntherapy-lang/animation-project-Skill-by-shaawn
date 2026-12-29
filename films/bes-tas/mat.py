import cv2,numpy as np,onnxruntime as o
s=o.InferenceSession('../slayt/u/isnet.onnx',providers=['CPUExecutionProvider'])
im=cv2.imread('/home/user/animation-project-skill-by-shaawn/outputs/bevira/ecobe/seramid-krem/foto-02.jpg'); h,w=im.shape[:2]
x=cv2.resize(im,(1024,1024))[...,::-1].astype(np.float32)/255-.5; p=s.run(None,{s.get_inputs()[0].name:x.transpose(2,0,1)[None]})[0][0,0]; p=(p-p.min())/(p.max()-p.min()); a=cv2.resize(p,(w,h)); cv2.imwrite('log/acik.png',np.dstack([im,(a*255).astype(np.uint8)]))
