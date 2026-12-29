# kurgu.py [kareler: "10,400,..." -> deneme PNG]  yoksa tüm video: k.mp4 (sessiz)
import sys,json,subprocess as sp,numpy as np,cv2,re,glob,math
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920; WY=236; F='/home/user/animation-project-skill-by-shaawn/outputs/bevira/fonts/'
AD=['Gül','Altın tel ve gül ağacı','Dağ ve çay tarlası','Şişe ve etiket','Dokuz ürün, tek halka','Malzeme ve doku','Kamera ve ışık','Animasyon','Render']
KREM=(243,232,208); ALTIN=(226,178,84)
import yavas as Y
HOOK=Y.HOOK; B=Y.B()
N=[len(b) for b in B]; REC=sum(N); SON=Y.SON; TOP=HOOK+REC
def font(n,s,w=None):
    f=ImageFont.truetype(F+n,s)
    if w:
        try: f.set_variation_by_axes([w])
        except Exception: pass
    return f
j=lambda s,w=500: font('jost.ttf',s,w)
def yaz(im,xy,t,f,c,an='la',a=1.):
    ImageDraw.Draw(im).text(xy,t,font=f,fill=c+(int(255*a),),anchor=an)
def ust(base,ov,x=0,y=0,a=1.):
    """RGBA kaplamayı RGB kareye bindir"""
    h,w=ov.shape[:2]; x0,y0=max(x,0),max(y,0); x1,y1=min(x+w,base.shape[1]),min(y+h,base.shape[0])
    if x1<=x0 or y1<=y0: return
    o=ov[y0-y:y1-y,x0-x:x1-x].astype(np.float32); al=o[...,3:]/255*a; r=base[y0:y1,x0:x1]; r[:]=(r*(1-al)+o[...,:3]*al+.5).astype(np.uint8)
def imlec():
    s=8; im=Image.new('RGBA',(40*s,56*s)); d=ImageDraw.Draw(im); p=[(4,4),(4,40),(12.5,32),(18.5,46),(25,43),(19,29.5),(30.5,29.5)]; p=[(a*s,b*s) for a,b in p]
    g=Image.new('RGBA',im.size); ImageDraw.Draw(g).polygon([(a+2*s,b+3*s) for a,b in p],fill=(0,0,0,130)); g=np.array(g); g=cv2.GaussianBlur(g,(0,0),2*s); im=Image.fromarray(g); d=ImageDraw.Draw(im)
    d.line(p+p[:2],fill=(20,20,20,255),width=4*s,joint='curve'); d.polygon(p,fill=(255,255,255,255)); return np.array(im.resize((60,84),Image.LANCZOS))
CUR=imlec()
def tuslar(l):
    m=re.match(r'^(Shift A)(.+)$',l); 
    if m: return ['Shift','A'],m[2]
    if l in('Clay Strips','Draw Sharp','Grid','Subdivide','Extrude'): return [],l
    if 'Proportional' in l: return ['O'],'Proportional'
    m=re.match(r'^(R Y|S|R)\s?([\d.]+)$',l)
    if m: return m[1].split(),m[2]
    return ([l] if l.startswith('Numpad') else l.split()),''
KC={}
def kart(l):
    if l in KC: return KC[l]
    k,t=tuslar(l); f=j(40,600); g=j(40,500); im=Image.new('RGBA',(900,110)); d=ImageDraw.Draw(im); x=4
    for a in k:
        w=max(74,int(f.getlength(a))+40); d.rounded_rectangle((x,12,x+w,90),15,fill=(12,11,10,255)); d.rounded_rectangle((x,8,x+w,80),15,fill=(46,43,39,255),outline=(118,108,92,255),width=2); d.text((x+w/2,43),a,font=f,fill=KREM+(255,),anchor='mm'); x+=w+12
    if t: w=int(g.getlength(t))+44; d.rounded_rectangle((x,8,x+w,84),38,fill=ALTIN+(255,)); d.text((x+w/2,45),t,font=g,fill=(34,24,10,255),anchor='mm'); x+=w
    KC[l]=np.array(im.crop((0,0,int(x)+6,110))); return KC[l]
def zemin():
    a=cv2.imread('r/000.png')[...,::-1]; a=cv2.resize(cv2.GaussianBlur(a,(0,0),26),(W,H)).astype(np.float32); return (a*.20+np.array([14,11,8])*.75).clip(0,255).astype(np.uint8)
Z=zemin(); UC={}
def bant(i):
    if i in UC: return UC[i]
    im=Image.new('RGBA',(W,H)); yaz(im,(56,112),'KAMERA ARKASI  ·  BLENDER 3D',j(27,500),ALTIN); yaz(im,(54,143),AD[i],font('serif.ttf',68,600),KREM); yaz(im,(W-56,192),f'{i+1}/9',j(34,400),KREM,'ra',.75)
    yaz(im,(W-56,1716),'9× hızlı',j(34,500),ALTIN,'ra'); UC[i]=np.array(im); return UC[i]
