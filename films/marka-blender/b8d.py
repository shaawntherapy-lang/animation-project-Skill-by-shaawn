import sys; sys.path.insert(0,'/home/user/marka3d'); from motor import *; import sahne2 as N
def g():   # animasyon: yaprakların uçuşu ve eğriler
    sil(); N.temel(fil=0,tg=0,sir=0,ar=0); L=N.ucan(60); sc=bpy.context.scene; sc.frame_end=150; sc.frame_set(1); golge('SOLID','TEXTURE',cavity=False); c=((0,-.2,1.5),8.6,-22,10); bakis(*c); S['x'],S['y']=500,800; sec(L[3]); yield
    v=alan(); v.spaces.active.overlay.show_outline_selected=True
    print("S4",flush=True)
    with ctx(v): bpy.ops.screen.area_split(direction='HORIZONTAL',factor=.36)
    print("S5",flush=True)
    ge=min([a for a in W.screen.areas if a.type=='VIEW_3D'],key=lambda a:a.y); ge.type='GRAPH_EDITOR'; yield; yield
    print("S6",flush=True)
    act=L[3].animation_data.action; F=[f for l in act.layers for st in l.strips for cb in st.channelbags for f in cb.fcurves]; yield from mv(*px(L[3].location),4); yield from tus('I','I',n=2)
    for k,(fr,am) in enumerate(((38,.8),(75,-.9),(112,.7))):
        print("S8",flush=True)
        P=[(fc,fc.evaluate(fr)) for fc in F]; Z=[fc.keyframe_points.insert(fr,y) for fc,y in P]; [setattr(z,'interpolation','BEZIER') for z in Z]; isaret('I')
        print("S9",flush=True)
        with ctx(ge): bpy.ops.graph.view_all()
        print("S10",flush=True)
        r=bolge(ge)
        for i in range(9):
            print("S12",flush=True)
            t=ez((i+1)/9)
            for q,(fc,y) in enumerate(P): p=next(z for z in fc.keyframe_points if abs(z.co.x-fr)<.5); d=(am*(1 if q%2 else -1)*(.5 if q<3 else 1.4))*t; p.co.y=y+d; p.handle_left.y=p.handle_right.y=y+d; fc.update()
            print("S14",flush=True)
            a=r.view2d.view_to_region(fr,math.degrees(p.co.y) if q>2 else p.co.y,clip=True); S['x'],S['y']=min(r.x+a[0]%4000,r.x+r.width-20),min(r.y+a[1]%4000,r.y+r.height-20); S['b']=i%4<3; yield
        print("S15",flush=True)
        S['b']=0
    print("S16",flush=True)
    r=bolge(ge); T=62; isaret('Space'); Q=420
    for f in range(T):
        print("S18",flush=True)
        fr=1+int(149*((f+1)/T)); sc.frame_set(fr); N.tel(N.yol('halka',Q,f*.05)); a=r.view2d.view_to_region(fr,0,clip=False); S['x'],S['y']=min(max(r.x+a[0],r.x+10),r.x+r.width-10),r.y+r.height-14; S['b']=f%6<5; bakis(c[0],8.6-1.2*ez((f+1)/T),-22+30*ez((f+1)/T),10); yield
    print("S19",flush=True)
    S['b']=0
basla(g)
