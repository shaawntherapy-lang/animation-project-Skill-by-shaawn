# v2: yeni kareler, kol katmanları, kelime kelime canlı altyazı
import re,os,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
src=open('hazirla.py').read(); ns={}
# --- haritalar: s1f, s5p, s6p için eski kurallar
k=src[:src.index("for s in ['s1','s1p'")]
k=k.replace("im=oku(f'kare/{s}.png'); R,G,Bl","im=oku(f'kare/{D[s]}.png'); R,G,Bl").replace("m/{s}_","m/{D[s]}_").replace("veri/{s}.map","veri/{D[s]}.map").replace("['s1','s2b','s3','s4b','s5','s6','s7']","D")
exec("D=dict(s1='s1f',s5='s5p',s6='s6p')\n"+k,ns)
oku0,yumusak=ns['oku'],ns['yumusak']
def oku(p): # büyütme henüz yoksa bicubic
    if os.path.exists(p): return oku0(p)
    print('gecici',p); q='kare/'+(p[2:] if '/k_' not in p else 'kirp/'+p[4:]); a=oku0(q); return cv2.resize(a,None,fx=20/7,fy=20/7,interpolation=cv2.INTER_CUBIC)
def yaz(c,ad):
    (c.clip(0,1)*255+.5).astype(np.uint8).tofile(f'veri/{ad}.l0');(cv2.resize(c,(1440,2560),interpolation=cv2.INTER_AREA).clip(0,1)*255+.5).astype(np.uint8).tofile(f'veri/{ad}.l1')
def buyuk(ad):
    c=cv2.resize(oku(f'kare/{ad}.png'),(2160,3840),interpolation=cv2.INTER_CUBIC); return .35*c+.65*oku(f'b/{ad}.png')
for a in ('s5p','s5pd','s6p'): yaz(buyuk(a),a)
S=20/7
t0=.35*cv2.resize(oku('kare/s1.png'),(2160,3840),interpolation=cv2.INTER_CUBIC)+.65*oku('b/s1.png')
P=[p for p in ('s1f','s1g','s1d','s1c')]
for p in P: # figür pozları: yalnız kırpılan alan yeni
    c=cv2.resize(oku(f'kare/{p}.png'),(2160,3840),interpolation=cv2.INTER_CUBIC); b=oku(f'b/k_{p}.png'); y,x=round(860*S),round(350*S); h,w=b.shape[:2]; c[y:y+h,x:x+w]=.35*c[y:y+h,x:x+w]+.65*b; yaz(c,p)
    m=np.clip((cv2.imread(f'm/{p}_kisi.png',0)/255.-.3)/.45,0,1); m=yumusak(m,.7); cv2.resize(m.astype(np.float32),(540,960),interpolation=cv2.INTER_AREA).tofile(f'veri/{p}.kisi')
def kat(kol,kirp,x,y,w,h,ad):
    a=cv2.imread(f'kare/{kol}.png',-1)[y:y+h,x:x+w]; b=oku(f'b/k_{kirp}.png'); H,W=b.shape[:2]; c=.35*cv2.resize(a[...,2::-1].astype(np.float32)/255,(W,H),interpolation=cv2.INTER_CUBIC)+.65*b
    al=cv2.resize(a[...,3].astype(np.float32)/255,(W,H),interpolation=cv2.INTER_CUBIC).clip(0,1); al=np.clip((yumusak(al,1.5)-.45)/.4,0,1)
    o=np.dstack([c,al]).astype(np.float32)
    with open(f'veri/{ad}.kat','wb') as f: f.write(np.array([W,H,x,y],np.float32).tobytes()); f.write(o.tobytes())
