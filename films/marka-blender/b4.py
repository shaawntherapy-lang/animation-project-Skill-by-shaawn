import sys; sys.path.insert(0,'/home/user/marka3d'); from motor import *; import sahne2 as N
def g():   # şişe: silindirden gerçek siluete, sonra etiket
    sil(); n='gulsuyu'; golge(); N.mat_urun(n); bakis((0,0,1),5,24,12); S['x'],S['y']=480,560; yield
    yield from ekle('cyl','cylin'); c=bpy.context.object; yield from tus('S','S',n=1); yield from yaz('.36'); yield from tus('RET','Enter',n=1); yield from tus('S','S',n=1); yield from tus('Z','Z',n=1); yield from yaz('2.8'); yield from tus('RET','Enter',n=1); yield from tus('G','G',n=1); yield from tus('Z','Z',n=1); yield from yaz('1'); yield from tus('RET','Enter',n=1); bpy.data.objects.remove(c)
    o=N.urun(n,0.,False); sec(o)
    yield from tus('TAB','Tab',n=2); yield from tus('TAB','Tab',n=1); golge(tel=True); b0=((0,0,1),5,24,12); b1=((0,0,1),4.4,-34,8); T=70
    for f in range(T):
        t=(f+1)/T; V,F,U=N.urun_v(n,ez(t)); o.data.vertices.foreach_set('co',np.array(V,np.float32).ravel()); o.data.update(); bakis(*[ara(p,q,ez(t)) for p,q in zip(b0,b1)]); q=V[int((f*7%64)*28+(3 if f%2 else 14))]; S['x'],S['y']=ara((S['x'],S['y']),px(q),.75); S['b']=f%4<3; (isaret(('S','Ctrl R','G')[f//7%3]) if f%7==0 else None); yield
    S['b']=0; golge('SOLID','TEXTURE'); yield from bekle(2)
    yield from mv(805,1429,5); yield from tik(); W.workspace=bpy.data.workspaces['UV Editing']; yield; yield
    a=alan('IMAGE_EDITOR'); golge('SOLID','TEXTURE'); bakis((0,0,1),4.7,-16,6); me=o.data; sec(o)
    with ctx(): bpy.ops.object.mode_set(mode='OBJECT')
    h=np.empty(len(me.loops)*2,np.float32); me.uv_layers[0].data.foreach_get('uv',h); h=h.reshape(-1,2); c=h-.5
    def uv(t):
        bpy.ops.object.mode_set(mode='OBJECT'); th=1.1*(1-t); Q=np.array([[math.cos(th),-math.sin(th)],[math.sin(th),math.cos(th)]]); u=(c*np.array([.4+.6*t,.4+.6*t]))@Q.T+.5+np.array([.3,-.1])*(1-t); me.uv_layers[0].data.foreach_set('uv',u.astype(np.float32).ravel()); me.update(); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    with ctx(): uv(0)
    a.spaces.active.image=next(i for i in bpy.data.images if 'gulsuyu' in i.filepath)
    with ctx(a): bpy.ops.image.view_all(fit_view=True)
    isaret('U  Unwrap'); yield from bekle(3); x0,y0=a.x+a.width*.45,a.y+a.height*.5; T=36
    for f in range(T):
        t=(f+1)/T
        with ctx(): uv(ez(min(1,t*1.15)))
        bakis((0,0,1),4.7,-16+26*t,6); S['x']=x0+110*math.sin(t*9)*(1-t*.6); S['y']=y0+150*math.sin(t*5)*(1-.4*t); S['b']=f%5<3; (isaret('R  S  G') if f%12==2 else None); yield
    S['b']=0
    with ctx(): uv(1); bpy.ops.object.mode_set(mode='OBJECT')
    v=alan(); yield from mv(v.x+v.width*.6,v.y+v.height*.4,4); yield from surukle('MIDDLEMOUSE',S['x']-120,S['y']+12,10)
basla(g)
