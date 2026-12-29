import sys; sys.path.insert(0,'/home/user/marka3d'); from motor import *; import sahne2 as N
def g():   # tüm sahne, kamera, canlı ışık
    sil(); N.temel(); golge('SOLID','TEXTURE',cavity=False); b0=((0,3,1.2),22,-30,22); b1=((0,1,1.4),14,-6,11); bakis(*b0); S['x'],S['y']=500,700; yield
    yield from gez(b0,b1,46,lambda i,t:(S.__setitem__('b',i%4<2),S.__setitem__('x',S['x']+rng.uniform(-14,14)))); S['b']=0
    M.render_ayar(); c=N.kamera(); c.location=(0,-12.2,2.8); sec(c); isaret('Numpad 0'); R3().view_perspective='CAMERA'; R3().view_camera_zoom=22; sp=alan().spaces.active; sp.overlay.show_stats=False; yield from bekle(4); yield from tik(); isaret('N'); yield from mv(S['x']+140,S['y']+80,4); yield from tik()
    N.gok(); s=N.isik(); bpy.context.scene.view_settings.view_transform='Standard'; e1=(74,152); e0=(50,60); N.ucan(); bpy.context.scene.frame_set(75)
    yield from tus('Z','Z',n=3); yield from mv(S['x']+90,S['y']+60,2); yield from tus('ESC','Esc',n=1); h=sp.shading; sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.preview_samples=10; sc.cycles.use_preview_denoising=True; sc.cycles.preview_denoiser='OPENIMAGEDENOISE'; sc.cycles.max_bounces=3; S['w']=float(os.environ.get('BK','2.6')); h.type='RENDERED'; sp.overlay.show_overlays=False; sec(s); isaret('R'); R3().view_perspective='CAMERA'
    a=bpy.data.objects['Dolgu']; g1=a.data.energy; T=44; x0,y0=S['x'],S['y']
    for f in range(T):
        k=ez((f+1)/T); s.rotation_euler=(math.radians(ara(e0[0],e1[0],k)),0,math.radians(ara(e0[1],e1[1],k))); a.data.energy=g1*(.05+.95*k); S['x'],S['y']=x0+220*math.sin(k*5),y0+160*math.cos(k*5)-160; S['b']=f%5<3; (isaret('R' if f%20 else 'G') if f%10==0 else None); yield
    S['b']=0; yield from bekle(4)
basla(g)
