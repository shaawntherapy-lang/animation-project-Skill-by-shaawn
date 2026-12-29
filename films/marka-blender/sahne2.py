"""Doğanın Senfonisi, Blender sahnesi: gül, altın tel, gül ağacı, çay ve gül sıraları, dokuz ürün."""
import bpy, math, random
import numpy as np
from mathutils import Vector, Matrix, Euler, noise
import model as M
H='/home/user/marka3d/'; TAU=2*math.pi
# ---------- gül ----------
def petal(k,n=34,nu=9,nv=8,boy=1.):
    s=k/(n-1); r=random.Random(100+k); th=k*2.39996+r.uniform(-.15,.15); V=[];F=[]
    yar=1.30-.50*s; r0=.030+.11*s; ac=.05+.40*s**1.15; hz=.66-.20*s; kv=.03+.16*s**1.2
    for j in range(nv+1):
        v0=j/nv
        for i in range(nu+1):
            u=i/nu*2-1; v=v0*(1-.24*abs(u)**2.6); w=yar*(.42+.58*math.sin(math.pi*min(.5,.10+.62*v0))); a=th+u*w; q=max(0,v-.55)/.45
            R=r0+ac*math.sin(min(1.,v)*1.45)**1.1+kv*q**1.8*1.25+.05*s*u*u*v+.008*math.sin(4*u+k)*v; z=hz*v**.9-kv*1.15*q**2.3*(1+.35*u*u)-.09*s*s*v+.010*math.sin(3*u+2*k)*v*s
            V.append((R*math.cos(a)*boy,R*math.sin(a)*boy,z*boy))
    for j in range(nv):
        for i in range(nu): a=j*(nu+1)+i; F.append((a,a+1,a+nu+2,a+nu+1))
    return np.array(V),F
def mat_gul():
    m=bpy.data.materials.get('Gul_Yapragi')
    if m: return m
    m=M.dokulu('Gul_Yapragi',(.62,.07,.20),(.90,.30,.42),3.2,.45,.12); b=m.node_tree.nodes['Principled BSDF']; b.inputs['Subsurface Weight'].default_value=.12; b.inputs['Sheen Weight'].default_value=.35; m.diffuse_color=(.88,.28,.42,1); return m
def mat_yesil(): return M.dokulu('Cay_Yapragi',(.035,.10,.018),(.16,.30,.05),5.,.55,.7)
def mat_dal(): return M.dokulu('Gul_Dali',(.09,.06,.025),(.20,.14,.05),9,.8,.5)
def canak():
    P=[]
    for k in range(5):
        a=k*TAU/5; V=[];F=[]
        for j in range(7):
            v=j/6; w=.10*math.sin(math.pi*min(1,.25+.75*v)); c=np.array([math.cos(a),math.sin(a)]); q=np.array([-c[1],c[0]]); R=.04+.36*v; z=-.02-.16*v+.10*v*v
            for d in(-1,1): p=c*R+q*d*w; V.append((p[0],p[1],z))
        for j in range(6): F.append((2*j,2*j+1,2*j+3,2*j+2))
        P.append(('c',np.array(V),F))
    V=[];F=[]
    for j in range(9):
        for i in range(8): a=i*TAU/8; V.append((.026*math.cos(a)+.05*math.sin(j*.4),.026*math.sin(a),-.02-j*.16))
    for j in range(8):
        for i in range(8): F.append((j*8+i,j*8+(i+1)%8,(j+1)*8+(i+1)%8,(j+1)*8+i))
    P.append(('s',np.array(V),F)); return P
def gul(ad='Gul',n=34,boy=1.,link=True,nu=9,nv=8): V,F=M.birlestir([('p',*petal(k,n,nu,nv,boy)) for k in range(n)]); return M.mesh(ad,V,F,mat=mat_gul(),link=link)
# ---------- altın tel ----------
def mat_tel(g=4.2,ad='Altin_Tel'):
    m=bpy.data.materials.get(ad)
    if m: return m
    m=M.mal(ad,(1,.62,.18),.25,Metallic=1.,Emission_Color=(1,.58,.17,1),Emission_Strength=g); m.diffuse_color=(1,.72,.22,1); return m
