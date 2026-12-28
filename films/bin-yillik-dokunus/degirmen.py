# etiketteki değirmen (et) ve onun gerçek fotoğrafı (k2): ortak 1024 birimlik uzay, 2 kat çözünürlük
import numpy as np,os,sys
from PIL import Image,ImageDraw
from scipy import ndimage as nd
from cark import lin,matris,pr,G
S=2; N=1024*S; K=1024/600
def ac(p): return Image.open(p).convert('RGB')
def res(b,k): return ac(b) if os.path.exists(b) else ac(k)
def kaydet(ad,a): # u8 sRGB renk / doğrusal maske
    a=np.asarray(a); a=a[...,None] if a.ndim==2 else a
    with open('veri/'+ad,'wb') as f: np.array([a.shape[1],a.shape[0],a.shape[2]],np.int32).tofile(f); (a.clip(0,1)*255+.5).astype(np.uint8).tofile(f)
def poly(P,y=1.5):
    im=Image.new('L',(N,N)); ImageDraw.Draw(im).polygon([(a*S,b*S) for a,b in P],fill=255); return nd.gaussian_filter(np.asarray(im,np.float32)/255,y*S)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
SA=[139.8,176.5,211.5,244.7,275.7,306.3,334.4]; DA=SA+[334.4+33.08*i for i in range(1,6)]; SG=[0,1,2,3,4,5,1,2,3,4,5,1]
YY,XX=(np.mgrid[0:N,0:N]+.5)/S
def yap(ad):
    if ad=='k2':
        A=res('b/k2.png','kare/k2.png').resize((N,N),Image.LANCZOS); C=res('b/k2c.png','kare/k2c.png').resize((N,N),Image.LANCZOS); M=np.load('veri/cark_k2.npy'); kay=(-47,2,.97)
        on=[(a/3+280,b/3+235) for a,b in[(-300,960),(0,990),(60,975),(130,1015),(230,1045),(330,1068),(400,1088),(500,1090),(580,1128),(650,1190),(695,1265)]]+[(515,700),(0,760)]
        su=[(505,455),(545,451),(590,460),(640,480),(690,518),(722,580),(748,655),(745,672),(640,682),(545,676),(534,650),(528,600),(520,540),(510,482)]
        ne=[(560,680),(700,668),(850,665),(1024,695),(1024,765),(940,755),(830,788),(745,850),(750,890),(900,905),(940,940),(915,1024),(0,1024),(0,912),(82,872),(185,832),(345,772),(430,738),(530,712)]
    else:
        A=Image.new('RGB',(N,N)); e=res('b/etiket.png','kaynak/etiket.png').resize((N,round(560*K*S)),Image.LANCZOS); A.paste(e,(0,34*S)); C=res('b/k1.png','kare/k1.png').resize((N,N),Image.LANCZOS)
        M=np.diag([1,1,1.]); M[0,0]=M[1,1]=K; M[1,2]=34; M=M@np.load('veri/cark_et.npy'); kay=(-27*K,1,.97)
        d=lambda P:[((a*.1875+170)*K,(b*.1875+130)*K+34) for a,b in P]
        on=d([(-300,930),(0,968),(100,1000),(200,1008),(300,1028),(400,1042),(500,1050),(560,1083),(620,1150),(655,1210)])+[(505,690),(0,760)]
        su=[(492,455),(540,452),(590,462),(630,480),(670,520),(695,560),(712,600),(700,625),(620,650),(560,655),(530,640),(520,600),(512,540),(500,485)]
        ne=[(560,640),(700,628),(722,640),(640,700),(560,745),(430,800),(400,830),(120,850),(60,870),(20,850),(90,800),(200,770),(420,730),(540,690)]
    A=np.asarray(A,np.float32)/255; C=np.asarray(C,np.float32)/255
    I=np.linalg.inv(M); q=np.einsum('ij,jyx->iyx',I,np.stack([XX,YY,np.ones_like(XX)])); r=np.hypot(q[0]/q[2],q[1]/q[2])
    q=np.einsum('ij,jyx->iyx',I,np.stack([(XX-kay[0]-506*(1-kay[2]))/kay[2],(YY-kay[1]-457*(1-kay[2]))/kay[2],np.ones_like(XX)])); r2=np.hypot(q[0]/q[2],q[1]/q[2])
    cark=np.maximum(ss(1.03,1.012,r),ss(1.03,1.012,r2)); ara=((np.abs(YY-457)<195)&(XX>300)&(XX<506)&(r2>.9)); cark=np.maximum(cark,nd.gaussian_filter((nd.binary_closing(cark>.5,iterations=30)).astype(np.float32),2))
    onm=poly(on,1.2); w=poly(su,3); lA=A@np.array([.3,.55,.15],np.float32); doy=A.max(2)-A.min(2)
    wa=w*ss(.16,.42,lA)*ss(.42,.22,doy) if ad=='k2' else w*ss(.22,.5,lA)*ss(.50,.28,doy)
    wa=np.maximum(wa,w*ss(3,0,np.abs(YY-460)+np.maximum(0,XX-560)*.3)*0)
    R=np.maximum(cark*(1-onm),poly(su,3)); P=A*(1-R[...,None])+C*R[...,None]
    g=ss(.0,.06,A[...,1]-A[...,0]*(1.0 if ad=='k2' else .92))*ss(.10,.2,A[...,1])*ss(.06,.16,A[...,1]-A[...,2]); 
    if ad=='et': g*=1-ss(330,300,XX)*ss(320,340,YY); g*=ss(120,140,YY)
    g=nd.gaussian_filter(nd.maximum_filter(g[::4,::4],5),2.5).repeat(4,0).repeat(4,1)*(1-cark)
    kaydet(ad+'.p',np.dstack([P,poly(ne,4)])); kaydet(ad+'.a',np.dstack([A,g])); kaydet(ad+'.m',np.dstack([cark*(1-onm),onm,wa]))
    # tam çark dokusu
    T=1100; t=np.linspace(-1.05,1.05,T); x,y=np.meshgrid(t,t); rr=np.hypot(x,y); th=np.degrees(np.arctan2(y,x)); th=np.where(th<DA[0],th+360,th)
    sth=np.zeros_like(th); dist=np.full_like(th,99.); De=DA+[DA[0]+360]
    for i in range(12):
        m=(th>=De[i])&(th<=De[i+1]); f=(th-De[i])/(De[i+1]-De[i]); s0,s1=SA[SG[i]],SA[SG[i]+1]
        # kollara yakın yerde açı farkı korunur (kol eğrilmesin)
        a=th-De[i]; b=De[i+1]-th; k=ss(6,14,np.minimum(a,b)); sa=np.where(a<b,s0+a,s1-b); mid=s0+f*(s1-s0); sth[m]=(sa*(1-k)+mid*k)[m]; dist[m]=np.minimum(a,b)[m]
    u,v=pr(M,rr*np.cos(np.radians(sth)),rr*np.sin(np.radians(sth))); LA=lin(A)
    o=np.dstack([nd.map_coordinates(LA[...,i],[v*S-.5,u*S-.5],order=1) for i in range(3)])
    al=np.maximum(ss(.832,.842,rr)*ss(1.018,1.006,rr),ss(.058,.046,rr*np.sin(np.radians(np.minimum(dist,80))))*ss(.99,.97,rr))
    np.savetxt('veri/'+ad+'.txt',np.vstack([M,np.linalg.inv(M),np.array([*kay])]))
    with open('veri/'+ad+'.t','wb') as f: np.array([T,T],np.int32).tofile(f); np.dstack([o*al[...,None],al]).astype(np.float16).tofile(f)
    Image.fromarray((np.hstack([(o*al[...,None]).clip(0,1)**(1/2.2),np.repeat(al[...,None],3,2)])*255).astype(np.uint8)).save(f'log/t_{ad}.png')
    j=lambda a:np.repeat(a[...,None],3,2); Image.fromarray((np.hstack([P,np.dstack([wa,poly(ne,4),g]),np.dstack([cark*(1-onm),onm,wa*0])])[::4,::4].clip(0,1)*255).astype(np.uint8)).save(f'log/m_{ad}.png')
for a in sys.argv[1:]: yap(a)
