# Yağmur atlası: 5x8 hücre (360 px). İlk 4 satır gül yaprağı (site/g/yaprak.webp, ilk sürüm), kalan 4 satır her ürünün kendi yağmuru.
import os,sys,numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageEnhance
S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','site','g'); C=360
g=Image.open(S+'/yaprak.webp').convert('RGBA').crop((0,0,1800,1440)); A=Image.new('RGBA',(1800,2880)); A.paste(g,(0,0))
m=lambda n:Image.open(f'{S}/m/{n}.webp').convert('RGBA')
def koy(i,im,b=318):
    im=im.crop(im.getchannel('A').point(lambda v:255*(v>12)).getbbox()); k=b/max(im.size); im=im.resize((max(1,round(im.width*k)),max(1,round(im.height*k))),Image.LANCZOS); A.paste(im,(i%5*C+(C-im.width)//2,i//5*C+(C-im.height)//2))
def parla(im,p,r): return ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(p)).enhance(r)
yc=m('cay2').rotate(-42,expand=True,resample=Image.BICUBIC)            # tek çay yaprağı, dik
koy(20,yc); koy(21,parla(yc.transpose(Image.FLIP_LEFT_RIGHT),1.18,1.1)); koy(22,parla(yc.resize((int(yc.width*.72),yc.height)),1.32,.95)); koy(23,m('cay3'))
c=m('centella'); koy(24,c); koy(25,parla(c.transpose(Image.FLIP_LEFT_RIGHT),1.15,1)); koy(26,m('papatya'))
koy(27,m('limon')); koy(28,m('basak2'))
# buğday tanesi
n=C*2; y,x=np.mgrid[0:n,0:n].astype(float)/n*2-1; u=x/.42; v=y/.84; r=np.sqrt(u*u+np.abs(v)**2.3); nz=np.sqrt(np.clip(1-r*r,0,1)); isik=np.clip(.45+.62*(nz*.75-u*.42-v*.25),0,1.15); yar=np.exp(-((u+.06+.05*v)/.075)**2)*(1-v*v*.8).clip(0); lif=.03*np.sin(u*55+v*3)
t=np.stack([v_*(isik*(1-.42*yar)+lif) for v_ in (246,196,112)]+[255*np.clip((1-r)*40,0,1)],-1).clip(0,255).astype(np.uint8); koy(29,Image.fromarray(t,'RGBA'),250)
koy(30,m('damla')); koy(31,m('damla2')); koy(32,m('kabarcik')); koy(37,m('yagdamla')); koy(38,m('aloe2'))
# kar tanesi
k=Image.new('L',(n,n)); d=ImageDraw.Draw(k); o=n/2
for a in range(6):
    w=a*np.pi/3; q=lambda l,e=0:(o+np.cos(w+e)*l,o+np.sin(w+e)*l); d.line([q(0),q(300)],fill=255,width=13)
    for l,z in((95,62),(170,88),(240,56)):
        for s in(1,-1):
            p=q(l); d.line([p,(p[0]+np.cos(w+s*np.pi/3)*z,p[1]+np.sin(w+s*np.pi/3)*z)],fill=255,width=11)
k=np.maximum(np.array(k.filter(ImageFilter.GaussianBlur(1.5)),float),np.array(k.filter(ImageFilter.GaussianBlur(14)),float)*.55); koy(33,Image.fromarray(np.dstack([np.full((n,n,3),255,np.uint8),k.astype(np.uint8)]),'RGBA'),330)
y,x=np.mgrid[0:C,0:C].astype(float)/C*2-1; r=np.hypot(x,y); B=lambda i,rgb,a:A.paste(Image.fromarray(np.dstack([np.broadcast_to(rgb,(C,C,3)) if np.ndim(rgb)<3 else rgb,a*255]).clip(0,255).astype(np.uint8),'RGBA'),(i%5*C,i//5*C))
B(34,(255,255,255),np.clip(1-r/.8,0,1)**1.1)
# ışık: yumuşak küre ve parlak başlı huzme
sar=np.array([255,206,92.]); bey=np.array([255,250,226.]); q=np.exp(-(r/.16)**2)[...,None]; B(35,sar*(1-q)+bey*q,np.clip(np.exp(-(r/.40)**2)*.55+q[...,0]-.012,0,1)*np.clip((1-r)*6,0,1))
bas=.72; kuy=np.clip((y+.95)/(bas+.95),0,1)*(y<bas); en=.012+.05*kuy; h=kuy**2.0*np.exp(-(x/en)**2); hr=np.hypot(x,(y-bas+.06)); k2=np.exp(-(hr/.075)**2); al=np.clip(h*.95+k2+np.exp(-(hr/.2)**2)*.35-.01,0,1)*np.clip((1-np.abs(y))*12,0,1); q=np.clip(k2+h*.5*kuy,0,1)[...,None]; B(36,sar*(1-q)+bey*q,al)
A.save(S+'/yaprak.webp',quality=86,method=6,alpha_quality=90); print(os.path.getsize(S+'/yaprak.webp'))
Z=Image.new('RGB',(1800,1440),(214,140,60)); Z.paste(A.crop((0,1440,1800,2880)),(0,0),A.crop((0,1440,1800,2880))); Z.resize((1000,800)).save('/home/user/web/t/atlas.png') if os.path.isdir('/home/user/web/t') else 0
# alttaki küçük ürün fotoğrafları
os.makedirs(S+'/k',exist_ok=True)
import glob
for f in glob.glob(S+'/u/*.webp'):
    i=Image.open(f).convert('RGBA'); i.thumbnail((220,220),Image.LANCZOS); i.save(S+'/k/'+os.path.basename(f),quality=88,method=6)
