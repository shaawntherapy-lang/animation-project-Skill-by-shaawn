import sys; sys.path.insert(0,'/home/user/isblender'); from motor import *
def bul(h,n):
    for _ in range(n): h=(h+np.roll(h,1,0)+np.roll(h,-1,0)+np.roll(h,1,1)+np.roll(h,-1,1))/5
    return h
def g():
    golge(cavity=True); yield from bekle(5); yield from mv(*px((0,0,0)),6); yield from tik(); yield from tus('DEL','Delete',n=4)
    yield from ekle('grid','grid'); o=bpy.context.object
    yield from mv(S['x']+120,S['y']+60,4); yield from tus('S','S'); yield from yaz('45'); yield from tus('RET','Enter')
    yield from tus('G','G'); yield from tus('Y','Y',n=1); yield from yaz('60'); yield from tus('RET','Enter')
    b0=((0,0,0),17,0,30); b1=((0,58,2),98,-24,30)
    yield from gez(b0,b1,10); H=M.dag_h(); ny,nx=H.shape
    # bölme: seyrek ızgaradan sık ızgaraya
    bpy.data.objects.remove(o); H0=np.zeros_like(H); d=None; golge(tel=True)
    for st in (16,8,4,2,1):
        if d: bpy.data.objects.remove(d)
        h=H0[::st,::st]; q=M.dag(H0); 
        if st>1:
            ys=list(range(0,ny,st)); xs=list(range(0,nx,st)); V=[((x-nx/2)*M.DX,30+y*M.DY,0) for y in ys for x in xs]; w=len(xs); F=[(j*w+i,j*w+i+1,(j+1)*w+i+1,(j+1)*w+i) for j in range(len(ys)-1) for i in range(w-1)]; degis(q,V,F)
        d=q; sec(d); S['tus']='Subdivide'; S['bas']=S['n']; yield from bekle(4)
    d.name='Erciyes'; golge(tel=False); d.data.polygons.foreach_set('use_smooth',[True]*len(d.data.polygons))
    with ctx(): bpy.ops.object.mode_set(mode='SCULPT')
    yield from bekle(2)
    B=bul(H,60); K=H-B; m1=np.zeros_like(H); m2=np.zeros_like(H); J,I=np.mgrid[0:ny,0:nx]; co=np.empty(ny*nx*3,np.float32); d.data.vertices.foreach_get('co',co); co=co.reshape(-1,3); az=-24.
    def firca(m,i,j,r,g): m+=g*np.exp(-((I-i)**2+(J-j)**2)/(2*r*r)); np.clip(m,0,1,out=m)
    def yolla():
        co[:,2]=(B*m1+K*m2*m1).ravel(); bpy.ops.object.mode_set(mode='OBJECT'); d.data.vertices.foreach_set('co',co.ravel()); d.data.update(); bpy.ops.object.mode_set(mode='SCULPT')
    def ucus(yol,r,g,m,n,b0,b1,alt):
        for k in range(n):
            t=(k+1)/n; bakis(*[ara(p,q,ez(t)) for p,q in zip(b0,b1)])
            for s in range(alt):
                u=(k+(s+1)/alt)/n*(len(yol)-1); a=int(min(u,len(yol)-2)); i,j=ara(yol[a],yol[a+1],u-a); firca(m,i,j,r,g)
            with ctx(): yolla()
            z=float((B*m1+K*m2*m1)[int(np.clip(j,0,ny-1)),int(np.clip(i,0,nx-1))]); S['x'],S['y']=px(((i-nx/2)*M.DX,30+j*M.DY,z)); S['b']=1; yield
        S['b']=0
    y1=[(120,95),(100,110),(140,80),(80,85),(165,110),(60,120),(185,70),(40,60),(200,140),(120,150),(20,140),(230,40),(120,30),(20,20),(120,60),(230,150),(120,95)]
    S['tus']='Clay Strips'; S['bas']=S['n']; yield from ucus(y1,34,.30,m1,46,b1,((0,60,4),74,-6,20),5); m1[:]=np.maximum(m1,.0)
    y2=[(i,j) for q,j in enumerate(range(10,165,17)) for i in ((12,228) if q%2 else (228,12))]
    S['tus']='Draw Sharp'; S['bas']=S['n']
    def tam():
        m1[:]=1-(1-m1)*.90
    for _ in ucus(y2,17,.45,m2,56,((0,60,4),74,-6,20),((0,62,5),66,16,13),7): tam(); yield
    m1[:]=1;m2[:]=1
    with ctx(): yolla(); bpy.ops.object.mode_set(mode='OBJECT')
    yield from gez(((0,62,5),66,16,13),((0,62,5),70,30,16),8)
basla(g)
