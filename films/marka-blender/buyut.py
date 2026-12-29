# r1/*.png (648x1152) -> dn/*.png (1080x1920)
import glob,os,sys,numpy as np,ncnn
from PIL import Image
M='/home/user/kopuk/model/esr/models/realesr-animevideov3-x2'; net=ncnn.Net(); net.opt.num_threads=1; net.load_param(M+'.param'); net.load_model(M+'.bin'); os.makedirs('dn',exist_ok=True); ad='out0' if 'out0' in open(M+'.param').read() else 'output'
for f in sorted(glob.glob('r1/*.png'))[:17][int(sys.argv[1])::4]:
    o='dn/'+os.path.basename(f); g=Image.open(f).convert('RGB'); im=np.asarray(g).astype(np.float32)/255; d=np.ascontiguousarray(im.transpose(2,0,1)); m=ncnn.Mat(d).clone(); e=net.create_extractor(); e.input('data',m); _,y=e.extract(ad); y=np.array(y).copy(); assert np.isfinite(y).all()
    y=Image.fromarray((y.transpose(1,2,0).clip(0,1)*255+.5).astype(np.uint8)).resize((1080,1920),Image.LANCZOS); L=g.resize((1080,1920),Image.LANCZOS); z=np.asarray(Image.blend(L,y,.5)).astype(np.float32)/255; q=np.asarray(Image.open('r2/'+os.path.basename(f)).convert('RGB').resize((1080,1920))).astype(np.float32)/255; Y,X=np.mgrid[0:1920,0:1080]; sm=lambda v:np.clip(v,0,1)**2*(3-2*np.clip(v,0,1)); k=(sm((X-24)/28)*sm((1056-X)/28)*sm((Y-848)/26)*sm((1494-Y)/40))[...,None]; z=z*(1-k)+q*k
    z=z*(1-.42*(1-z)*(1-z)*2*z**.2)*1.07; l=z.mean(2,keepdims=True); z=l+(z-l)*np.array([1.0,1.0,.9]); yy,xx=np.mgrid[0:1920,0:1080]; v=1-.34*np.clip(np.hypot((xx-540)/760,(yy-1120)/1180)-.45,0,1)[...,None]; z=z*v*np.array([.985,1.,1.045]); Image.fromarray((z.clip(0,1)*255+.5).astype(np.uint8)).save(o,compress_level=1)
