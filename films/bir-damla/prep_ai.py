import sys,zipfile,pickle,io,numpy as np,cv2,onnx,onnxruntime as ort,os
from onnx import helper as h,numpy_helper as nh,TensorProto as T
W=os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../outputs/bevira/v2"); M=W+'/models/'
def build():
    z=zipfile.ZipFile(M+'esr.pth'); root=z.namelist()[0].split('/')[0]
    class U(pickle.Unpickler):
        def find_class(s,m,n):
            if n=='_rebuild_tensor_v2': return lambda st,off,size,stride,*a:(st,off,size)
            if n=='OrderedDict':
                from collections import OrderedDict; return OrderedDict
            if n.endswith('Storage'): return n
            raise ValueError(m+n)
        def persistent_load(s,p):
            d={'FloatStorage':np.float32,'HalfStorage':np.float16}[p[1]]
            return np.frombuffer(z.read(f'{root}/data/{p[2]}'),d).astype(np.float32)
    sd=U(io.BytesIO(z.read(root+'/data.pkl'))).load(); sd=sd.get('params',sd)
    sd={k:v[0][v[1]:v[1]+int(np.prod(v[2]))].reshape(v[2]) for k,v in sd.items()}
    ids=sorted({int(k.split('.')[1]) for k in sd}); nodes=[];init=[];x='x'
    for i in ids:
        w=sd[f'body.{i}.weight']
        if w.ndim==4:
            init+=[nh.from_array(w.copy(),f'w{i}'),nh.from_array(sd[f'body.{i}.bias'].copy(),f'b{i}')]
            nodes.append(h.make_node('Conv',[x,f'w{i}',f'b{i}'],[f'o{i}'],pads=[1]*4))
        else:
            init.append(nh.from_array(w.reshape(-1,1,1).copy(),f'w{i}')); nodes.append(h.make_node('PRelu',[x,f'w{i}'],[f'o{i}']))
        x=f'o{i}'
    init.append(nh.from_array(np.array([1,1,4,4],np.float32),'sc'))
    nodes+=[h.make_node('DepthToSpace',[x],['ps'],blocksize=4,mode='CRD'),h.make_node('Resize',['x','','sc'],['up'],mode='nearest',nearest_mode='floor',coordinate_transformation_mode='asymmetric'),h.make_node('Add',['ps','up'],['y'])]
    g=h.make_graph(nodes,'e',[h.make_tensor_value_info('x',T.FLOAT,[1,3,None,None])],[h.make_tensor_value_info('y',T.FLOAT,None)],init)
    onnx.save(h.make_model(g,opset_imports=[h.make_opsetid('',17)],ir_version=9),M+'esr.onnx')
if not os.path.exists(M+'esr.onnx'): build()
o=ort.SessionOptions(); o.intra_op_num_threads=int(os.environ.get('N','4'))
def up(im,scale):   # im BGR u8 -> scale of original
    s=ort.InferenceSession(M+'esr.onnx',o); H,Wd=im.shape[:2]; P=16;TS=256; out=np.zeros((H*4,Wd*4,3),np.float32)
    p=cv2.copyMakeBorder(im,P,P,P,P,cv2.BORDER_REFLECT)
    for y in range(0,H,TS):
        for x in range(0,Wd,TS):
            a,b=min(TS,H-y),min(TS,Wd-x)
            t=p[y:y+a+2*P,x:x+b+2*P,::-1].astype(np.float32).transpose(2,0,1)[None]/255
            r=s.run(None,{'x':t})[0][0].transpose(1,2,0)[P*4:(P+a)*4,P*4:(P+b)*4]
            out[y*4:(y+a)*4,x*4:(x+b)*4]=r[:,:,::-1]
    out=(np.clip(out,0,1)*255).round().astype(np.uint8)
    return out if scale==4 else cv2.resize(out,(int(Wd*scale),int(H*scale)),interpolation=cv2.INTER_AREA)
def depth(im):
    s=ort.InferenceSession(M+'depth_anything_v2_vits_dynamic.onnx',o); inp=s.get_inputs()[0]
    t=cv2.resize(im,(518,924),interpolation=cv2.INTER_AREA)[:,:,::-1].astype(np.float32)/255
    t=((t-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype(np.float32)
    d=np.squeeze(s.run(None,{inp.name:t})[0]); return (d-d.min())/(d.max()-d.min())
if __name__=='__main__':
    for a in sys.argv[1:]:
        n,sc,dp=a.split(':'); im=cv2.imread(f'{W}/img/{n}.jpg'); u=up(im,float(sc)); cv2.imwrite(f'{W}/img/{n}_x.png',u,[cv2.IMWRITE_PNG_COMPRESSION,1])
        if dp=='1':
            d=depth(im); np.save(f'{W}/img/{n}_d.npy',d); cv2.imwrite(f'{W}/img/{n}_d.png',(d*255).astype(np.uint8))
        print(n,u.shape,flush=True)
