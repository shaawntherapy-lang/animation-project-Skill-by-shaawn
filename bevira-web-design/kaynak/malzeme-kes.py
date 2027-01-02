import cv2,numpy as np,os
from scipy import ndimage as nd
H='ham/'; O='p/'
def lin(f): return cv2.imread(H+f).astype(np.float32)/255
def cells(a,pad=6,mn=900):
    m=a>.25; m=nd.binary_dilation(m,iterations=7); l,n=nd.label(m); out=[]
    for i,s in enumerate(nd.find_objects(l)):
        if (a[s]>.5).sum()<mn: continue
        y,x=s; out.append((s,l==i+1))
    return sorted(out,key=lambda t:(round(t[0][0].start/340),t[0][1].start))
def save(n,bgr,a,s,mask):
    al=(a*mask)[s]; c=bgr[s]; im=np.dstack([c,al]); im=(np.clip(im,0,1)*255).round().astype(np.uint8)
    im=cv2.copyMakeBorder(im,4,4,4,4,cv2.BORDER_CONSTANT,value=0); cv2.imwrite(O+n+'.png',im)
def key(f,names,ch):
    a=lin(f); b,g,r=cv2.split(a)
    if ch=='g': e=g-np.maximum(r,b)
    else: e=np.minimum(r,b)-g
    K=np.percentile(e,97)
    al=1-np.clip((e-.04)/(K*.92-.04),0,1); al=np.clip((al-.06)/.9,0,1)
    bg=np.median(a[e>K*.95],axis=0)
    f2=(a-bg*(1-al[...,None]))/np.maximum(al[...,None],.15); f2=np.clip(f2,0,1); b,g,r=cv2.split(f2)
    if ch=='g': g=np.minimum(g,np.maximum(r,b)*1.0+0.0) if 'petal' in names[0] else np.minimum(g,np.maximum(r,b))
    else: m=np.maximum(0,np.minimum(r,b)-g-.02); r=r-m; b=b-m
    f2=cv2.merge([b,g,r]); C=cells(al); print(f,len(C))
    for i,(s,m) in enumerate(C):
        if i<len(names) and names[i]: save(names[i],f2,al,s,m)
def dark(f,names):
    a=lin(f); L=a.max(2); al=np.clip((L-.03)/.62,0,1)**.85; c=np.clip(a/np.maximum(L[...,None],1e-3),0,1)*.25+.75
    d=nd.binary_dilation(L>.06,iterations=12); l,n=nd.label(d); o=[(s,l==i+1) for i,s in enumerate(nd.find_objects(l)) if (l[s]==i+1).sum()>1500]
    o=sorted(o,key=lambda t:(round(t[0][0].start/340),t[0][1].start)); print(f,len(o))
    for i,(s,m) in enumerate(o):
        if i<len(names): save(names[i],c,al,s,m)
key('damask_rose_petals_grid_1798876808875.jpg',['petal%d'%i for i in range(9)],'g')
key('damask_rose_petals_grid_1798876665188.jpg',['petalb%d'%i for i in range(9)],'g')
key('skincare_ingredients_grid_chroma_fixed_1798876831442.jpg',['papatya','lavanta','sakayik','krem','surme','ipek','x1','x2','x3','x4','x5','x6'],'g')
key('sayfa_1798876668141.jpg',['','','sakayik2','','','','','','','havuc','damla'],'g')
key('sayfa_1798876687293.jpg',['centella','centella2','aloe','aloe2','aloe3','erik','okaliptus','cam','unust','y'],'m')
key('botanical_ingredients_3x3_grid_1798876810065.jpg',['','','','','','','','cam2','unyigin'],'m')
dark('sayfa_v2_1798876687523.jpg',['w%d'%i for i in range(14)])
import glob
F=sorted(glob.glob(O+'*.png')); n=9; W=np.zeros((((len(F)+n-1)//n)*190,n*190,3),np.float32)+np.array([.45,.35,.75])
for i,f in enumerate(F):
    im=cv2.imread(f,-1).astype(np.float32)/255; k=165/max(im.shape[:2]); im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); h,w=im.shape[:2]; y,x=i//n*190,i%n*190
    W[y:y+h,x:x+w]=W[y:y+h,x:x+w]*(1-im[...,3:])+im[...,:3]*im[...,3:]
W=(W*255).clip(0,255).astype(np.uint8)
for i,f in enumerate(F): cv2.putText(W,os.path.basename(f)[:-4],(i%n*190+3,i//n*190+184),0,.45,(255,255,255),1)
cv2.imwrite("t/p.jpg",W)
