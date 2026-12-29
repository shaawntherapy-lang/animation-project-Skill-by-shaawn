import sys; sys.path.insert(0,'/home/user/isblender'); from motor import *
def g():
    ortak(dag=1,deg=1,agac=1); M.canlandir(240); bpy.context.scene.frame_end=240; golge(); C=bpy.data.objects['Su_Carki']; c=(M.WX+.2,M.WY,M.WZ+.2); bakis(c,5.6,-24,12); S['x'],S['y']=500,800; sec(C); yield
    alan().spaces.active.overlay.show_outline_selected=False; v=alan()
    with ctx(v): bpy.ops.screen.area_split(direction='HORIZONTAL',factor=.36)
    ge=min([a for a in W.screen.areas if a.type=='VIEW_3D'],key=lambda a:a.y); ge.type='GRAPH_EDITOR'; yield; yield
    fc=[f for act in bpy.data.actions if 'Carki' in act.name for l in act.layers for st in l.strips for cb in st.channelbags for f in cb.fcurves][0]; yield from mv(*px(c),5); yield from tus('I','I',n=3)
    son=fc.keyframe_points[-1].co.y
    for k,(fr,q) in enumerate(((60,.12),(120,.45),(180,.80))):
        bpy.context.scene.frame_set(fr); p=fc.keyframe_points.insert(fr,son*fr/240); p.interpolation='BEZIER'; fc.update(); isaret('I')
        with ctx(ge): bpy.ops.graph.view_all()
        r=bolge(ge)
        for i in range(7): t=ez((i+1)/7); p=[z for z in fc.keyframe_points if abs(z.co.x-fr)<.5][0]; p.co.y=son*(fr/240+(q-fr/240)*t); p.handle_left.y=p.handle_right.y=p.co.y; fc.update(); a=r.view2d.view_to_region(fr,math.degrees(p.co.y),clip=True); S['x'],S['y']=r.x+a[0]%5000,r.y+a[1]%5000; S['b']=1; yield
        S['b']=0
    r=bolge(ge); n=46; isaret('Space')
    for f in range(n):
        fr=1+int(238*((f+1)/n)); bpy.context.scene.frame_set(fr); a=r.view2d.view_to_region(fr,0,clip=False); S['x'],S['y']=min(r.x+a[0],r.x+r.width-10),r.y+r.height-14; S['b']=1; bakis(c,5.6-.9*ez((f+1)/n),-24+22*ez((f+1)/n),12); yield
    S['b']=0
basla(g)
