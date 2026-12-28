import cv2,numpy as np,onnxruntime as ort,sys
from PIL import Image,ImageDraw,ImageFont
F='/home/user/animation-project-skill-by-shaawn/outputs/bevira/fonts/'
W,H=1080,1920
a=cv2.imread('kare/tarla2.png'); s=cv2.imread('kare/su1.png')
P=cv2.resize(cv2.imread('veri/su1.png'),(2160,3840),interpolation=cv2.INTER_AREA)[:,:,::-1]; P.tofile('veri/plaka.bin')
# derinlik
D=ort.InferenceSession('../kopuk/model/midas.onnx'); im=s[:,:,::-1]
x=cv2.resize(im,(384,384),interpolation=cv2.INTER_CUBIC)/255.; x=((x-[.485,.456,.406])/[.229,.224,.225]).astype(np.float32).transpose(2,0,1)[None]
d=D.run(None,{D.get_inputs()[0].name:x})[0].squeeze(); d=(d-d.min())/(d.max()-d.min()); d=cv2.GaussianBlur(cv2.resize(d,(540,960)),(0,0),6)
# su maskesi: iki karenin farkı
df=np.abs(cv2.GaussianBlur(a,(0,0),3).astype(np.float32)-cv2.GaussianBlur(s,(0,0),3)).sum(2); m=((df>14)).astype(np.uint8); m[:1100]=0
m=cv2.morphologyEx(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((25,25))),cv2.MORPH_OPEN,np.ones((9,9))); m=cv2.GaussianBlur(cv2.resize(m.astype(np.float32),(540,960)),(0,0),2)
# çalı (rüzgâr) ve gökyüzü ağırlığı
yy=np.mgrid[0:960,0:540][0]/960.
hsv=cv2.cvtColor(cv2.resize(s,(540,960),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2HSV)
cal=np.clip((yy-.50)/.10,0,1)*np.clip((d-.15)/.35,0,1)*(1-m)*np.clip((1.02-yy)/.2,0.35,1)
cal=cv2.GaussianBlur(cal.astype(np.float32),(0,0),5)
gok=np.clip((.50-yy)/.10,0,1)
np.stack([d,m,cal,gok],2).astype(np.float32).tofile('veri/alan.bin')
# el
g=cv2.imread('veri/el_m.png',0); g[775:,480:598]=0
g=cv2.erode(g,np.ones((2,2)))
E=cv2.resize((cv2.imread('veri/el1.png') if __import__('os').path.exists('veri/el1.png') else cv2.imread('kare/el1.png')),(2160,3840),interpolation=cv2.INTER_AREA)[:,:,::-1]
G=cv2.resize(g,(2160,3840),interpolation=cv2.INTER_CUBIC).astype(np.float32); G=cv2.GaussianBlur(G,(0,0),4); G=np.clip((G-110)/90,0,1)
# kenar rengini içeriden al
ic=(G>.98).astype(np.float32); ic=cv2.erode(ic,np.ones((5,5))); num=cv2.GaussianBlur(E.astype(np.float32)*ic[...,None],(0,0),5); den=cv2.GaussianBlur(ic,(0,0),5)[...,None]
k=np.where(ic[...,None]>0,1,0)*1.; k=cv2.GaussianBlur(k.astype(np.float32),(0,0),1.5)[...,None]
E2=np.where(den>.02,num/np.maximum(den,1e-3),E); E=E*k+E2*(1-k)
R=np.dstack([E,G*255]).clip(0,255).astype(np.uint8)[1640:2440]; R.tofile('veri/el.bin')
# logo katmanları 2x (2160x3840'ın üst yarısı)
S=.9
def yer(ad):
    m=cv2.imread(ad,0); s=S*2/4; M=np.float32([[s,0,1080-745.5*4*s],[0,s,370-142*4*s]])
    b=cv2.GaussianBlur(m,(0,0),1.0); return cv2.warpAffine(b,M,(2160,2000),flags=cv2.INTER_AREA)
K=[yer(f'm_{n}.png') for n in ('kalp','bevira','organics','cizgi')]
f=ImageFont.truetype(F+'italic.ttf',128); t1,t2='Reveal Your Nature, ','Glow'
w1=f.getlength(t1); w=f.getlength(t1+t2); x0=(2160-w)/2
for t,x in((t1,x0),(t2,x0+w1)):
    i=Image.new('L',(2160,2000)); ImageDraw.Draw(i).text((x,1806),t,font=f,fill=255,anchor='ls',stroke_width=1); K.append(np.array(i))
print('slogan',x0/2,(x0+w1)/2,(x0+w)/2)
np.stack(K,2).tofile('veri/logo.bin')
n,l,st,ce=cv2.connectedComponentsWithStats((K[1]>100).astype(np.uint8)); q=sorted([(c[0],c[1],s[2]) for c,s in zip(ce[1:],st[1:]) if s[4]>300]); print('harf',[(round(a/2),round(b/2),c//2) for a,b,c in q])
# kontrol
o=P[::4,::4].astype(np.float32); L=[cv2.resize(k[...],(540,500),interpolation=cv2.INTER_AREA)/255. for k in K]
for k,c in zip(L,[(105,108,62)]+[(109,13,31)]*5): o[:500]=o[:500]*(1-k[...,None])+np.array(c)*k[...,None]
B=np.hstack([o,np.dstack([d*255]*3),np.dstack([m*255,cal*255,gok*255])]); e=cv2.resize(R,(540,200),interpolation=cv2.INTER_AREA).astype(np.float32); al=e[...,3:]/255; B[410:610,540:1080]=B[410:610,540:1080]*(1-al)+e[...,:3]*al
cv2.imwrite('t.png',B[:,:,::-1])
