import sys; sys.path.insert(0,'/home/user/isblender'); from motor import *
def g():
    M.hepsi(); sc=bpy.context.scene; M.render_ayar(spp=64,yuzde=60); sc.frame_set(1); P.view.render_display_type='SCREEN'; golge('SOLID','TEXTURE',cavity=False); R3().view_perspective='CAMERA'; R3().view_camera_zoom=22; S['x'],S['y']=600,700; yield; yield
    yield from mv(141,1429,5); yield from tik(); yield from bekle(5); yield from tus('ESC','Esc',n=1); isaret('F12')
    with ctx(): bpy.ops.render.render('INVOKE_DEFAULT')
    for f in range(80):
        time.sleep(float(os.environ.get('ARA','.35'))); isaret('F12') if f<8 else None; S['x']+=math.sin(f*.2)*3; S['y']-=2; yield
basla(g)