RR=2.62
def yol(tip,n=260,ph=0.):
    s=np.linspace(0,1,n)
    if tip=='dugum': a=s*TAU; return np.stack([1.15*np.sin(7*a+.4)*(.65+.35*np.cos(3*a)),.55*np.sin(5*a+1.1+ph),1.55+1.05*np.sin(6*a+2.2)*(.7+.3*np.sin(4*a))],1)
    if tip=='duz': x=(s-.5)*7; return np.stack([x,0*x,1.55+.16*np.sin(x*3.1-ph*3)*np.exp(-(x/2.2)**2)+.05*np.sin(x*9+ph*5)*np.exp(-(x/1.6)**2)],1)
    a=-.5*math.pi+s*TAU*3; q=(s-.5); r=RR+.075*np.sin(3*a/3*2+1)+.09*q; return np.stack([r*np.cos(a),r*np.sin(a),.05+.035*np.sin(5*a+ph*4+s*9)+.05*np.sin(2*a+s*20)+.03],1)
def tel(P,ad='Altin_Tel',kal=.017,mat=True):
    o=bpy.data.objects.get(ad)
    if o is None or len(o.data.splines[0].points)!=len(P):
        if o: bpy.data.objects.remove(o)
        c=bpy.data.curves.new(ad,'CURVE'); c.dimensions='3D'; c.bevel_depth=kal; c.bevel_resolution=2; sp=c.splines.new('POLY'); sp.points.add(len(P)-1); o=bpy.data.objects.new(ad,c); bpy.context.scene.collection.objects.link(o)
        if mat: c.materials.append(mat_tel())
    q=np.ones((len(P),4),np.float32); q[:,:3]=P; o.data.splines[0].points.foreach_set('co',q.ravel()); o.data.update_tag(); return o
# ---------- gül ağacı ----------
AX,AY=-2.35,7.6
def agac_L():
    L=M.agac_dallari(seed=11,derin=6); T=Vector((2.75,9,-.35)); D=Vector((AX,AY,-.1)); S=.98
    f=lambda p:Vector((-(p-T).x*S,(p-T).y*S,(p-T).z*S))+D
    return [(k,f(p),f(q),a*.20+.007,b*.20+.007) for k,p,q,a,b in L]
def agac_guller(L,oran=1.,seed=3,kay=None):
    r=random.Random(seed); uc=[b for b in L if b[0]>=5]; r.shuffle(uc); O=[]
    kay=kay or gul('Gul_Kaynak',14,1.,False,5,4)
    for b in uc[:int(len(uc)*oran)]:
        o=bpy.data.objects.new('Dal_Gulu',kay.data); s=r.uniform(.13,.23); o.location=b[2]; o.scale=(s,s,s); o.rotation_euler=(r.uniform(-.9,1.3),r.uniform(-.8,.8),r.uniform(0,6)); bpy.context.scene.collection.objects.link(o); O.append(o)
    return O
# ---------- arazi ----------
def arazi_z(x,y):
    k=max(0,y-4.2); return -.02+ -.25*(1 if y>4.2 else 0)*min(1,k)+ .052*k+.020*max(0,abs(x)-.8)*k**.8*(1.15 if x>0 else .9)+.35*math.sin(x*.42+.6)*math.sin(y*.21)*min(1,k/5)
def arazi(duz=0.):
    n,m=110,100; X=np.linspace(-24,24,n); Y=4.1+np.linspace(0,1,m)**1.35*27; V=[(x,y,arazi_z(x,y)*(1-duz)) for y in Y for x in X]; F=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(m-1) for i in range(n-1)]
    return M.mesh('Tepeler',V,F,mat=M.dokulu('Toprak_Yol',(.09,.075,.03),(.22,.18,.075),1.6,.95,.6))
