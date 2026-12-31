# v2: yeni kareler, kol katmanları, kelime kelime canlı altyazı
import re,os,sys,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
src=open('hazirla.py').read(); ns={}
# --- haritalar: s1f, s5p, s6p için eski kurallar
k=src[:src.index("for s in ['s1','s1p'")]
k=k.replace("im=oku(f'kare/{s}.png'); R,G,Bl","im=oku(f'kare/{D[s]}.png'); R,G,Bl").replace("m/{s}_","m/{D[s]}_").replace("veri/{s}.map","veri/{D[s]}.map").replace("['s1','s2b','s3','s4b','s5','s6','s7']","D")
k=k.replace("((X<.42)&(Y>.62)&(k>.05))*1.*(lum<.62)","((X<.42)&(Y>.62)&(k>.05)&(R>Bl+.02))*1.*(lum<.62)")
k=k.replace("    if s=='s5':","    if s=='s2b': wind=wind*(1-k)\n    if s=='s5':",1)
exec("D=dict(s1='s1f',s2b='s2b',s5='s5p',s6='s6p')\n"+k,ns)
oku0,yumusak=ns['oku'],ns['yumusak']
def oku(p): # büyütme henüz yoksa bicubic
    if os.path.exists(p): return oku0(p)
    print('gecici',p); q='kare/'+(p[2:] if '/k_' not in p else 'kirp/'+p[4:]); a=oku0(q); return cv2.resize(a,None,fx=20/7,fy=20/7,interpolation=cv2.INTER_CUBIC)
def yaz(c,ad):
    (c.clip(0,1)*255+.5).astype(np.uint8).tofile(f'veri/{ad}.l0');(cv2.resize(c,(1440,2560),interpolation=cv2.INTER_AREA).clip(0,1)*255+.5).astype(np.uint8).tofile(f'veri/{ad}.l1')
def buyuk(ad):
    c=cv2.resize(oku(f'kare/{ad}.png'),(2160,3840),interpolation=cv2.INTER_CUBIC); return .35*c+.65*oku(f'b/{ad}.png')
if 'harita' in sys.argv: sys.exit()
for a in ('s2b','s5p','s5pd','s6p'): yaz(buyuk(a),a)
S=20/7
P=[p for p in ('s1f','s1g','s1d','s1c')]
for p in P: # figür pozları: yalnız kırpılan alan yeni
    c=cv2.resize(oku(f'kare/{p}.png'),(2160,3840),interpolation=cv2.INTER_CUBIC); b=oku(f'b/k_{p}.png'); y,x=round(860*S),round(350*S); h,w=b.shape[:2]; c[y:y+h,x:x+w]=.35*c[y:y+h,x:x+w]+.65*b; yaz(c,p)
    m=np.clip((cv2.imread(f'm/{p}_kisi.png',0)/255.-.3)/.45,0,1); m=yumusak(m,.7); cv2.resize(m.astype(np.float32),(540,960),interpolation=cv2.INTER_AREA).tofile(f'veri/{p}.kisi')
def kat(kol,kirp,x,y,w,h,ad):
    a=cv2.imread(f'kare/{kol}.png',-1)[y:y+h,x:x+w]; b=oku(f'b/k_{kirp}.png'); H,W=b.shape[:2]; c=.35*cv2.resize(a[...,2::-1].astype(np.float32)/255,(W,H),interpolation=cv2.INTER_CUBIC)+.65*b
    al=cv2.resize(a[...,3].astype(np.float32)/255,(W,H),interpolation=cv2.INTER_CUBIC).clip(0,1); al=np.clip((yumusak(al,1.5)-.45)/.4,0,1)
    from kontur import otur; al=otur(c,al,**(dict(esik=.27,dis=3.9,yum=1.5) if ad=='kol5' else dict(ic=1.3,dis=2.9,yum=.6)))
    o=np.dstack([c,al]).astype(np.float32)
    with open(f'veri/{ad}.kat','wb') as f: f.write(np.array([W,H,x,y],np.float32).tobytes()); f.write(o.tobytes())
kat('kol5','kol5',90,724,380,620,'kol5')
for q,s in (('kol60','s6'),('kol6a','s6a'),('kol6b','s6b')): kat(q,s,240,740,260,260,q)
