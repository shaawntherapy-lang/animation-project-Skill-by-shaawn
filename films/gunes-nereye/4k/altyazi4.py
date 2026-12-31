import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
def yumusak(a,s): return cv2.GaussianBlur(a,(0,0),s)
F='/home/user/animation-project-skill-by-shaawn/outputs/bevira/fonts/'
L=[ # (kayma, bitiş, taban y, palet, punto, TR satırlar [(kelime,bas,son,vurgu)], EN, erken)
 (1.5,5.55,250,1,104,[[('Gün',.08,.24,0),('batınca…',.32,1.2,0)],[('güneş',1.44,1.76,1),('nereye',1.8,2.08,0),('gider?',2.12,2.57,0)]],'When the day ends, where does the sun go?',0),
 (5.6,12.0,205,1,100,[[('Belki',3.2,3.52,0),('de…',3.6,4.0,0)],[('bir',4.16,4.24,0),('limonun',4.32,4.64,1),('içine.',4.68,5.13,0)]],'Perhaps… inside a lemon.',0),
 (8.5,18.6,172,1,92,[[('Limon…',5.68,6.48,1),('Kakadu',6.72,7.12,0),('eriği…',7.24,7.76,1)],[('ve',7.92,8.0,0),('saf',8.16,8.48,0),('C',8.56,8.72,1),('vitamini.',8.84,9.32,1)]],'Lemon, Kakadu plum and pure vitamin C.',0),
 (11.0,24.3,140,1,90,[[('Cildine',9.92,10.32,0),('sür…',10.4,10.92,1)],[('hafifçe',11.12,11.52,0),('vurarak',11.6,12.0,1),('yedir.',12.04,12.56,0)]],'Smooth it on, and gently pat it in.',0),
 (11.7,28.75,105,3,68,[[('Koyu',13.03,13.2,0),('lekelerin…',13.32,14.03,0)],[('daha',14.05,14.24,0),('aydınlık',14.32,14.72,1),('görünmesine',14.76,15.28,0)],[('yardımcı',15.4,15.76,0),('olur.',15.8,16.32,0)]],'Helps dark spots look brighter.',0)]
out=[];n=0
def parca(t,f,p,isl=1):
    P=p*2; ft=ImageFont.truetype(F+f+'.ttf',P); w=(int(ft.getlength(t)/2)+120)*2; h=(int(p*1.5)+100)*2; im=Image.new('L',(w,h),0); ImageDraw.Draw(im).text((120,100+P),t,font=ft,fill=255,anchor='ls',stroke_width=isl*2,stroke_fill=255)
    a=np.asarray(im).astype(np.float32)/255; return a,yumusak(a,26)*1.5,ft.getlength(t)/2
with open('veri/kelime.bin','wb') as fo:
    for li,(k0,son,y0,pal,pt,sat,en,erken) in enumerate(L):
        y=y0+pt; ara=pt*.37
        for sr in sat:
            pr=[parca(w,'italic' if v else 'serif',pt) for w,_,_,v in sr]; W=sum(p[2] for p in pr)+ara*(len(pr)-1); cxx=540; x=cxx-W/2
            for (w,b,s,v),(a,g,wd) in zip(sr,pr):
                fo.write(np.array([a.shape[1],a.shape[0],x-60,y-pt-50,b+k0,s+k0,(erken+k0) if erken else son,pal,v,li,0,wd],np.float32).tobytes()); fo.write(np.dstack([a,g]).astype(np.float32).tobytes()); x+=wd+ara; n+=1
            y+=pt*1.12
        if not en: continue
        ep=36 if pal!=3 else 32; a,g,wd=parca(en,'jost',ep,0); b0=sat[0][0][1]+k0; s0=sat[-1][-1][2]+k0
        fo.write(np.array([a.shape[1],a.shape[0],540-wd/2-60,y-pt*1.12+68-50-ep,b0,s0,(erken+k0) if erken else son,pal,0,li,1,wd],np.float32).tobytes()); fo.write(np.dstack([a,g]).astype(np.float32).tobytes()); n+=1
print('kelime',n)
