# kus.py: kızılgerdan kuklası. Baş boyundan sert döner, göz kapağı iner, ayaklar yerde kalır, zemin kıpırdamaz.
import cv2,numpy as np,math,os
W,H=1080,1920; Q=W/756; YY,XX=np.mgrid[0:H,0:W].astype(np.float32)
def ss(a,b,x): x=min(1,max(0,(x-a)/(b-a))); return x*x*(3-2*x)
def yay(a,b,x,asim=.10): # çabuk varış, hafif aşma, oturma (kuş başı)
    if x<=a: return 0.
    u=(x-a)/(b-a); return 1-math.exp(-4.6*u)*math.cos(u*2.6)*(1) if u<4 else 1.
def yum(a,s): return cv2.GaussianBlur(a.astype(np.float32),(0,0),s)
TX={}
def doku(n):   # 2160x3840 renk; değişen bölge ayrıca büyütüldü
    if n in TX: return TX[n]
    a=cv2.resize(cv2.imread(f'kare/{n}.png'),(2*W,2*H),interpolation=cv2.INTER_CUBIC)
    ana={'k0c':'k0','k0s':'k0','k5c':'k5','k5s':'k5','k2s':'k2'}.get(n,n)
    if os.path.exists(f'b/{ana}.png'): B=cv2.resize(cv2.imread(f'b/{ana}.png'),(2*W,2*H)); 
    else: B=a.copy()
    p=f'b/_{n}.png' if n!='k2s' else 'b/_k5s.png'
    if ana!=n and os.path.exists(p):
        c=cv2.imread(p); x0,y0=int(182*2*Q),int(623*2*Q); h,w=c.shape[:2]; m=np.zeros((h,w),np.float32); m[40:-40,40:-40]=1
        if n=='k2s': m[:]=0; q=lambda v,o:int((v-o)*2*Q); m[q(915,623):q(1105,623),q(255,182):q(397,182)]=1
        m=yum(m,12)[...,None]; B[y0:y0+h,x0:x0+w]=(B[y0:y0+h,x0:x0+w]*(1-m)+c*m).astype(np.uint8)
    TX[n]=cv2.addWeighted(a,.35,B,.65,0); return TX[n]
def alf(n):
    a=cv2.imread(f'm/{n}_kus.png',0); im=cv2.imread(f'kare/{n}.png').astype(np.float32); ys=np.arange(1344)[:,None]
    if n=='k2s': b=alf0('k5s'); a=np.where(ys>845,b,a)
    g=yum(im[...,1]-im[...,2],1.5); a=np.where((ys>945)&(g>4)&(np.arange(756)[None]>440),0,a).astype(np.uint8); return a
alf0=lambda n:cv2.imread(f'm/{n}_kus.png',0)
def buyuk(a): a=yum(cv2.resize(a.astype(np.float32)/255,(2*W,2*H),interpolation=cv2.INTER_CUBIC),2.6); return np.clip((a-.40)/.42,0,1)
#            göz (x,y), gaga açısı, açık, kapalı, siluet
CZ={'k0s':dict(E=(444,738),a=5.7,ac='k0s',ka='k0c'),'k5s':dict(E=(413,746),a=30.2,ac='k5s',ka='k5c'),'k2s':dict(E=(457,720),a=-5.1,ac='k2s',ka='k4')}
AL={}
def alfa(n):
    if n not in AL: AL[n]=buyuk(alf(n))
    return AL[n]
def rem(t,u,v,b=cv2.BORDER_REFLECT101): return cv2.remap(t,u*2+.5,v*2+.5,1,borderMode=b).astype(np.float32)
# filiz katmanı
FL={}
def filiz(a,b):
    if a not in FL:
        A,B=doku(a),doku(b); d=yum(np.abs(A.astype(np.float32)-B).max(2),1.6); m=np.zeros(d.shape,np.float32); q=lambda v:int(v*2*Q); m[q(918):q(1100),q(258):q(400)]=1; al=np.clip((d-16)/26,0,1)*yum(m,5); FL[a]=(A,al)
    return FL[a]
ZE={}
def zemin(n,bos,sil):   # kuşsuz zemin: siluetin içi boş çizimden
    if n not in ZE:
        m=np.max([alfa(s) for s in sil],0); m=yum(cv2.dilate(m,np.ones((17,17))),5)[...,None]; ZE[n]=(doku(n)*(1-m)+doku(bos)*m).astype(np.uint8)
    return ZE[n]
