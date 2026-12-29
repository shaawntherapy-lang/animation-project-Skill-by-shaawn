import cv2,numpy as np
from scipy.interpolate import splprep,splev
q=cv2.imread('log/acik.png',-1); im,a=q[...,:3],q[...,3].astype(np.float32)/255
P=np.array([(72,60),(30,110),(28,200),(70,310),(150,395),(270,470),(420,525),(590,552),(760,548),(920,520),(1070,470),(1200,395),(1285,310),(1322,230),(1335,160),(1303,90)],float); P=np.c_[P[:,0]/2.6+246,P[:,1]/2.6+585]
t,u=splprep(P.T,s=8); c=np.array(splev(np.linspace(0,1,300),t)).T
m=np.zeros((4000,4000),np.uint8); cv2.fillPoly(m,[np.int32(c*4)],255); m=cv2.resize(m,(1000,1000),interpolation=3)/255.
# gövde kenarı düzelt
b=a.copy(); 
a2=np.maximum(np.where(np.arange(1000)[:,None]<690,cv2.GaussianBlur((a>.5).astype(np.float32),(0,0),1.2),0),0); a2=np.clip((a2-.45)/.4,0,1)
A=np.maximum(a2,m); A=cv2.GaussianBlur(A.astype(np.float32),(0,0),.7); y,x=np.where(A>.02); s=(slice(y.min(),y.max()+1),slice(x.min(),x.max()+1)); o=np.dstack([im,(A*255).astype(np.uint8)])[s]; cv2.imwrite('kavanoz.png',o); print(o.shape,x.min(),y.min())
bg=np.full((*o.shape[:2],3),(150,130,110),np.float32); k=o[...,3:]/255.; cv2.imwrite('log/k.png',bg*(1-k)+o[...,:3]*k)
