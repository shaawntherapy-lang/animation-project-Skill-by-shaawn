# harf harf yazılan beyaz ince başlık (referans videodaki gibi) + altta küçük İngilizce; her harfin kendi zamanı var
import numpy as np
from PIL import Image,ImageDraw,ImageFont
W=1080
# ses parçaları: (kaynak baş, son, filmde başlangıç)
import json; S=json.load(open('zaman.json'))
def t(k,x): a,b,o=S[k]; return o+x-a
# satır: [(yazı, ses parçası, sesteki baş, son)], y, boy
C=[
 dict(s=[("YOZGAT, DEVECİPINAR KÖYÜ",'a',.17,2.35,74),("KADİM BİR BUĞDAY BÜYÜYOR",'a',2.75,4.4,74)],en="In a village in Yozgat, an ancient wheat grows.",son=('a',5.0),y=190),
 dict(s=[("ADI",'b',5.0,5.35,64),("AKKUNDUZ",'b',5.75,6.55,150)],en="Its name is Akkunduz.",son=('b',7.9),y=150),
 dict(s=[("BÖCEK İLACI YOK",'c',7.2,8.05,86)],en="No insecticide.",son=('c2',8.22),y=1500),
 dict(s=[("YABANİ OT İLACI YOK",'c2',8.4,9.6,86)],en="No herbicide.",son=('c3',9.80),y=1500),
 dict(s=[("HİÇBİR ZİRAİ İLAÇ YOK",'c3',10.0,11.6,86)],en="No pesticides at all.",son=('c3',12.25),y=1500),
 dict(s=[("TAŞ DEĞİRMENDE",'d',12.25,13.1,92),("KEPEĞİ AYRILMADAN ÖĞÜTÜLDÜ",'d',13.45,15.0,66)],en="Stone-ground, with all of its bran.",son=('d',16.3),y=330),
 dict(s=[("LABORATUVAR ANALİZİNİ",'e',15.6,16.85,68),("İSTEYEN HERKESE GÖNDERİYORUZ",'e',16.95,18.5,68)],en="Lab analysis sent to everyone who asks.",son=('e',19.2),y=120),
 dict(s=[("ATALIK AKKUNDUZ UNU",'f',19.65,20.8,84)],en="Heirloom Akkunduz flour",son=('f',21.5),y=165),
 dict(s=[("ŞİMDİ SİPARİŞ VEREBİLİRSİNİZ",'g',21.22,22.7,72)],en="Order now",son=('g',24.7),y=1500),
]
F=lambda b,w='300':ImageFont.truetype(f'fnt/bc{w}.ttf',b); K=2
out=[]
for c in C:
    H=sum(int(b*1.42) for *_,b in c['s'])+70; M=np.zeros((H*K,W*K),np.uint8); T=np.full((H*K,W*K),0,np.float32); y=0
    def satir(yz,b,font,ls,t0,t1,y):
        ws=[font.getlength(h) for h in yz]; tot=sum(ws)+ls*(len(yz)-1); sc=1
        assert tot<W*K*.94,(yz,tot/K); x=(W*K-tot)/2
        for i,h in enumerate(yz):
            im=Image.new('L',(W*K,int(b*1.42*K)),0); ImageDraw.Draw(im).text((x,0),h,font=font,fill=255); a=np.asarray(im); h0=min(a.shape[0],H*K-y); m=a[:h0]>0
            M[y:y+h0]=np.maximum(M[y:y+h0],a[:h0]); T[y:y+h0][m]=t0+(t1-t0)*i/max(1,len(yz)-1); x+=ws[i]+ls
    ts=[]
    for yz,k,a0,a1,b in c['s']:
        w='300' if b<140 else '300'; satir(yz,b,F(b*K,w),b*K*.13,t(k,a0)-.05,t(k,a1)-.05,y); ts+=[t(k,a0),t(k,a1)]; y+=int(b*1.42*K)
    satir(c['en'],34,F(34*K,'400'),34*K*.06,ts[0]+.35,ts[-1]+.2,y+10*K)
    m=M.reshape(H,K,W,K).mean((1,3)); tt=T.reshape(H,K,W,K).max((1,3)); out.append((ts[0]-.1,t(*c['son']),c['y'],H,m.astype(np.uint8),np.round(tt*1000).astype(np.uint16)))
with open('veri/yazi.bin','wb') as f:
    np.int32(len(out)).tofile(f)
    for a,b,y,H,m,tt in out: np.array([a,b,y,H],np.float32).tofile(f); m.tofile(f); tt.tofile(f)
for a,b,y,H,m,tt in out: print(round(a,2),round(b,2),y,H)
Image.fromarray(np.vstack([o[4] for o in out])).save('log/yazi.png')
