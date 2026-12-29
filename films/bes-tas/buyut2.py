import sys,glob,os,numpy as np,ncnn
from PIL import Image
M='/home/user/kopuk/model/esr/models/realesr-animevideov3-x2'; net=ncnn.Net(); net.opt.num_threads=1; net.load_param(M+'.param'); net.load_model(M+'.bin')
p=sys.argv[1]
for f in sorted(glob.glob(f'r/{p}[0-9]*.png'))[int(sys.argv[2])::int(sys.argv[3])]:
    o=f'ara/{p}/{os.path.basename(f)[1:]}'
    if os.path.exists(o) or os.path.getsize(f)<1000 or '_y' in f: continue
    im=np.asarray(Image.open(f).convert('RGB')).astype(np.float32)/255; e=net.create_extractor(); dizi=np.ascontiguousarray(im.transpose(2,0,1)); mat=ncnn.Mat(dizi).clone(); e.input('data',mat); _,y=e.extract('out0' if 'out0' in open(M+'.param').read() else 'output'); y=np.array(y).copy(); assert np.isfinite(y).all(); y=y.transpose(1,2,0)
    L=np.asarray(Image.open(f).convert('RGB').resize((1080,1920),Image.LANCZOS)).astype(np.float32)/255; y=y[:1920,:1080]*.6+L*.4; Image.fromarray((y.clip(0,1)*255+.5).astype(np.uint8)).save(o,compress_level=1)
