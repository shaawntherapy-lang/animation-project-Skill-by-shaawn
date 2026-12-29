import sys; sys.path.insert(0,'/home/user/isblender'); from motor import *
def g():
    sil(); m=M.mat_paket(); golge(); bakis((0,0,1.2),5.4,24,14); S['x'],S['y']=560,560; yield
    yield from ekle('cube','cube'); o=bpy.context.object; o.name='Un_Paketi'
    yield from tus('S','S'); yield from yaz('0.7'); yield from tus('RET','Enter'); yield from tus('S','S',n=1); yield from tus('Z','Z',n=1); yield from yaz('1.73'); yield from tus('RET','Enter'); yield from tus('G','G',n=1); yield from tus('Z','Z',n=1); yield from yaz('1.21'); yield from tus('RET','Enter')
    yield from tus('S','S',n=1); yield from tus('Y','Y',n=1); yield from yaz('0.57'); yield from tus('RET','Enter')
    yield from tus('TAB','Tab',n=3)
    for hed,k in(((-.7,-.4,1.2),7),((0,-.4,2.42),5)):
        yield from mv(*px(hed),4); yield from tus('R','R',ctrl=True,n=3)
        for i in range(k): ev('WHEELUPMOUSE','PRESS'); yield
        yield from tik(); yield from tik('RIGHTMOUSE')
    yield from bekle(3); yield from tus('TAB','Tab',n=2)
    bpy.data.objects.remove(o); o=M.paket(0.); sec(o)
    with ctx(): bpy.ops.object.mode_set(mode='EDIT')
    b0=((0,0,1.2),5.4,24,14); b1=((0,0,1.2),5.0,-28,10); n=46; isaret('O  Proportional')
    for f in range(n):
        t=(f+1)/n; bakis(*[ara(p,q,ez(t)) for p,q in zip(b0,b1)]); s=ez(t); V,F,U=M.paket_v(24,40,s)
        with ctx(): bpy.ops.object.mode_set(mode='OBJECT'); o.data.vertices.foreach_set('co',np.array(V,np.float32).ravel()); [v.select_set(False) if False else None for v in ()]; 
        z=.1+2.3*((f*7%n)/n); co=np.array(V); d=np.linalg.norm(co-np.array([(.7 if f%2 else -.7),-.4,z]),axis=1); vs=d<.42; o.data.vertices.foreach_set('select',vs); 
        ei=np.empty(len(o.data.edges)*2,np.int32); o.data.edges.foreach_get('vertices',ei); ei=ei.reshape(-1,2); o.data.edges.foreach_set('select',vs[ei].all(1)); o.data.polygons.foreach_set('select',[bool(all(vs[v] for v in p.vertices)) for p in o.data.polygons]); o.data.update()
        with ctx(): bpy.ops.object.mode_set(mode='EDIT')
        S['x'],S['y']=ara((S['x'],S['y']),px((.7 if f%2 else -.7,-.4,z)) if f%3==0 else (S['x'],S['y']),.8); S['b']=f%3>0; (isaret('G') if f%9==3 else None); yield
    S['b']=0; yield from tus('A','A',n=2)
    with ctx(): bpy.ops.mesh.select_all(action='SELECT')
    # UV Editing sekmesine tıkla
    yield from mv(805,1429,7); yield from tik(); 
    W.workspace=bpy.data.workspaces['UV Editing']; yield; yield
    a=alan('IMAGE_EDITOR'); im=bpy.data.images['Akkunduz_Un_etiket.png']; golge('SOLID','TEXTURE'); bakis((0,0,1.2),5.3,-14,8); 
    me=o.data; bpy.ops.object.mode_set(mode='OBJECT'); hed=np.empty(len(me.loops)*2,np.float32); me.uv_layers[0].data.foreach_get('uv',hed); hed=hed.reshape(-1,2); c=hed-.5; an=.9; R=np.array([[math.cos(an),-math.sin(an)],[math.sin(an),math.cos(an)]])
    def uv(t): 
        bpy.ops.object.mode_set(mode='OBJECT'); th=an*(1-t); Q=np.array([[math.cos(th),-math.sin(th)],[math.sin(th),math.cos(th)]]); u=(c*np.array([.45+.55*t,.40+.60*t]))@Q.T+.5+np.array([.25,-.12])*(1-t); me.uv_layers[0].data.foreach_set('uv',u.astype(np.float32).ravel()); me.update(); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    with ctx(): uv(0)
    yield from mv(a.x+a.width*.4,a.y+a.height*.5,5); a.spaces.active.image=im
    with ctx(a): bpy.ops.image.view_all(fit_view=True)
    isaret('U  Unwrap'); yield from bekle(6); n=34; isaret('R  S  G'); x0,y0=S['x'],S['y']
    for f in range(n):
        t=(f+1)/n; tt=ez(min(1,t*1.12)); 
        with ctx(): uv(tt)
        bakis((0,0,1.2),5.3,-14+22*t,8); S['x']=x0+90*math.sin(t*5)*(1-t*.5); S['y']=y0+130*math.sin(t*3.2)*(1-.4*t); S['b']=1 if f%11<8 else 0; yield
    S['b']=0
    with ctx(): uv(1); bpy.ops.object.mode_set(mode='OBJECT')
    v=alan(); yield from mv(v.x+v.width*.6,v.y+v.height*.4,6); yield from surukle('MIDDLEMOUSE',S['x']-150,S['y']+12,12); yield from bekle(4)
basla(g)