def sira(k,yan):
    """k. çay (yan=1) ya da gül (yan=-1) sırası: kıvrılan çit"""
    r=random.Random(k*7+yan); y0=5.1+k*.86+k*k*.018; n=int(90+k*3); V=[];F=[]; m=9; W=.31+.006*k
    for i in range(n+1):
        x=yan*(.35+i/n*(6.+.95*k)); y=y0+.34*abs(x)*(.55+.30*math.sin(k*.5))+.50*math.sin(x*.55+k*.35); z=arazi_z(x,y)
        for j in range(m):
            a=math.pi*j/(m-1); d=1+.30*noise.noise(Vector((x*3.1,y*3.1,j*.9+k)))+.18*noise.noise(Vector((x*8,y*8,j*2.)))
            V.append((x,y-W*math.cos(a)*d,z-.06+W*1.25*math.sin(a)*d))
    for i in range(n):
        for j in range(m-1): a=i*m+j; F.append((a,a+1,a+m+1,a+m) if yan>0 else (a,a+m,a+m+1,a+1))
    return np.array(V),F
NS=19
def cay_yapraklari(n=15000,seed=2):
    r=random.Random(seed); V=[];F=[];U=[]; S=[(sira(k,y)[0],y) for k in range(11) for y in(1,-1)]
    for i in range(n):
        q,_=S[int(len(S)*r.random()**1.5)]; p=Vector(q[r.randrange(len(q)//9)*9+r.randrange(1,8)]); s=r.uniform(.045,.10); E=Euler((r.uniform(-.9,.9),r.uniform(-.9,.9),r.uniform(0,6.3))).to_matrix(); k=len(V)
        for x,y in((-.5,0),(.5,0),(.5,1),(-.5,1)): V.append(p+E@Vector((x*s*.8,y*s*1.5,y*s*.6))); U.append((x+.5,y))
        F.append((k,k+1,k+2,k+3))
    m=M.mat_yaprak(); m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.13,.27,.045,1); return M.mesh('Cay_Filizi',V,F,uv=U,mat=m)
def tarla_gulleri(n=620,seed=5):
    r=random.Random(seed); kay=gul('Gul_Kaynak2',12,1.,False,4,3); c=M.koleksiyon('Gul_Tarlasi'); S=[sira(k,-1)[0] for k in range(12)]
    for i in range(n):
        q=S[int(len(S)*r.random()**1.35)]; p=q[r.randrange(len(q)//9)*9+r.randrange(1,7)]; o=bpy.data.objects.new('Tarla_Gulu',kay.data); s=r.uniform(.075,.14); o.location=p; o.scale=(s,s,s); o.rotation_euler=(r.uniform(.2,1.3),r.uniform(-.5,.5),r.uniform(-.8,.8)); c.objects.link(o)
def mat_tas():
    m=M.dokulu('Islak_Tas',(.020,.021,.024),(.060,.060,.064),2.2,.30,.45); m.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.6; return m
def doseme():
    r=random.Random(9); P=[]; y=-9.5; j=0
    while y<4.4:
        d=r.uniform(1.0,1.5); x=-6.5-(.7 if j%2 else 0)
        while x<6.5:
            w=r.uniform(1.4,2.3); v,f=M.kutu(x+w/2,y+d/2,-.15,w-.035,d-.035,.30,r,.012); v[:,2]+=r.uniform(-.008,.008); P.append(('t',v,f)); x+=w
        y+=d; j+=1
    return P
def dose(P=None): V,F=M.birlestir(P or doseme()); o=M.mesh('Tas_Doseme',V,F,smooth=False,mat=mat_tas()); b=o.modifiers.new('Pah','BEVEL'); b.width=.018; b.segments=2; return o
# ---------- ürünler: gerçek fotoğrafın silueti döndürülür, etiket önden giydirilir ----------
UR={'gulsuyu':(1.17,.35,2.02,.72),'toner':(-2.02,.40,1.86,1.),'kopuk':(-1.18,.30,1.95,.55),'serum':(2.02,.55,1.60,1.),'ampul':(1.62,-.78,1.16,1.),'gulyagi':(.52,-1.02,.86,1.),'krem':(-.58,-1.05,.66,1.),'goz':(-1.52,-.72,1.22,.6)}
AD={'gulsuyu':'Yagli_Gul_Suyu','toner':'Green_Calming_Toner','kopuk':'Jeju_Foam_Cleanser','serum':'Vitamin_C_Serum','ampul':'Hyaluronic_Ampoule','gulyagi':'Gul_Yagi','krem':'Ceramide_Cream','goz':'Peptide_Eye_Cream'}
Z=None
def mat_urun(n):
    ad='Etiket_'+AD[n]; m=bpy.data.materials.get(ad)
    if m: return m
    m=M.mal(ad,(.8,.8,.8),.28); b=m.node_tree.nodes['Principled BSDF']; t=M.nd(m,'ShaderNodeTexImage',-560,120); t.image=bpy.data.images.load(H+f'u/{n}_t.png',check_existing=True); t.label=AD[n]+'.png'
    e=M.nd(m,'ShaderNodeEmission',60,-260); e.inputs['Strength'].default_value=.82; x=M.nd(m,'ShaderNodeMixShader',320,0); x.inputs[0].default_value=.62; o=m.node_tree.nodes['Material Output']; o.location=(560,0)
    M.lk(m,t,'Color',b,'Base Color'); M.lk(m,t,'Color',e,'Color'); M.lk(m,b,0,x,1); M.lk(m,e,0,x,2); M.lk(m,x,0,o,0); return m
def urun_v(n,sekil=1.,nu=28,nv=64):
    """sekil 0: silindir, 1: fotoğrafın gerçek silueti"""
    global Z
    if Z is None: Z=np.load(H+'urun.npz')
    L,R=Z[n+'_L'],Z[n+'_R']; y0,y1,hh,ww=Z[n+'_s']; X,Y,h,dep=UR[n]; k=h/(y1-y0); cx=(L.min()+R.max())/2; rm=(R.max()-L.min())/2*k; V=[];U=[];F=[]
    # satırlar: siluet hızlı değiştiği yerde sık
    g=np.abs(np.gradient(R-L)); g=np.minimum(g,6)+.12; c=np.cumsum(g); c=(c-c[0])/(c[-1]-c[0]); rows=np.interp(np.linspace(0,1,nv+1),c,np.arange(len(c)))[::-1]
    for q in rows:
        a=int(round(q)); l,r=L[a],R[a]; t=1-a/(len(L)-1); xl,xr=(l-cx)*k,(r-cx)*k; xl=-rm+(xl+rm)*sekil; xr=rm+(xr-rm)*sekil; c0,rr=(xl+xr)/2,(xr-xl)/2; d=dep
        if n in('kopuk','goz'): d=dep*(1-.93*max(0,(t-.30)/.70)**1.2) if t>.30 else dep*(1+.6*(1-t/.30))
        d=min(d,1.)*(sekil)+(1-sekil)
        for i in range(nu):
            f=TAU*i/nu; ca,sa=math.cos(f),math.sin(f); V.append((c0+rr*ca,-rr*d*sa,t*h)); U.append(((l+(r-l)*(ca*.985+1)/2)/ww,1-(y0+a)/hh))
    for j in range(nv):
        for i in range(nu): a,b=j*nu+i,j*nu+(i+1)%nu; F.append((a,b,b+nu,a+nu))
    F.append(tuple(range(nu))[::-1]); F.append(tuple(nv*nu+i for i in range(nu))); return V,F,U
def urun(n,sekil=1.,yer=True):
    V,F,U=urun_v(n,sekil); o=M.mesh(AD[n],V,F,uv=U,mat=mat_urun(n)); X,Y,_,_=UR[n]
    if yer: o.location=(X,Y,0)
    return o
def un(): o=M.paket(); o.location=(0,.62,0); return o
# ---------- uçan gül yaprakları ----------
def ucan(n=46,seed=8):
    r=random.Random(seed); V,F=petal(18,34,4,4,1.); V=V-V.mean(0); m=M.mesh('Ucan_Kaynak',V,F,mat=mat_gul(),link=False); L=[]
    for i in range(n):
        o=bpy.data.objects.new('Ucan_Yaprak',m.data); s=r.uniform(.10,.17); o.scale=(s,s,s); p=Vector((r.uniform(-3.2,3.2),r.uniform(-4.5,6),r.uniform(.3,5.2))); hx,hz=r.uniform(.25,.6),r.uniform(.25,.5); w=[r.uniform(-1.6,1.6) for _ in range(3)]; e=[r.uniform(0,6) for _ in range(3)]
        for f,t in((1,-3.),(151,3.)): o.location=p+Vector((hx*t,.0,-hz*t)); o.rotation_euler=[a+b*t for a,b in zip(e,w)]; o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
        bpy.context.scene.collection.objects.link(o); L.append(o)
    dogrusal(); return L
def dogrusal():
    for act in bpy.data.actions:
        for l in act.layers:
            for st in l.strips:
                for cb in st.channelbags:
                    for fc in cb.fcurves:
                        for k in fc.keyframe_points: k.interpolation='LINEAR'
# ---------- ışık, gök, kamera ----------
def gok():
    w=M.dunya(); T=w.node_tree; r=next(n for n in T.nodes if n.bl_idname=='ShaderNodeValToRGB'); e=r.color_ramp.elements
    for q,c in zip(e,((1.,.55,.22,1),(.95,.58,.28,1),(.42,.36,.33,1),(.10,.13,.17,1))): q.color=c
    e[1].position=.07; e[2].position=.24; b=next(n for n in T.nodes if n.bl_idname=='ShaderNodeBackground'); b.inputs[1].default_value=.62; mx=next(n for n in T.nodes if n.bl_idname=='ShaderNodeMix'); mx.inputs[7].default_value=(.80,.56,.36,1); return w
def isik():
    s=M.gunes(); s.data.energy=4.2; s.data.color=(1,.66,.34); s.data.angle=.02; s.rotation_euler=(math.radians(74),0,math.radians(152)); a=bpy.data.objects['Dolgu']; a.location=(-3.8,-7.5,5.2); a.data.energy=300; a.data.size=5; a.data.color=(1,.90,.78); a.rotation_euler=(Vector((0,0,1.))-a.location).to_track_quat('-Z','Y').to_euler(); return s
def kamera():
    c=M.kamera(); c.location=(0,-14.6,3.05); c.rotation_euler=(math.radians(87.2),0,0); c.data.lens=46; c.data.dof.focus_distance=14.2; c.data.dof.aperture_fstop=1.6; return c
def temel(dag=1,ar=1,sir=1,fil=1,tg=1,ag=1,tas=1,ur=1,te=1,ucus=0):
    M.dag() if dag else 0
    if ar: arazi()
    if sir:
        for y,a in((1,'Cay_Siralari'),(-1,'Gul_Siralari')): V,F=M.birlestir([('s',*sira(k,y)) for k in range(NS)]); M.mesh(a,V,F,mat=mat_yesil())
    if fil: cay_yapraklari()
    if tg: tarla_gulleri()
    if ag: L=agac_L(); V,F=M.agac_mesh(L); M.mesh('Gul_Agaci',V,F,mat=mat_tel(1.6,'Altin_Dal')); agac_guller(L)
    if tas: dose()
    if ur: un(); [urun(n) for n in UR]
    if te: tel(yol('halka',420))
    if ucus: ucan()
def hepsi():
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    temel(ucus=1); gok(); isik(); kamera(); isima()

def isima():
    M.isima(); g=bpy.context.scene.compositing_node_group; L=[n for n in g.nodes if n.bl_idname=='CompositorNodeGlare']; L[0].inputs['Strength'].default_value=.28; L[0].inputs['Threshold'].default_value=1.0; L[1].inputs['Strength'].default_value=.05; L[1].inputs['Threshold'].default_value=1.2