def alt(im,k):
    s=min(340,k*340//(TOP-30)); o=Image.new('RGBA',(620,64)); yaz(o,(0,2),f'{s//60:02d}:{s%60:02d}',j(46,600),KREM); yaz(o,(138,12),'/ 05:40',j(34,400),KREM,a=.6); ust(im,np.array(o),56,1706)
    cv2.rectangle(im,(56,1784),(W-56,1790),(70,62,50),-1); x=56+int((W-112)*k/TOP); cv2.rectangle(im,(56,1784),(x,1790),ALTIN,-1); cv2.circle(im,(x,1787),10,ALTIN,-1,cv2.LINE_AA)
    q=HOOK
    for n in N[:-1]: q+=n; xx=56+int((W-112)*q/TOP); cv2.line(im,(xx,1780),(xx,1794),(20,16,10),3)
ease=lambda t:t*t*(3-2*t)
class Oku:
    def __init__(s,i,ss=0): s.n=-1; s.i=i; s.f=None; s.p=sp.Popen(['ffmpeg','-v','error','-i',f'f/b{i+1}/v.mkv','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE,bufsize=1080*1440*3*2)
    def __call__(s,q):
        while s.n<B[s.i][q][5]: s.f=s.p.stdout.read(1080*1440*3); s.n+=1
        return np.frombuffer(s.f,np.uint8).reshape(1440,1080,3).copy()
KL=set(json.load(open('klik.json'))) if glob.glob('klik.json') else set(); BAS=[HOOK+sum(N[:i]) for i in range(9)]
def pencere(w,i,q):
    """imleç, iz, tıklama halkası, tuşlar"""
    L=B[i]; x,y,b=L[q][:3]; y=1440-y
    for t in range(9,0,-1):
        if q-t>=0:
            a=L[q-t]; c=L[q-t+1]; ov=w.copy(); cv2.line(ov,(int(a[0]),int(1440-a[1])),(int(c[0]),int(1440-c[1])),(255,214,130),max(2,10-t),cv2.LINE_AA); cv2.addWeighted(ov,.42*(1-t/10),w,1-.42*(1-t/10),0,w)
    if any(BAS[i]+q-t in KL for t in(0,1)): cv2.circle(w,(int(x),int(y)),30,(255,190,80),5,cv2.LINE_AA)
    for t in range(1,17):
        if q-t>=0 and BAS[i]+q-t in KL: ov=w.copy(); cv2.circle(ov,(int(L[q-t][0]),int(1440-L[q-t][1])),24+t*4,(255,200,100),4,cv2.LINE_AA); a=.8*(1-t/17); cv2.addWeighted(ov,a,w,1-a,0,w)
    ust(w,CUR,int(x)-6,int(y)-6)
    for t in range(0,26):
        if q-t<0: break
        if L[q-t][3]:
            l=L[q-t][3]; o=kart(l); a=1-max(0,t-14)/12; ust(w,o,int(400-o.shape[1]/2),1190,a); break
    return w
def son_kareler():
    G=sorted(glob.glob('son/*.png')) or sorted(glob.glob('r/*.png')); return G
GR=np.zeros((H,W,4),np.uint8); GR[...,:3]=(26,18,10); GR[:760,:,3]=(150*(1-np.linspace(0,1,760))**1.3)[:,None]; GR2=GR.copy(); GR2[...,3]=0; GR2[1500:,:,3]=(205*np.linspace(0,1,420)**.8)[:,None]
def yazili(im,sat,a):
    ust(im,GR,0,0,a)
    o=Image.new('RGBA',(W,H)); 
    for t,f,c,y in sat: 
        g=Image.new('RGBA',(W,H)); yaz(g,(W/2,y),t,f,(20,14,8),'ma'); g=np.array(g); g[...,3]=np.clip(cv2.GaussianBlur(g[...,3],(0,0),12)*1.2,0,190).astype(np.uint8); o=Image.alpha_composite(o,Image.fromarray(g)); yaz(o,(W/2,y),t,f,c,'ma')
    ust(im,np.array(o),0,0,a)
HY=[('Bu sahne',font('serif.ttf',112,700),KREM,250),('nasıl yapıldı?',font('serif.ttf',112,700),KREM,360)]
SY=[('BLENDER  ·  CYCLES RENDER',j(32,500),KREM,236),('Doğanın Senfonisi',font('serif.ttf',78,700),KREM,286)]
FY=[('Doğanın Senfonisi',font('serif.ttf',74,700),KREM,1672),('Bevira marka filmi',j(34,400),KREM,1768)]
BP=(417,659,938,1342); FP=(372,722,773,1336)   # un paketi: Blender karesinde, gerçek filmde (x0,x1,y0,y1)
def film(f,yazisiz=True):
    p=f'/home/user/senfoni/kf{"_yazisiz" if yazisiz and f<=1264 else ""}/{f}.png'; return cv2.imread(p)[...,::-1]
def es(im,P,Q):
    """P kutusunu Q kutusuna oturt (tek ölçek)"""
    z=(Q[1]-Q[0])/(P[1]-P[0]); return cv2.warpAffine(im,np.float32([[z,0,(Q[0]+Q[1])/2-z*(P[0]+P[1])/2],[0,z,Q[3]-z*P[3]]]),(W,H),flags=cv2.INTER_CUBIC if z>1 else cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT_101)
YY,XX=np.mgrid[0:H,0:W].astype(np.float32); UZ=np.hypot((XX-545)/1.25,(YY-1390)); UZ/=UZ.max()
rng=np.random.default_rng(3); GU=cv2.resize(rng.normal(size=(24,14)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*.018
def donus(q,bl):
    """Blender karesi -> gerçek film: paket paketin üstünde büyür, gerçek görüntü altın halkadan dışarı yayılır"""
    t=ease(min(1,max(0,(q-32)/(Y.GEC-32)))); u=ease(min(1,max(0,(q-10)/38))); Q=[a*(1-u)+b*u for a,b in zip(BP,FP)]
    a=es(bl,BP,Q); b=es(film(Y.FILM0+q),FP,Q); r=t*1.32-.14; m=np.clip((r-(UZ+GU))/.20+.5,0,1); m=(m*m*(3-2*m))[...,None]; o=a*(1-m)+b*m
    k=np.exp(-((UZ+GU-r)/.045)**2)[...,None]*np.sin(np.pi*min(1,max(0,t)))*.75; return np.clip(o+k*np.array([255,205,120],np.float32)*(.35+o/255*.65),0,255).astype(np.uint8)
def uret(istek=None):
    k=0; ist=lambda k: istek is None or k in istek; hk=None
    for q in range(HOOK):
        im=None
        if ist(k) or (q==HOOK-1): im=film(1180+q); z=1.05-.05*ease(q/HOOK); im=cv2.warpAffine(im,cv2.getRotationMatrix2D((W/2,H*.6),0,z),(W,H),flags=cv2.INTER_CUBIC); yazili(im,HY,min(1,(HOOK-1-q)/9,(q+3)/9)); hk=im
        yield k,im; k+=1
    for i in range(9):
        o=Oku(i)
        for q in range(N[i]):
            if not ist(k) and not(i==8 and q==N[8]-1): yield k,None; k+=1; continue
            ham=o(q); w=pencere(ham.copy(),i,q); im=Z.copy(); im[WY:WY+1440]=w; ust(im,bant(i)); alt(im,k)
            if i==0 and q<14: a=ease((q+1)/15); s=1+.25*a; h2=cv2.warpAffine(hk,cv2.getRotationMatrix2D((W/2,H*.55),0,s),(W,H)); im=cv2.addWeighted(im,a,h2,1-a,0)
            elif i and q<7: a=.26*(1-q/7); im=cv2.addWeighted(im,1-a,np.full_like(im,(255,226,170)),a,0)
            if i==8 and q==N[8]-1: tem=Z.copy(); tem[WY:WY+1440]=ham; ust(tem,bant(i)); alt(tem,k); sw=im
            yield k,im; k+=1
    x0,y0,x1,y1=K9; D=[cv2.imread(f'son/{n+1:04d}.png')[...,::-1] for n in range(0,Y.GEC)] ; G1=34
    for q in range(SON):
        if not ist(k): yield k,None; k+=1; continue
        if q<Y.GEC:
            im=donus(q,D[q])
            if q<G1:
                t=ease(q/(G1-1)); s=1-t; X0,Y0,X1,Y1=[int(round(v)) for v in (x0*s,(y0+WY)*s,x1*s+W*t,(y1+WY)*s+H*t)]
                a=min(1,q/8); bg=cv2.addWeighted(tem,a,sw,1-a,0); g=cv2.resize(im,(X1-X0,Y1-Y0),interpolation=cv2.INTER_AREA); bg=(bg*(1-.8*t)).astype(np.uint8); d=bg[Y0:Y1,X0:X1]; bg[Y0:Y1,X0:X1]=cv2.addWeighted(g,a,d,1-a,0); im=bg
        else: im=film(Y.FILM0+q)
        a=ease(min(1,max(0,(q-Y.GEC-10)/40)))
        if a>0: yazi_alt(im,a)
        yield k,im; k+=1
def yazi_alt(im,a):
    ust(im,GR2,0,0,a*.8); o=Image.new('RGBA',(W,H))
    for t,f,c,y in FY: yaz(o,(W/2,y),t,f,c,'ma')
    ust(im,np.array(o),0,0,a)
K9=(215,163,864,1316)
if __name__=='__main__':
    if len(sys.argv)>1:
        S=set(map(int,sys.argv[1].split(','))); 
        for k,im in uret(S):
            if im is not None and k in S: cv2.imwrite(f'log/t{k:04d}.jpg',im[...,::-1])
    else:
        p=sp.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 60 -i - -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -preset medium -crf 15 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 k.mp4'.split(),stdin=sp.PIPE)
        for k,im in uret(): p.stdin.write(im.tobytes())
        p.stdin.close(); p.wait(); print('BİTTİ',k+1)
