import sys; sys.path.insert(0,'/home/user/marka3d'); from motor import *; import sahne2 as N
def g():
    N.hepsi(); sc=bpy.context.scene; c=sc.camera; c.location=(0,-14.6,3.05); M.render_ayar(spp=32,yuzde=60); sc.frame_set(75); P.view.render_display_type='SCREEN'; golge('SOLID','TEXTURE',cavity=False); R3().view_perspective='CAMERA'; R3().view_camera_zoom=22; S['x'],S['y']=600,700; yield; yield
    yield from mv(141,1429,5); yield from tik(); yield from bekle(4); yield from tus('ESC','Esc',n=1); isaret('F12')
    with ctx(): bpy.ops.render.render('INVOKE_DEFAULT')
    for f in range(84):
        time.sleep(float(os.environ.get('ARA','.5'))); isaret('F12') if f<8 else None; S['x']+=math.sin(f*.2)*4; S['y']-=2; S['b']=f%6<2; yield
basla(g)
