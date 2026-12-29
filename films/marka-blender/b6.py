import sys; sys.path.insert(0,'/home/user/marka3d'); from motor import *; import sahne2 as N
def g():   # malzeme düğümleri: gül, altın, ıslak taş, etiket
    sil(); N.gul(); t=N.tel(N.yol('dugum',220)); t.name='Tel'; P=N.dose(); u=N.urun('gulsuyu',1.,False); O=bpy.data.objects; hep=['Gul','Tel','Tas_Doseme',N.AD['gulsuyu']]; N.gok(); s=M.gunes(); s.data.energy=.9
    def goster(a):
        bpy.context.view_layer.update()
        for n in hep: O[n].hide_set(n!=a)
        sec(O[a])
    goster('Gul'); golge('SOLID','TEXTURE'); bakis((0,0,.2),2.3,20,36); S['x'],S['y']=500,800; yield
    v=alan(); yield from mv(v.x+300,v.y+6,3)
    with ctx(v): bpy.ops.screen.area_split(direction='HORIZONTAL',factor=.47)
    ne=min([a for a in W.screen.areas if a.type=='VIEW_3D'],key=lambda a:a.y); ne.type='NODE_EDITOR'; ne.ui_type='ShaderNodeTree'; yield; yield
    ne.spaces.active.show_region_ui=False; golge('MATERIAL'); sp=alan().spaces.active; sp.shading.use_scene_lights=True; sp.shading.use_scene_world=False; bpy.context.scene.view_settings.view_transform='Standard'; sp.overlay.show_outline_selected=False; O['Dolgu'].hide_set(True); sp.overlay.show_stats=False
    def graf(ad,hiz,look,kuy=8):
        m=bpy.data.materials[ad]; T=m.node_tree; N_=[n for n in T.nodes if n.bl_idname not in('ShaderNodeOutputMaterial','ShaderNodeBsdfPrincipled')]; N_.sort(key=lambda n:n.location.x); yer={n.name:tuple(n.location) for n in N_}; yield; LK=[(l.from_node.name,l.from_socket.identifier,l.to_node.name,l.to_socket.identifier) for l in T.links]
        with ctx(ne): bpy.ops.node.select_all(action='SELECT'); bpy.ops.node.view_all()
        yield
        with ctx(ne): bpy.ops.view2d.zoom_in(zoomfacx=.16,zoomfacy=.16)
        yield
        T.links.clear()
        for n in N_: n.location=(yer[n.name][0],-6000)
        def bag(q): a,b=T.nodes[q[0]],T.nodes[q[2]]; T.links.new(next(s for s in a.outputs if s.identifier==q[1]),next(s for s in b.inputs if s.identifier==q[3]))
        kur={n.name for n in T.nodes}-{n.name for n in N_}; [bag(q) for q in LK if q[0] in kur and q[2] in kur]; r=bolge(ne); v2=r.view2d; ot=next(n for n in T.nodes if n.bl_idname=='ShaderNodeOutputMaterial'); bs=next(n for n in T.nodes if n.bl_idname=='ShaderNodeBsdfPrincipled'); (None if ot.inputs[0].is_linked else T.links.new(bs.outputs[0],ot.inputs[0]))
        def np_(x,y): p=v2.view_to_region(x*1.2,y*1.2,clip=False); return min(max(r.x+p[0],r.x+30),r.x+r.width-20),min(max(r.y+p[1],r.y+30),r.y+r.height-20)
        for k,n in enumerate(N_[::-1]):
            for q in T.nodes: q.select=False
            n.select=True; T.nodes.active=n; x,y=yer[n.name]; sx,sy=x-rng.uniform(60,160),y-rng.uniform(80,220); (isaret('Shift A') if k%2==0 else None)
            for f in range(hiz): t=ez((f+1)/hiz); n.location=(sx+(x-sx)*t,sy+(y-sy)*t); S['x'],S['y']=np_(n.location.x+40,n.location.y-10); S['b']=1; look(); yield
            S['b']=0; kur.add(n.name)
            for q in LK:
                if q[0] in kur and q[2] in kur and n.name in(q[0],q[2]): bag(q)
            S['x'],S['y']=np_(x+140,y-40); look(); yield
        for f in range(kuy): look(); S['x']+=rng.uniform(-7,7); S['b']=f%4<2; yield
        S['b']=0
    az=[20.]
    def L1(): az[0]+=1.2; bakis((0,0,.2),2.3,az[0],36)
    yield from graf('Gul_Yapragi',5,L1)
    # altın tel: ışıma gücü artar
    goster('Tel'); m=bpy.data.materials['Altin_Tel']; b=m.node_tree.nodes['Principled BSDF']; az[0]=8; bakis((0,0,1.55),5.2,8,8); b.inputs['Emission Strength'].default_value=0; yield
    with ctx(ne): bpy.ops.node.select_all(action='SELECT'); bpy.ops.node.view_all()
    x0,y0=ne.x+ne.width*.45,ne.y+ne.height*.35; isaret('Emission')
    for f in range(34): t=ez((f+1)/34); b.inputs['Emission Strength'].default_value=2.4*t; az[0]+=.8; bakis((0,0,1.55),5.2,az[0],8); S['x'],S['y']=x0+150*t,y0+14*math.sin(f); S['b']=f%7<5; yield
    S['b']=0; goster('Tas_Doseme'); az[0]=-20
    def L3(): az[0]+=.5; bakis((0,-1,0),6.,az[0],24)
    L3(); yield from graf('Islak_Tas',4,L3)
    goster(N.AD['gulsuyu']); az[0]=-24
    def L4(): az[0]+=1.; bakis((0,0,1.02),4.7,az[0],7)
    L4(); yield from graf('Etiket_Yagli_Gul_Suyu',7,L4,10)
basla(g)
