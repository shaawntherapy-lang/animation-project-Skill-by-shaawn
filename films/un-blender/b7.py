import sys; sys.path.insert(0,'/home/user/isblender'); from motor import *
def g():
    ortak(dag=1,tarla=2600,deg=1,agac=1,paket=1); golge('SOLID','TEXTURE',cavity=False); b0=((0,1,1.2),12,-34,20); b1=((0,1,1.4),9,-8,12); bakis(*b0); S['x'],S['y']=500,700; yield
    t=M.tas_altlik(); sec(t); isaret('Shift A'); yield from mv(*px((1.6,-.6,0)),5); q=M.taneler(); sec(q); yield from mv(*px((1.2,-.6,.1)),5)
    for i,d in enumerate(M.demet(M.basak('Demet_Kaynak',7,link=False))): sec(d); (isaret('Shift D') if i%2==0 else None); yield from mv(*px((-.9+.2*i,-.9,.1)),2)
    o=M.ot(); sec(o); yield from bekle(3); yield from gez(b0,b1,10)
    M.render_ayar(); c=M.kamera(); sec(c); yield from tus('NUMPAD_0','Numpad 0',n=2) if False else bekle(1); isaret('Numpad 0'); R3().view_perspective='CAMERA'; R3().view_camera_zoom=22; sp=alan().spaces.active; sp.overlay.show_stats=False; yield from bekle(5)
    M.dunya(); s=M.gunes(); s.rotation_euler=(math.radians(72),0,math.radians(60)); bpy.context.scene.view_settings.view_transform='Standard'; M.isima(); M.toz()
    yield from tus('Z','Z',n=4); yield from mv(S['x']+90,S['y']+60,2); yield from tus('ESC','Esc',n=1); h=sp.shading; sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.preview_samples=12; sc.cycles.use_preview_denoising=False; sc.cycles.max_bounces=3; S['w']=float(os.environ.get('BK','2.2')); h.type='RENDERED'; sp.overlay.show_overlays=False; sec(s); isaret('R'); R3().view_perspective='CAMERA'
    e0=(72,60);e1=(52,-48); n=30; S['b']=0; x0,y0=S['x'],S['y']
    for f in range(n):
        k=ez((f+1)/n); s.rotation_euler=(math.radians(ara(e0[0],e1[0],k)),0,math.radians(ara(e0[1],e1[1],k))); S['x'],S['y']=x0+220*math.sin(k*3),y0+160*math.cos(k*3)-160; yield
    yield from bekle(6)
basla(g)