kat('kol5','kol5',90,724,380,620,'kol5')
for q,s in (('kol60','s6'),('kol6a','s6a'),('kol6b','s6b')): kat(q,s,240,740,260,260,q)
# --- altyazı: her kelime ayrı parça; zamanlar ses dosyasından
F='/home/user/animation-project-skill-by-shaawn/outputs/bevira/fonts/'
L=[ # (kayma, bitiş, taban y, palet, punto, TR satırlar [(kelime,bas,son,vurgu)], EN)
 (.84,6.6,470,0,92,[[('Bazen',.16,.64,0),('gökyüzüne',.88,1.36,0)],[('bakıp',1.44,1.68,0),('düşünüyorum…',1.76,2.5,0)]],'Sometimes I look up at the sky and wonder…',3.02),
 (.84,6.75,470,0,112,[[('Ya',3.2,3.28,0),('bulutlar',3.36,4.08,1)],[('köpük',4.24,4.48,1),('olsaydı?',4.56,5.14,0)]],'what if the clouds were foam?',0),
 (2.02,9.98,205,1,104,[[('Biraz',6.88,7.2,0),('su…',7.28,7.8,1)]],'A little water…',0),
 (2.02,13.1,205,1,92,[[('Ve',8.08,8.16,0),('avucunda',8.24,9.08,0)],[('yumuşacık',9.28,9.84,1),('bir',9.92,10,0),('bulut.',10.08,10.52,1)]],'and in your palms, the softest cloud.',0),
 (5.38,21.75,200,2,90,[[('İçinde,',11.92,12.68,0),('yeşil',12.88,13.12,1),('çayın',13.2,13.52,1)],[('yaprağı…',13.56,14.4,0),('kökü…',14.64,15.3,0)],[('ve',15.49,15.52,0),('tohumu.',15.68,16.33,0)]],'Inside: green tea leaf, root and seed.',0),
 (5.54,25.75,205,1,104,[[('Cildini',17.36,17.76,0),('nazikçe',17.84,18.32,1)],[('temizler.',18.4,19.06,0)]],'It gently cleanses your skin.',0),
 (6.06,29.5,470,0,96,[[('Sonra',20.24,20.88,0),('ılık',20.96,21.2,1),('suyla,',21.28,22.04,1)],[('usulca',22.08,22.56,1),('durula.',22.64,23.2,0)]],'Then rinse softly with warm water.',0),
 (7.34,99,742,3,56,[[('Az',24.16,24.32,0),('karmaşa…',24.4,25.2,0),('Daha',25.44,25.6,1),('çok',25.68,25.84,1),('özen.',25.92,26.48,1)]],'Less fuss. More care.',0)]
out=[];n=0
def parca(t,f,p,isl=1):
    ft=ImageFont.truetype(F+f+'.ttf',p); w=int(ft.getlength(t))+120; h=int(p*1.5)+100; im=Image.new('L',(w,h),0); ImageDraw.Draw(im).text((60,50+p),t,font=ft,fill=255,anchor='ls',stroke_width=isl,stroke_fill=255)
    a=np.asarray(im).astype(np.float32)/255; return a,yumusak(a,13)*1.5,ft.getlength(t)
with open('veri/kelime.bin','wb') as fo:
    for li,(k0,son,y0,pal,pt,sat,en,erken) in enumerate(L):
        y=y0+pt; ara=pt*.37
        for sr in sat:
            pr=[parca(w,'italic' if v else 'serif',pt) for w,_,_,v in sr]; W=sum(p[2] for p in pr)+ara*(len(pr)-1); cxx=395 if li==5 else 540; x=cxx-W/2
            for (w,b,s,v),(a,g,wd) in zip(sr,pr):
                fo.write(np.array([a.shape[1],a.shape[0],x-60,y-pt-50,b+k0,s+k0,(erken+k0) if erken else son,pal,v,li,0,wd],np.float32).tobytes()); fo.write(np.dstack([a,g]).astype(np.float32).tobytes()); x+=wd+ara; n+=1
            y+=pt*1.12
        ep=36 if pal!=3 else 32; a,g,wd=parca(en,'jost',ep,0); b0=sat[0][0][1]+k0; s0=sat[-1][-1][2]+k0
        fo.write(np.array([a.shape[1],a.shape[0],(395 if li==5 else 540)-wd/2-60,y-pt*1.12+68-50-ep,b0,s0,(erken+k0) if erken else son,pal,0,li,1,wd],np.float32).tobytes()); fo.write(np.dstack([a,g]).astype(np.float32).tobytes()); n+=1
print('kelime',n)
# ürün adı (slogan artık canlı altyazıda)
s=src[src.index("# yazılar"):src.index("yazi('t1'")]; exec(s,dict(ns,Image=Image),ns) if False else None
g=dict(ns); exec("F='"+F+"'\n"+s.replace("F=B+'fonts/'",""),g); g['yazi']('t7',[('Jeju Green Tea','serif',66,10,0),('Foam Cleanser','serif',66,84,0)],(20,46,74),-.8)
