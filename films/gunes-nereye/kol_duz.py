import cv2,numpy as np
o=cv2.imread('kare/kole.png',-1); A=cv2.imread('kare/e1h.png'); a=(o[...,3]>127).astype(np.uint8)
S=lambda q:np.array([(x,y+680) for x,y in q],np.int32)
a=cv2.morphologyEx(a,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))|(a&np.pad(np.ones((280,756),np.uint8),((680,384),(0,0))))
for q in ([(259,186),(264,181),(270,184),(276,196),(281,235),(283,262),(272,262),(263,230)],[(250,565),(262,570),(340,640),(376,630),(388,664),(204,664),(222,622)]): cv2.fillPoly(a,[S(q)],1)
for q in ([(380,150),(390,158),(376,205),(362,246),(360,225),(371,190)],[(406,170),(415,170),(415,190),(406,190)],[(395,462),(402,462),(402,475),(393,475)]): cv2.fillPoly(a,[S(q)],0)
al=cv2.GaussianBlur(a.astype(np.float32),(0,0),1.1); al=np.clip((al-.35)/.4,0,1)
cv2.imwrite('kare/kole.png',np.dstack([A,(al*255).astype(np.uint8)])); bg=np.full(A.shape,(200,60,200),np.float32); k=al[...,None]
r=(A*k+bg*(1-k)).astype(np.uint8)[740:1344,180:440]; cv2.imwrite('log/kol.jpg',cv2.resize(np.hstack([r,A[740:1344,180:440]]),None,fx=1.6,fy=1.6))
