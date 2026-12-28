# buyut.py giris cikis: Real-ESRGAN anime x4 (CPU, ncnn), karo karo; çıktı 2160x3840
import sys,numpy as np,ncnn
from PIL import Image
M='/home/user/kopuk/model/esr/models/realesrgan-x4plus'
net=ncnn.Net(); net.opt.num_threads=int(sys.argv[3]) if len(sys.argv)>3 else 1; net.load_param(M+'.param'); net.load_model(M+'.bin')
im=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32)/255; H,W=im.shape[:2]; T,P=126,8
pad=np.pad(im,((P,P),(P,P),(0,0)),'reflect'); out=np.zeros((H*4,W*4,3),np.float32)
for y in range(0,H,T):
  for x in range(0,W,T):
    h,w=min(T,H-y),min(T,W-x); t=pad[y:y+h+2*P,x:x+w+2*P].transpose(2,0,1).copy()
    e=net.create_extractor(); e.input('data',ncnn.Mat(t)); _,o=e.extract('output'); o=np.array(o).transpose(1,2,0)
    out[y*4:(y+h)*4,x*4:(x+w)*4]=o[P*4:(P+h)*4,P*4:(P+w)*4]
Image.fromarray((out.clip(0,1)*255+.5).astype(np.uint8)).resize((round(W*float(sys.argv[4])),round(H*float(sys.argv[4]))),Image.LANCZOS).save(sys.argv[2])
