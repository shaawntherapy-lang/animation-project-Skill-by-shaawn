import sys; sys.path.insert(0,'/home/user/isblender'); from motor import *
def g():
    ortak(dag=1,zem=1,dere=1,agac=0,paket=1); wb=M.basak(); wb.location=(0,0,0); O=bpy.data.objects; hep=['Un_Paketi','Erciyes','Toprak','Dere','Dere_Taslari','Basak']; M.dunya(); s=M.gunes()
    def goster(*a):
        bpy.context.view_layer.update()
        for n in hep: O[n].hide_set(n not in a)
        sec(O[a[0]])
    goster('Un_Paketi'); golge('SOLID','TEXTURE'); bakis((0,0,1.2),4.6,-20,8); S['x'],S['y']=500,800; yield
    v=alan(); yield from mv(v.x+300,v.y+6,4)
    with ctx(v): bpy.ops.screen.area_split(direction='HORIZONTAL',factor=.47)
    v3=[a for a in W.screen.areas if a.type=='VIEW_3D']; alt=min(v3,key=lambda a:a.y); alt.type='NODE_EDITOR'; alt.ui_type='ShaderNodeTree'; ne=alt; yield; yield
    ne.spaces.active.show_region_ui=False; golge('MATERIAL'); alan().spaces.active.shading.use_scene_lights=True; alan().spaces.active.shading.use_scene_world=False; bpy.context.scene.view_settings.view_transform='Standard'; alan().spaces.active.overlay.show_outline_selected=False; s.data.energy=1.0; O['Dolgu'].hide_set(True); alan().spaces.active.overlay.show_stats=False
    def graf(ad,hiz,look):
        m=bpy.data.materials[ad]; T=m.node_tree; N=[n for n in T.nodes if n.bl_idname not in('ShaderNodeOutputMaterial','ShaderNodeBsdfPrincipled')]; N.sort(key=lambda n:n.location.x if ad!='Erciyes_Kaya' else n.location.x); yer={n.name:tuple(n.location) for n in N}
        LK=[(l.from_node.name,l.from_socket.identifier,l.to_node.name,l.to_socket.identifier) for l in T.links]
        with ctx(ne): bpy.ops.node.select_all(action='SELECT'); bpy.ops.node.view_all()
        yield
        with ctx(ne): bpy.ops.view2d.zoom_in(zoomfacx=.16,zoomfacy=.16)
        yield
        T.links.clear()
        for n in N: n.location=(yer[n.name][0],-6000)
        def bag(q):
            a,b=T.nodes[q[0]],T.nodes[q[2]]; T.links.new(next(s for s in a.outputs if s.identifier==q[1]),next(s for s in b.inputs if s.identifier==q[3]))
        kur={n.name for n in T.nodes}-{n.name for n in N}; [bag(q) for q in LK if q[0] in kur and q[2] in kur]; r=bolge(ne); v2=r.view2d; ot=next(n for n in T.nodes if n.bl_idname=='ShaderNodeOutputMaterial'); bs=next(n for n in T.nodes if n.bl_idname=='ShaderNodeBsdfPrincipled'); (None if ot.inputs[0].is_linked else T.links.new(bs.outputs[0],ot.inputs[0]))
        def np(x,y): p=v2.view_to_region(x*1.2,y*1.2,clip=False); return min(max(r.x+p[0],r.x+30),r.x+r.width-20),min(max(r.y+p[1],r.y+30),r.y+r.height-20)
        tot=len(N)
        for k,n in enumerate(N[::-1] if ad!='Erciyes_Kaya' else N):
            for q in T.nodes: q.select=False
            n.select=True; T.nodes.active=n; x,y=yer[n.name]; sx,sy=x-rng.uniform(60,160),y-rng.uniform(80,220); (isaret('Shift A') if k%2==0 else None)
            for f in range(hiz):
                t=ez((f+1)/hiz); n.location=(sx+(x-sx)*t,sy+(y-sy)*t); S['x'],S['y']=np(n.location.x+40,n.location.y-10); S['b']=1; look(); yield
            S['b']=0; kur.add(n.name)
            for q in LK:
                if q[0] in kur and q[2] in kur and n.name in(q[0],q[2]): bag(q)
            S['x'],S['y']=np(x+140,y-40); yield
        yield from bekle(12)
    az=[-20.]
    def L1(): az[0]+=1.1; bakis((0,0,1.2),4.6,az[0],8)
    yield from graf('Paket_Etiket',6,L1)
    goster('Erciyes'); 
    def L2(): az[0]+=.35; bakis((0,64,6),58,az[0],10)
    az[0]=-14; L2(); yield from graf('Erciyes_Kaya',2,L2)
    goster('Dere','Dere_Taslari','Toprak'); az[0]=-24
    def L3(): az[0]+=.5; bakis((-1.4,3,-.3),7,az[0],22)
    L3(); yield from graf('Dere_Suyu',4,L3)
    goster('Basak'); az[0]=30
    def L4(): az[0]+=2; bakis((0,0,1.62),1.3,az[0],6)
    L4(); yield from graf('Bugday_Altin',4,L4)
basla(g)
