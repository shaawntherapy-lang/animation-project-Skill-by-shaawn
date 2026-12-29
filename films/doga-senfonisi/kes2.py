import cv2,numpy as np
from scipy.ndimage import median_filter,gaussian_filter1d
A='/home/user/animation-project-skill-by-shaawn/outputs/bevira/assets/all/'
def yaz(im,a,o,pay=0):
    y,x=np.where(a>.02); b=(slice(y.min(),y.max()+1),slice(x.min(),x.max()+1)); cv2.imwrite(f'u/{o}.png',np.dstack([im,(a*255).astype(np.uint8)])[b])
def kenar(o,bol,ic=1.5):  # satır satır kenar düzelt; bol: süreksizlik satırları (oran)
    q=cv2.imread(f'u/{o}.png',-1); q=cv2.copyMakeBorder(q,4,4,4,4,cv2.BORDER_CONSTANT); im,a=q[...,:3],q[...,3]>128; h,w=a.shape; Y=np.where(a.any(1))[0]
    L=np.full(h,np.nan);R=L.copy()
    for y in Y: x=np.where(a[y])[0]; L[y],R[y]=x[0],x[-1]
    s=[Y[0]]+[int(b*h) for b in bol]+[Y[-1]+1]
    for i in range(len(s)-1):
        p,q2=s[i],s[i+1]; n=min(61,(q2-p)//2*2-1)
        if q2-p<24: continue
        e0,e1=(10,0) if i==0 else (0,0)
        if i==len(s)-2: e1=14
        for v in(L,R):
            g=v[p:q2]; f=gaussian_filter1d(median_filter(g,n,mode='nearest'),3,mode='nearest'); g[e0:len(g)-e1]=f[e0:len(g)-e1]
    X=np.arange(w); m=np.zeros((h,w),np.float32)
    for y in Y: m[y]=np.clip(X-(L[y]+ic)+.5,0,1)*np.clip((R[y]-ic)-X+.5,0,1)
    m=cv2.GaussianBlur(m,(0,0),.8); m[:Y[0]+2]=0; yaz(im,m,o)
kenar('kopuk',[.832]); kenar('toner',[]); kenar('ampul',[.205,.41]); kenar('serum',[.4]); kenar('krem',[.285]); kenar('goz',[.80])
# gül suyu: elle çokgen
im=cv2.imread('u/gs_ham.png'); P=[(513,97),(518,92),(586,92),(592,97),(591,176),(581,180),(580,198),(611,200),(614,206),(612,286),(606,293),(648,301),(676,318),(692,346),(697,380),(699,868),(694,888),(680,903),(655,911),(620,914),(490,914),(455,911),(431,902),(419,888),(415,868),(413,380),(416,346),(430,320),(456,303),(500,293),(491,286),(489,206),(492,200),(523,198),(523,180),(513,176)]
a=np.zeros((4000,4000),np.uint8); cv2.fillPoly(a,[np.array(P)*4],255); a=cv2.resize(a,(1000,1000),interpolation=cv2.INTER_AREA)/255.; a=cv2.GaussianBlur(a.astype(np.float32),(0,0),1.2); yaz(im,a,'gulsuyu')
# gül yağı
im=cv2.medianBlur(cv2.imread(A+'saf-gul-yagi_1.png'),3); M=cv2.getRotationMatrix2D((500,500),46.5,1); im=cv2.warpAffine(im,M,(1000,1000),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
m=np.full((1000,1000),2,np.uint8); hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); koyu=(im.max(2)<110)|(hsv[...,1]>75); koyu=cv2.morphologyEx(koyu.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((25,25),np.uint8)); koyu=cv2.morphologyEx(koyu,cv2.MORPH_OPEN,np.ones((15,15),np.uint8)); n,l,s,c=cv2.connectedComponentsWithStats(koyu); i=1+np.argmax(s[1:,4]); a=(l==i).astype(np.uint8); print(s[i],s[1:,4])
c,_=cv2.findContours(a,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); a[:]=0; cv2.drawContours(a,c,-1,1,-1); a=cv2.GaussianBlur((cv2.GaussianBlur(a.astype(np.float32),(0,0),4)>.55).astype(np.float32),(0,0),1); yaz(im,a,'gulyagi')
# un paketi
im=cv2.imread('/home/user/bugday/kaynak/un-B.jpg'); a=cv2.imread('/home/user/bugday/veri/paket_a.png',0)/255.; yaz(im,a,'un')
