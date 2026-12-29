import bpy,sys,os,json,math,random,subprocess,ctypes
sys.path.insert(0,'/home/user/isblender')
import numpy as np, model as M
from mathutils import Vector,Quaternion,Euler,Matrix
from bpy_extras.view3d_utils import location_3d_to_region_2d as l2r
A=sys.argv[sys.argv.index('--')+1:]; BOL=A[0]; ADIM=int(A[1]) if len(A)>1 else 1; SON=int(A[2]) if len(A)>2 else 10**9
OUT=f'/home/user/isblender/f/{BOL}'; os.makedirs(OUT,exist_ok=True)
P=bpy.context.preferences; P.view.ui_scale=1.2; P.view.show_splash=False; P.view.smooth_view=0; P.view.show_statusbar_stats=True; P.view.show_developer_ui=False; P.edit.use_global_undo=False; P.system.viewport_aa='FXAA'
W=bpy.context.window_manager.windows[0]; rng=random.Random(hash(BOL)%999 if False else sum(map(ord,BOL)))
S=dict(x=560,y=720,b=0,k='',log=[],n=0,g=None,ph=0,bas=0,tus='')
def ev(t,v,**k): W.event_simulate(t,v,x=int(S['x']),y=int(S['y']),**k)
def alan(t='VIEW_3D'): 
    a=[a for a in W.screen.areas if a.type==t]; return max(a,key=lambda a:a.width*a.height) if a else None
def bolge(a,t='WINDOW'): return next(r for r in a.regions if r.type==t)
def ctx(a=None): a=a or alan(); return bpy.context.temp_override(window=W,screen=W.screen,area=a,region=bolge(a))
def R3(): return alan().spaces.active.region_3d
def px(p):
    a=alan(); r=bolge(a); q=l2r(r,R3(),Vector(p)); 
    if q is None: return S['x'],S['y']
    return min(max(r.x+q.x,r.x+60),r.x+r.width-20),min(max(r.y+q.y,r.y+20),r.y+r.height-60)
def bakis(loc,dist,az,el,lens=50):
    r=R3(); sp=alan().spaces.active; sp.lens=lens; sp.clip_end=2000; r.view_perspective='PERSP'; r.view_location=loc; r.view_distance=dist; a,e=math.radians(az),math.radians(el); r.view_rotation=Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e))).to_track_quat('Z','Y'); r.update()
def ez(t): return t*t*(3-2*t)
def ara(a,b,t): return tuple(p+(q-p)*t for p,q in zip(a,b)) if hasattr(a,'__len__') else a+(b-a)*t
def gez(b0,b1,n,ek=None):
    """bakışı b0'dan b1'e taşır; ek(i,t) aynı anda çalışır"""
    for i in range(n): t=ez((i+1)/n); bakis(*[ara(p,q,t) for p,q in zip(b0,b1)]); (ek(i,(i+1)/n) if ek else None); yield
# --- el hareketleri (gerçek olay) ---
def mv(x,y,n=5):
    x0,y0=S['x'],S['y']; d=math.hypot(x-x0,y-y0); c=rng.uniform(-.12,.12)*d; nx,ny=(-(y-y0)/(d+1),(x-x0)/(d+1))
    for i in range(n): t=ez((i+1)/n); q=c*math.sin(math.pi*t); S['x']=x0+(x-x0)*t+nx*q+(rng.uniform(-1.5,1.5) if i<n-1 else 0); S['y']=y0+(y-y0)*t+ny*q+(rng.uniform(-1.5,1.5) if i<n-1 else 0); yield
def bekle(n):
    for i in range(n): S['x']+=rng.uniform(-.6,.6); S['y']+=rng.uniform(-.6,.6); yield
def tik(b='LEFTMOUSE',**k):
    S['b']=1; ev(b,'PRESS',**k); yield; S['b']=0; ev(b,'RELEASE',**k); yield
def tus(k,ad=None,uni=None,n=2,**m):
    ek=''.join(a+' ' for a,v in (('Ctrl','ctrl'),('Shift','shift'),('Alt','alt')) if m.get(v)); S['tus']=(ek+(ad or k.title())).strip(); S['bas']=S['n']
    ev(k,'PRESS',**({'unicode':uni} if uni else {}),**m); ev(k,'RELEASE',**m)
    for i in range(n): yield
SAY=dict(zip('0123456789',('ZERO','ONE','TWO','THREE','FOUR','FIVE','SIX','SEVEN','EIGHT','NINE'))); SAY.update({'.':'PERIOD','-':'MINUS',' ':'SPACE'})
def yaz(s,n=1):
    for c in s: S['tus']=(S['tus']+c)[-14:]; S['bas']=S['n']; k=SAY.get(c,c.upper()); ev(k,'PRESS',unicode=c); ev(k,'RELEASE'); yield from bekle(n)
def surukle(b,x,y,n,**k):
    ev(b,'PRESS',**k); S['b']=2 if b=='MIDDLEMOUSE' else 1; yield; yield from mv(x,y,n); ev(b,'RELEASE',**k); S['b']=0; yield
def ekle(ad,uni_ara):
    yield from tus('A','A',shift=True,n=3); yield from yaz(uni_ara); yield from bekle(2); yield from tus('RET','Enter',n=2)
def sil():
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
def sec(o,tek=True):
    if tek:
        for q in list(bpy.data.objects):
            if q.name in bpy.context.view_layer.objects: q.select_set(False)
    bpy.context.view_layer.update(); o.select_set(True); bpy.context.view_layer.objects.active=o
