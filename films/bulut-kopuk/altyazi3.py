import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
def yumusak(a,s): return cv2.GaussianBlur(a,(0,0),s)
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
 (30.7,99,742,3,60,[[('Reveal',.24,.72,0),('Your',.8,.88,0),('Nature,',.96,1.49,0),('Glow',2.12,3.03,1)]],'',0)]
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
        if not en: continue
        ep=36 if pal!=3 else 32; a,g,wd=parca(en,'jost',ep,0); b0=sat[0][0][1]+k0; s0=sat[-1][-1][2]+k0
        fo.write(np.array([a.shape[1],a.shape[0],(395 if li==5 else 540)-wd/2-60,y-pt*1.12+68-50-ep,b0,s0,(erken+k0) if erken else son,pal,0,li,1,wd],np.float32).tobytes()); fo.write(np.dstack([a,g]).astype(np.float32).tobytes()); n+=1
print('kelime',n)
