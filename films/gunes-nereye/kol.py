# kol katmanı: kollu kare ile kolsuz kare farkı + GrabCut -> RGBA
import cv2,numpy as np,sys
def kol(a,b,cik,box,esik=.055,poly=None,kes=None):
    A=cv2.imread(f'kare/{a}.png');B=cv2.imread(f'kare/{b}.png');H,W=A.shape[:2]
    d=np.abs(cv2.GaussianBlur(A,(0,0),1).astype(np.float32)-cv2.GaussianBlur(B,(0,0),1)).max(2)/255
    x0,y0,x1,y1=[int(v) for v in (box[0]*W,box[1]*H,box[2]*W,box[3]*H)]
    r=np.zeros((H,W),bool);r[y0:y1,x0:x1]=1
    if poly is not None:
        p=np.zeros((H,W),np.uint8);cv2.fillPoly(p,[np.array([(x*W,y*H) for x,y in poly],np.int32)],1);r&=p>0
    m=((d>esik)&r).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7)));m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5)))
    n,l,s,_=cv2.connectedComponentsWithStats(m);m=(l==1+np.argmax(s[1:,4])).astype(np.uint8)
    c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);f=np.zeros_like(m);cv2.drawContours(f,c,-1,1,-1)
    g=np.full((H,W),cv2.GC_BGD,np.uint8);g[(cv2.dilate(f,np.ones((9,9)))>0)&r]=cv2.GC_PR_BGD;g[f>0]=cv2.GC_PR_FGD;g[cv2.erode(f,np.ones((9,9)))>0]=cv2.GC_FGD
    cv2.grabCut(A,g,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK);q=((g==1)|(g==3)).astype(np.uint8)
    q=cv2.morphologyEx(q,cv2.MORPH_OPEN,np.ones((3,3)));n,l,s,_=cv2.connectedComponentsWithStats(q);q=(l==1+np.argmax(s[1:,4])).astype(np.float32)
    if kes: q=q*(1-cv2.dilate((A[...,0 if kes=='mavi' else 1].astype(int)>A[...,2].astype(int)+(6 if kes=='mavi' else 2)).astype(np.float32),np.ones((3,3))))
    al=cv2.GaussianBlur(q,(0,0),.8);o=np.dstack([A.astype(np.float32),al*255]).astype(np.uint8);cv2.imwrite(f'kare/{cik}.png',o)
    bg=np.full((H,W,3),(200,60,200),np.float32);k=al[...,None];return (A*k+bg*(1-k)).astype(np.uint8)
if __name__=='__main__':
    Q=[(170,1144),(215,1040),(245,950),(228,860),(215,760),(222,700),(255,640),(290,625),(330,640),(352,690),(360,760),(362,850),(345,960),(318,1070),(340,1144)]
    r=kol('e1h','e1','kole',(.1,.5,.62,1),esik=.045,poly=[((x-4)/640,(y-4)/1138) for x,y in Q])
    cv2.imwrite('log/kol.jpg',np.hstack([r,cv2.imread('kare/e1h.png')])[680:])
