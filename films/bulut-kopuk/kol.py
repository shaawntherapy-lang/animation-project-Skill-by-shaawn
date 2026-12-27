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
    L=[kol('s5b','s5p','kol5',(.1,.55,.6,1),poly=[(.1,1),(.1,.8),(.3,.6),(.5,.55),(.6,.58),(.6,.66),(.5,.72),(.445,.765),(.395,.84),(.403,.88),(.403,1)],kes='mavi')]
    P6=[(.3,.6),(.5,.6),(.56,.555),(.60,.59),(.60,.66),(.55,.72),(.3,.75)]
    for c in 'ab': L.append(kol('s6'+c,'s6p','kol6'+c,(.3,.55,.66,.75),poly=P6,kes='yesil'))
    L.append(kol('s6','s6p','kol60',(.3,.55,.66,.75),poly=P6,kes='yesil'))
    L.append(cv2.convertScaleAbs(cv2.absdiff(cv2.imread('kare/s6b.png'),cv2.imread('kare/s6p.png')),alpha=4))
    cv2.imwrite('log/kol.jpg',np.hstack(L)[600:])