def degis(o,V,F,uv=None,smooth=None):
    m=o.data; m.clear_geometry(); m.from_pydata([tuple(v) for v in V],[],[tuple(f) for f in F])
    if smooth: m.polygons.foreach_set('use_smooth',[True]*len(m.polygons))
    m.update()
def golge(tip='SOLID',renk='MATERIAL',tel=False,cavity=True):
    s=alan().spaces.active; h=s.shading; h.type=tip; s.overlay.show_stats=True; s.overlay.show_wireframes=tel; s.overlay.wireframe_threshold=1.
    if tip=='SOLID': h.light='STUDIO'; h.color_type=renk; h.show_cavity=cavity; h.cavity_type='BOTH'; h.show_shadows=False; h.show_object_outline=cavity
# --- X11 yakalama ---
X=ctypes.CDLL('libX11.so.6'); X.XOpenDisplay.restype=ctypes.c_void_p; X.XDefaultRootWindow.restype=ctypes.c_ulong; X.XDefaultRootWindow.argtypes=[ctypes.c_void_p]; X.XGetImage.restype=ctypes.POINTER(ctypes.c_int*40); X.XGetImage.argtypes=[ctypes.c_void_p,ctypes.c_ulong,ctypes.c_int,ctypes.c_int,ctypes.c_uint,ctypes.c_uint,ctypes.c_ulong,ctypes.c_int]; X.XDestroyImage.argtypes=[ctypes.c_void_p]
DP=X.XOpenDisplay(None); RT=X.XDefaultRootWindow(DP); FF=None
def yakala():
    global FF
    w,h=W.width,W.height; im=X.XGetImage(DP,RT,0,0,w,h,0xffffffff,2); d=ctypes.cast(ctypes.addressof(im.contents)+16,ctypes.POINTER(ctypes.c_void_p))[0]; buf=ctypes.string_at(d,w*h*4); X.XDestroyImage(im)
    if FF is None: FF=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s',f'{w}x{h}','-r','60','-i','-','-c:v','libx264','-preset','ultrafast','-qp','0','-threads','2',f'{OUT}/v.mkv'],stdin=subprocess.PIPE)
    FF.stdin.write(buf)
import time; T0=time.time()
def adim():
    try:
        if S['ph']==0:
            try: next(S['g'])
            except StopIteration: return bitir()
            ev('MOUSEMOVE','NOTHING'); S['ph']=1; return .004
        if S['ph']==1:
            if S['n']%ADIM==0:
                for a in W.screen.areas: a.tag_redraw()
                S['ph']=2; return S.get('w',.012) 
            S['ph']=2
        if S['n']%ADIM==0: yakala()
        S['log'].append([round(S['x'],1),round(S['y'],1),S['b'],S['tus'] if S['n']-S['bas']<12 else '',S['n']-S['bas']]); S['n']+=1; S['ph']=0
        if S['n']>=SON: return bitir()
        return .001
    except Exception:
        import traceback; traceback.print_exc(); return bitir()
def bitir():
    json.dump(S['log'],open(f'{OUT}/log.json','w'))
    if FF: FF.stdin.close(); FF.wait()
    print('BITTI',BOL,S['n'],round(time.time()-T0,1),flush=True); os._exit(0)
def basla(gen,once=None):
    def f():
        if once: once()
        S['g']=gen(); bpy.app.timers.register(adim,first_interval=.3); return None
    bpy.app.timers.register(f,first_interval=1.)
def ortak(dag=1,zem=1,dere=1,tarla=0,deg=0,agac=0,sahne=0,paket=0,isik=0):
    """önceki bölümlerde kurulan parçalar"""
    sil(); K=None
    ah=M.dokulu('Eski_Ahsap',(.20,.12,.06),(.40,.26,.14),6,.8,.5); ks=M.dokulu('Kesme_Tas',(.42,.33,.23),(.70,.58,.42),4,.9,.5)
    if dag: M.dag()
    if zem: M.zemin()
    if dere: M.dere(); M.cakil()
    if tarla: K=[M.basak(f'Kaynak_{i}',i+1,link=False) for i in range(3)]; M.tarla_ekle(M.tarla_yerleri()[:tarla],K,M.koleksiyon('Tarla'))
    if deg:
        V,F=M.birlestir([('t',*M.tas_sirasi(k)) for k in range(12)]); M.mesh('Degirmen_Duvar',V,F,smooth=False,mat=ks); V,F=M.birlestir([('p',*M.cati_parca(k)) for k in range(16)]); M.mesh('Cati',V,F,smooth=False,mat=ah); M.mesh('Alinlik',*M.alinlik(),smooth=False,mat=ks); M.mesh('Pencere',*M.pencere(),smooth=False,mat=ah); M.mesh('Oluk',*M.oluk(),smooth=False,mat=ah); V,F=M.birlestir(M.carki_parcalari()); o=M.mesh('Su_Carki',V,F,smooth=False,mat=ah); o.location=(M.WX,M.WY,M.WZ); M.selale()
    if agac: L=M.agac_dallari(); M.mesh('Ceviz_Agaci',*M.agac_mesh(L),mat=ah); v,f,u=M.yapraklar(L); M.mesh('Yapraklar',v,f,uv=u,mat=M.mat_yaprak())
    if paket: M.paket()
    if sahne: M.tas_altlik(); M.taneler(); M.demet(M.basak('Demet_Kaynak',7,link=False)); M.ot()
    if isik: M.dunya(); M.gunes(); M.kamera(); M.canlandir()
    bpy.context.view_layer.update(); [o.select_set(False) for o in bpy.context.view_layer.objects if o]
def isaret(t): S['tus']=t; S['bas']=S['n']
