# Erciyes'in gerçek yükseklik verisinden siluet: dem.py <ad> <azimut: bakılan yerin dağa göre yönü> <uzaklık km> <güneş azimutu> <güneş yük.>
import numpy as np,math,sys,os,urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
from scipy.ndimage import map_coordinates,gaussian_filter
LA,LO,Z=38.5319,35.4469,12; n=2**Z
tx=(LO+180)/360*n; ty=(1-math.asinh(math.tan(math.radians(LA)))/math.pi)/2*n; R=4; X0,Y0=int(tx)-R,int(ty)-R
def al(p):
    x,y=p; f=f't/{x}_{y}.png'
    if not os.path.exists(f): urllib.request.urlretrieve(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{Z}/{x}/{y}.png',f)
    a=np.asarray(Image.open(f).convert('RGB'),np.float64); return x,y,a[...,0]*256+a[...,1]+a[...,2]/256-32768
D=np.zeros((256*(2*R+1),)*2)
with ThreadPoolExecutor(8) as e:
    for x,y,a in e.map(al,[(x,y) for x in range(X0,X0+2*R+1) for y in range(Y0,Y0+2*R+1)]): D[(y-Y0)*256:(y-Y0+1)*256,(x-X0)*256:(x-X0+1)*256]=a
m=156543.03*math.cos(math.radians(LA))/n; cx,cy=(tx-X0)*256,(ty-Y0)*256
i=np.unravel_index(D.argmax(),D.shape); print('zirve',D.max(),'konum farkı m',(i[1]-cx)*m,(i[0]-cy)*m,'piksel m',m)
ad,az,km,saz,sel=sys.argv[1],*map(float,sys.argv[2:6]); W,H=1600,900
gy,gx=np.gradient(gaussian_filter(D,.7),m); N=np.dstack([-gx,-gy,np.ones_like(D)]); N/=np.linalg.norm(N,axis=2,keepdims=True)
s=math.radians(saz); el=math.radians(sel); L=np.array([math.sin(s)*math.cos(el),-math.cos(s)*math.cos(el),math.sin(el)]); G=np.clip(N@L,0,1)*.85+.15
a=math.radians(az); d=np.array([-math.sin(a),math.cos(a)]); r=np.array([-d[1],d[0]]) # d: gözden dağa (x doğu,y güney)
kam=1150.; f=W/(19000/(km*1000)); u=(np.arange(W)-W/2)/f; im=np.full((H,W),np.nan); ust=np.full(W,-1e9); hz=H*.80
for t in np.arange(km*1000-14000,km*1000+14000,25.):
    px=d[0]*(t-km*1000)+r[0]*u*t; py=d[1]*(t-km*1000)+r[1]*u*t
    q=[cy+py/m,cx+px/m]; h=map_coordinates(D,q,order=1,mode='nearest'); g=map_coordinates(G,q,order=1,mode='nearest')
    v=(h-kam)/t*f*1.55; v0=np.maximum(ust,-(H-hz)); 
    for x in np.nonzero(v>ust)[0]: im[max(0,int(hz-v[x])):max(0,int(hz-v0[x]))+1,x]=np.where(np.isnan(im[max(0,int(hz-v[x])):max(0,int(hz-v0[x]))+1,x]),g[x],im[max(0,int(hz-v[x])):max(0,int(hz-v0[x]))+1,x])
    ust=np.maximum(ust,v)
b=np.isnan(im); o=np.dstack([np.where(b,205,im*200+20)]*3); o[...,2]=np.where(b,235,o[...,2]); Image.fromarray(o.clip(0,255).astype(np.uint8)).save(ad+'.png'); print(ad,'tamam')
