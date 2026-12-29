# şişe etiketinde "Cilt" -> "Gül" (kâğıt dokusu ve renk fotoğraftan)
import sys,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
REF=cv2.imread('/home/user/marka3d/u/gulsuyu.png' if len(sys.argv)<2 else sys.argv[1],-1)
def duzelt(p,o):
    q=cv2.imread(p,-1); im=q[...,:3].astype(np.float32); X,Y=30,465
    # hizalama
    t=REF[X and 465:525,60:225,:3]; r=cv2.matchTemplate(q[...,:3],t,cv2.TM_CCOEFF_NORMED); _,s,_,l=cv2.minMaxLoc(r); dx,dy=l[0]-60,l[1]-465
    x0,x1,y0,y1=30+86+dx,30+127+dx,465+5+dy,465+29+dy   # Cilt kutusu
    k=im[y0:y1,x0:x1]; kir=((k[...,2]-k[...,1])>26).astype(np.uint8); m=np.zeros(im.shape[:2],np.uint8); m[y0:y1,x0:x1]=cv2.dilate(kir,np.ones((3,3)))*255
    renk=np.median(k[(k[...,2]-k[...,1])>120],0)
    dz=cv2.inpaint(im.clip(0,255).astype(np.uint8),m,5,cv2.INPAINT_TELEA).astype(np.float32)
    d=im[265+dy+165+dy*0:265+dy+165+24,x0:x1]; d=im[y0-28:y0-28+(y1-y0),x0:x1]; doku=d-cv2.GaussianBlur(d,(0,0),4)
    pat=im[566+dy:566+dy+(y1-y0),52+dx:52+dx+(x1-x0)] ; doku=pat-cv2.GaussianBlur(pat,(0,0),4); doku=doku.clip(-14,14)
    a=cv2.GaussianBlur((m>0).astype(np.float32),(0,0),.7)[...,None]; ye=dz.copy(); ye[y0:y1,x0:x1]+=doku*.8; im=im*(1-a)+ye*a
    S=16; f=ImageFont.truetype('/home/user/gs/NotoSans.ttf',int(24.4*S)); f.set_variation_by_axes([{b'Width':84,'Width':84,'Weight':700,b'Weight':700}[e['name']] for e in f.get_variation_axes()])
    W,H=(x1-x0+24)*S,(y1-y0+16)*S; L=Image.new('L',(W,H)); ImageDraw.Draw(L).text((W/2,(465+25.8+dy-(y0-8))*S),'Gül',font=f,fill=255,anchor='ms'); b=np.array(L.resize((W//S,H//S),Image.LANCZOS)).astype(np.float32)/255; b=np.clip((b-.5)*1.25+.5,0,1)[...,None]
    R=im[y0-8:y0-8+H//S,x0-12:x0-12+W//S]; g=cv2.GaussianBlur(R.mean(2),(0,0),.8)[...,None]/245; R[:]=R*(1-b)+renk*np.clip(g,.8,1.05)*b
    q[...,:3]=im.clip(0,255).astype(np.uint8); cv2.imwrite(o,q); print(p,round(s,3),dx,dy,renk)
    return x0-60,y0-10,x1+90,y1+32
if __name__=='__main__':
    import os,shutil
    L=['/home/user/marka3d/u/gulsuyu.png','/home/user/marka3d/u/gulsuyu_t.png','/home/user/senfoni/film/assets/img/gulsuyu.png']; Z=[]
    for i,p in enumerate(L):
        y=f'/home/user/gs/eski{i}.png'; os.path.exists(y) or shutil.copy(p,y); globals().__setitem__('REF',cv2.imread('/home/user/gs/eski0.png',-1)); duzelt(y,f'/home/user/gs/yeni{i}.png'); a=cv2.imread(f'/home/user/gs/yeni{i}.png'); Z.append(cv2.resize(a[440:560,20:260],None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC))
    cv2.imwrite('z.png',np.vstack(Z))