def isla(x,y,mx,my,rx,ry,k=1.75): r=np.hypot((x-mx*Q)/(rx*Q),(y-my*Q)/(ry*Q)); r=np.clip((k-r)/(k-1),0,1); return r*r*(3-2*r)
def ciz(n,u,v,p):
    """p: E göz konumu, a baş açısı, kapak 0..1, nefes, kabar, egX egY gövde eğilmesi, kanat açısı, kuyruk açısı, tit titreme"""
    c=CZ[n]; x,y=u.copy(),v.copy()
    # gövde eğilmesi: ayak 0, baş 1
    w=np.clip((1005*Q-y)/(230*Q),0,1); w=w*w*(3-2*w); x-=w*(p['egX']*Q+p['tit']); y-=w*p['egY']*Q
    # nefes / tüy kabarması: karın ve sırt genişler, bacak sabit
    b=isla(x,y,520,880,70,62,2.3)*np.clip((985*Q-y)/(60*Q),0,1); k=p['nefes']; x=x-b*(x-515*Q)*k; y=y-b*(y-905*Q)*k*.8
    # kuyruk
    if abs(p['kuyruk'])>.01: b=isla(x,y,690,985,38,34,2.0); r=math.radians(p['kuyruk'])*b; dx,dy=x-628*Q,y-930*Q; x,y=628*Q+dx*np.cos(r)+dy*np.sin(r),930*Q-dx*np.sin(r)+dy*np.cos(r)
    # siper kanat: omuzdan döner, uç tüyler rüzgârda kıpırdar
    if n=='k0s': b=np.clip((362*Q-x)/(70*Q),0,1)*np.clip((y-770*Q)/(60*Q),0,1); b=b*b*(3-2*b); r=math.radians(p['kanat'])*b; dx,dy=x-362*Q,y-800*Q; x,y=362*Q+dx*np.cos(r)+dy*np.sin(r),800*Q-dx*np.sin(r)+dy*np.cos(r); q=b*np.clip((y-860*Q)/(170*Q),0,1)**1.5; f=np.sin(x*.035+p['t']*26)*p['ruz']; x=x-q*f*2.2; y=y-q*f*.9
    # baş: sert dönüş, boyunda yumuşar
    ex,ey=p['E']; r=math.radians(p['a']-c['a']); mx,my=ex+14*math.cos(math.radians(p['a']))-2,ey+2; b=isla(x,y,mx,my,98,72,1.85); dx,dy=x-ex*Q,y-ey*Q; hx=c['E'][0]*Q+dx*math.cos(r)-dy*math.sin(r); hy=c['E'][1]*Q+dx*math.sin(r)+dy*math.cos(r); x=x+b*(hx-x); y=y+b*(hy-y)
    x,y=x.astype(np.float32),y.astype(np.float32); o=rem(doku(c['ac']),x,y); L=p['kapak']
    if L>.01:
        r=math.radians(c['a']); dx,dy=(x-c['E'][0]*Q)/Q,(y-c['E'][1]*Q)/Q; ax=dx*math.cos(r)-dy*math.sin(r); ay=dx*math.sin(r)+dy*math.cos(r); ha=np.hypot(ax,ay); e=np.clip((32-ha)/5,0,1); ek=np.clip((21-ha)/2.5,0,1); yb=-19+25*L-(ax/17)**2*(3.5-7.5*L)+ax*(.62 if n!='k2s' else .30)*(1-ss(.62,1,L))+4*(1-L)   # inen kapağın kenarı
        s=ss(.86,1,L); m=(np.clip((yb-ay)/1.6+.5,0,1)*(1-s)*(ek*(1-s)+s)+s)*e; o=o*(1-m[...,None])+rem(doku(c['ka']),x,y)*m[...,None]
        g=np.exp(-((ay-yb)/1.5)**2)*np.clip((17.5-np.abs(ax))/3,0,1)*np.clip((18.5-np.hypot(ax,ay))/2,0,1)*(1-s)*.8*min(1,L*6); o=o*(1-g[...,None])+np.float32([18,22,30])*g[...,None]
    return o/255,cv2.remap(alfa(n),x*2+.5,y*2+.5,1)
def filiz_ciz(a,b,u,v,sal,yb,yt,xk):   # kökten bükülen filiz
    T,al=filiz(a,b); w=np.clip((yb*Q-v)/((yb-yt)*Q),0,1.3)**1.7; x=(u-w*sal*Q).astype(np.float32); y=(v-w*abs(sal)*.12*Q).astype(np.float32); return rem(T,x,y)/255,cv2.remap(al,x*2+.5,y*2+.5,1)
