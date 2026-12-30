import cv2,numpy as np
a=cv2.imread('kapak-kus/kapak.png'); a=cv2.resize(a,(1080,round(a.shape[0]*1080/a.shape[1])),interpolation=cv2.INTER_LANCZOS4)[:52]
p='kapak-kus/bevira-kus-kapak-9x16.png'; k=np.vstack([a,cv2.imread(p)[:-52]]); assert k.shape==(1920,1080,3)
cv2.imwrite(p,k); cv2.imwrite(p.replace('9x16','3x4'),k[240:1680])
