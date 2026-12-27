# kaynak görselleri ve haritaları C++ için ham veriye çevirir
import numpy as np,cv2,os,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=756,1344; MW,MH=540,960
B='/home/user/animation-project-skill-by-shaawn/outputs/bevira/'
def oku(p): return cv2.imread(p)[:,:,::-1].astype(np.float32)/255
def yumusak(a,s): return cv2.GaussianBlur(a.astype(np.float32),(0,0),s)
def poly(pts):
    im=Image.new('L',(W,H),0); ImageDraw.Draw(im).polygon([(x*W,y*H) for x,y in pts],fill=255); return np.asarray(im)/255.
hor=dict(s1=.70,s2b=1,s3=.38,s4b=0,s5=1,s6=.52,s7=.70)
for s in ['s1','s2b','s3','s4b','s5','s6','s7']:
    im=oku(f'kare/{s}.png'); R,G,Bl=im[...,0],im[...,1],im[...,2]; Y=np.mgrid[0:H,0:W][0]/H; X=np.mgrid[0:H,0:W][1]/W
    d=cv2.imread(f'm/{s}_derin.png',0)/255.; k=cv2.imread(f'm/{s}_kisi.png',0)/255.
    k=np.clip((k-.3)/.45,0,1); 
    if s in('s3','s4b','s7'): k=k*0
    yesil=(G>Bl+.035); sky=(~yesil)&(Y<hor[s])&(k<.2)
    if s=='s4b': sky=sky*0
    if s!='s4b':
        dl=(k>.2)|((Y>hor[s]-.13)&yesil); sky=(cv2.morphologyEx(sky.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((61,61)))>0)&(~dl)&(Y<hor[s])
    if s=='s3': sky=sky&(Y<.44)
    water=np.zeros((H,W))
    if s=='s1': water=((Bl>R+.12)&(Y>.685)&(Y<.735)).astype(float)
    if s=='s3': water=((Bl>R+.10)&(Bl>G-.03)&(Y>.485)&(Y<.8)&(X>.3)).astype(float)
    if s=='s6':
        water=poly([(0,.69),(.15,.683),(.35,.678),(.47,.688),(.52,.725),(.6,.752),(.75,.778),(.88,.802),(1,.808),(1,1),(0,1)]); water*=1-np.where(Y<.728,k,0)
    if s=='s7':
        water=poly([(0,.795),(.2,.785),(.35,.772),(.65,.772),(.85,.785),(1,.80),(1,1),(0,1)]); water*=1-poly([(.215,.845),(.27,.818),(.4,.805),(.6,.805),(.72,.818),(.775,.845),(.76,.88),(.68,.897),(.5,.902),(.32,.897),(.235,.88)])
    wind=(yesil&(Y>.55)).astype(float)*np.clip((Y-.6)/.35,0,1) if s!='s4b' else k*0
    if s=='s5':
        lum=im.mean(2); wind=((lum<.55)&(R>Bl+.02)&(k>.3)).astype(float); wind=np.maximum(wind,((X<.42)&(Y>.62)&(k>.05))*1.*(lum<.62)); wind*=np.clip(np.hypot(X-.62,(Y-.47)*1.6)/.45-.35,0,1)
        wind[(Y>.55)&(X>.33)&(X<.62)&(Y<.78)]*=.25
    if s=='s4b': wind=np.clip((d-.3)/.2,0,1)
    d=np.maximum(d,k*np.percentile(d[k>.8],40) if (k>.8).any() else 0)
    dd=yumusak(cv2.dilate(d.astype(np.float32),np.ones((9,9))),5)
    M=[dd,yumusak(k,.7),yumusak(sky.astype(float),7),yumusak(water,2.2),yumusak(wind,9)]
    np.stack([cv2.resize(m.astype(np.float32),(MW,MH),interpolation=cv2.INTER_AREA) for m in M],-1).clip(0,1).astype(np.float32).tofile(f'veri/{s}.map')
    if len(sys.argv)>1: cv2.imwrite(f'log/h_{s}.jpg',np.concatenate([(m*255).astype(np.uint8)[::3,::3] for m in M],1))
for s in ['s1','s1p','s2b','s3','s4b','s5','s6','s7']:
    c=cv2.resize(oku(f'kare/{s}.png'),(2160,3840),interpolation=cv2.INTER_CUBIC)
    if os.path.exists(f'b/{s}.png'): c=.35*c+.65*oku(f'b/{s}.png')
    (c.clip(0,1)*255+.5).astype(np.uint8).tofile(f'veri/{s}.l0'); (cv2.resize(c,(1440,2560),interpolation=cv2.INTER_AREA).clip(0,1)*255+.5).astype(np.uint8).tofile(f'veri/{s}.l1')
# ürün: gerçek fotoğraf, beyaz zemin maskelenir
u=oku('kaynak/urun1.jpg'); g=np.full((1000,1000),cv2.GC_BGD,np.uint8)
t=((1-u.min(2))>.075).astype(np.uint8); cap=Image.new('L',(1000,1000),0); ImageDraw.Draw(cap).rounded_rectangle((406,775,602,914),14,fill=1); t=np.maximum(t,np.asarray(cap))
t=cv2.morphologyEx(t,cv2.MORPH_CLOSE,np.ones((9,9))); cn,_=cv2.findContours(t,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); a=np.zeros((1000,1000),np.float32); cv2.drawContours(a,[max(cn,key=cv2.contourArea)],-1,1,-1)
a=cv2.erode(a,np.ones((3,3))); a=yumusak(a,.8); o=np.dstack([u,a])[78:922,330:672]; print('urun',o.shape); o.astype(np.float32).tofile('veri/urun.f'); Image.fromarray((o*255).astype(np.uint8),'RGBA').save('log/urun.png')
# yazılar: tam kare genişliğinde satırlar
F=B+'fonts/'
def yazi(ad,satirlar,renk,golge=.0):
    im=Image.new('RGBA',(1080,420),renk+(0,)); dr=ImageDraw.Draw(im)
    for t,f,p,y,sp in satirlar:
        ft=ImageFont.truetype(F+f+'.ttf',p); w=sum(ft.getlength(c) for c in t)+sp*(len(t)-1) if sp else ft.getlength(t); x=540-w/2
        if sp:
            for c in t: dr.text((x,y),c,font=ft,fill=renk+(255,)); x+=ft.getlength(c)+sp
        else: dr.text((x,y),t,font=ft,fill=renk+(255,),stroke_width=1,stroke_fill=renk+(255,))
    n=np.asarray(im).astype(np.float32)/255; g=yumusak(n[...,3],16)*golge; np.dstack([n,g]).astype(np.float32).tofile(f'veri/{ad}.txt')
w=(255,255,255); n=(20,46,74)
yazi('t1',[('Ya bulutlar','serif',112,30,0),('köpük olsaydı?','italic',112,150,0)],n,-.8)
yazi('t2',[('Biraz su.','serif',92,60,0),('Yumuşacık köpük.','italic',92,170,0)],w,.6)
yazi('t4',[('Yeşil çayın yaprağı,','serif',82,60,0),('kökü ve tohumu.','italic',82,164,0)],(20,62,40),-.9)
yazi('t5',[('Cildi nazikçe','serif',96,50,0),('temizler.','italic',96,164,0)],w,.6)
yazi('t6',[('Ilık suyla','serif',92,40,0),('durula.','italic',92,146,0)],n,-.8)
yazi('t7',[('Jeju Green Tea','serif',66,10,0),('Foam Cleanser','serif',66,84,0),('Az karmaşa. Daha çok özen.','italic',42,184,0)],n,-.8)
L=Image.open(B+'assets/logo_organics.png').convert('RGBA'); L=L.crop(L.getbbox()); print('logo',L.size,np.asarray(L)[...,3].mean(),np.asarray(L)[L.size[1]//2,:,:].max(0))
L.save('log/logo.png')

l=L.resize((264,234),Image.LANCZOS); c=Image.new('RGBA',(1080,420),(110,20,40,0)); c.paste(l,(408,20)); q=np.asarray(c).astype(np.float32)/255; np.dstack([q,q[...,3]*0]).astype(np.float32).tofile('veri/t8.txt')
# boyalı köpük: macenta zemin silinir
im=oku('kare/f1.png'); mg=np.minimum(im[...,0],im[...,2])-im[...,1]; a=1-np.clip((mg-.12)/.6,0,1); a=cv2.erode(a.astype(np.float32),np.ones((2,2)))
g=im[...,1]; im[...,0]=np.minimum(im[...,0],g+.05); im[...,2]=np.minimum(im[...,2],g+.10)
ys,xs=np.where(a>.5); y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max(); c=np.dstack([im,a])[y0:y1+1,x0:x1+1].astype(np.float32); c=cv2.resize(c,None,fx=1.5,fy=1.5,interpolation=cv2.INTER_CUBIC).clip(0,1)
d=cv2.resize(c[:,::-1],None,fx=1,fy=.46,interpolation=cv2.INTER_AREA)
for i,q in ((1,c),(2,d)):
    q=np.ascontiguousarray(q)
    with open(f'veri/f{i}.f','wb') as f: f.write(np.array([q.shape[1],q.shape[0]],np.float32).tobytes()); f.write(q.tobytes())
