"""Akkunduz un sahnesi: gerçek geometri. Her parça hem tek seferde hem adım adım kurulabilir."""
import bpy, math, random, os
import numpy as np
from mathutils import Vector, Matrix, Euler
H='/home/user/isblender/'
def mesh(name,V,F,uv=None,smooth=True,mat=None,link=True,col=None):
    m=bpy.data.meshes.new(name); m.from_pydata([tuple(v) for v in V],[],[tuple(f) for f in F])
    if uv is not None:
        l=m.uv_layers.new(name='UVMap'); idx=np.empty(len(m.loops),np.int32); m.loops.foreach_get('vertex_index',idx); l.data.foreach_set('uv',np.asarray(uv,np.float32)[idx].ravel())
    if smooth: m.polygons.foreach_set('use_smooth',[True]*len(m.polygons))
    m.update(); o=bpy.data.objects.new(name,m)
    if mat: m.materials.append(mat)
    if link: (col or bpy.context.scene.collection).objects.link(o)
    return o
def koleksiyon(ad):
    c=bpy.data.collections.get(ad)
    if not c: c=bpy.data.collections.new(ad); bpy.context.scene.collection.children.link(c)
    return c
# ---------- malzemeler ----------
def mal(ad,renk,rough=.7,**k):
    m=bpy.data.materials.get(ad)
    if m: return m
    m=bpy.data.materials.new(ad); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*renk,1); b.inputs['Roughness'].default_value=rough; m.diffuse_color=(*renk,1)
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return m
def nd(m,t,x,y,**k):
    n=m.node_tree.nodes.new(t); n.location=(x,y)
    for a,v in k.items():
        if hasattr(n,a): setattr(n,a,v)
        else: n.inputs[a].default_value=v
    return n
def lk(m,a,ao,b,bi): m.node_tree.links.new(a.outputs[ao],b.inputs[bi])
def dokulu(ad,c1,c2,olcek,rough=.8,bump=.3,coord='Object',det=8,**k):
    m=bpy.data.materials.get(ad)
    if m: return m
    m=mal(ad,c1,rough,**k); b=m.node_tree.nodes['Principled BSDF']; t=nd(m,'ShaderNodeTexCoord',-900,0); n=nd(m,'ShaderNodeTexNoise',-700,0); n.inputs['Scale'].default_value=olcek; n.inputs['Detail'].default_value=det
    r=nd(m,'ShaderNodeValToRGB',-480,120); r.color_ramp.elements[0].color=(*c1,1); r.color_ramp.elements[1].color=(*c2,1); r.color_ramp.elements[0].position=.32; r.color_ramp.elements[1].position=.68
    bp=nd(m,'ShaderNodeBump',-300,-200); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.05
    lk(m,t,coord,n,'Vector'); lk(m,n,'Fac',r,'Fac'); lk(m,r,'Color',b,'Base Color'); lk(m,n,'Fac',bp,'Height'); lk(m,bp,'Normal',b,'Normal'); return m
def mat_dag():
    m=bpy.data.materials.get('Erciyes_Kaya')
    if m: return m
    m=mal('Erciyes_Kaya',(.36,.30,.27),.95); T=m.node_tree; b=T.nodes['Principled BSDF']; out=T.nodes['Material Output']; g=nd(m,'ShaderNodeNewGeometry',-1300,0); s=nd(m,'ShaderNodeSeparateXYZ',-1100,100); s2=nd(m,'ShaderNodeSeparateXYZ',-1100,-100)
    n=nd(m,'ShaderNodeTexNoise',-1100,-320); n.inputs['Scale'].default_value=.55; n.inputs['Detail'].default_value=12
    lk(m,g,'Position',s,'Vector'); lk(m,g,'Normal',s2,'Vector'); lk(m,g,'Position',n,'Vector')
    def M(op,x,y,a=None,c=None):
        q=nd(m,'ShaderNodeMath',x,y,operation=op)
        if a is not None: q.inputs[0].default_value=a
        if c is not None: q.inputs[1].default_value=c
        return q
    a1=M('MULTIPLY',-900,-320,c=7.); a2=M('ADD',-740,0); a3=M('MULTIPLY',-900,-120,c=6.); a4=M('ADD',-600,0)
    lk(m,n,'Fac',a1,0); lk(m,s,'Z',a2,0); lk(m,a1,0,a2,1); lk(m,s2,'Z',a3,0); lk(m,a2,0,a4,0); lk(m,a3,0,a4,1)
    mr=nd(m,'ShaderNodeMapRange',-440,0); mr.inputs['From Min'].default_value=17.2; mr.inputs['From Max'].default_value=19.0; lk(m,a4,0,mr,'Value')
    r=nd(m,'ShaderNodeValToRGB',-700,300); r.color_ramp.elements[0].color=(.30,.23,.16,1); r.color_ramp.elements[1].color=(.46,.38,.33,1); lk(m,n,'Fac',r,'Fac')
    mx=nd(m,'ShaderNodeMix',-250,150,data_type='RGBA'); lk(m,mr,'Result',mx,0); T.links.new(r.outputs['Color'],mx.inputs[6]); mx.inputs[7].default_value=(.80,.84,.92,1); T.links.new(mx.outputs[2],b.inputs['Base Color'])
    e=nd(m,'ShaderNodeEmission',100,-250); e.inputs['Color'].default_value=(.70,.64,.62,1); e.inputs['Strength'].default_value=.80; sh=nd(m,'ShaderNodeMixShader',330,0)
    h=nd(m,'ShaderNodeMapRange',100,250); h.inputs['From Min'].default_value=0; h.inputs['From Max'].default_value=13; h.inputs['To Min'].default_value=.66; h.inputs['To Max'].default_value=.10; lk(m,s,'Z',h,'Value')
    out.location=(560,0); lk(m,h,'Result',sh,0); lk(m,b,0,sh,1); lk(m,e,0,sh,2); lk(m,sh,0,out,0); m.diffuse_color=(.62,.55,.50,1); return m
def mat_paket():
    m=bpy.data.materials.get('Paket_Etiket')
    if m: return m
    m=mal('Paket_Etiket',(.80,.62,.40),.72); b=m.node_tree.nodes['Principled BSDF']; t=nd(m,'ShaderNodeTexImage',-520,120); t.image=bpy.data.images.load(H+'Akkunduz_Un_etiket.png',check_existing=True); t.label='Akkunduz_Un_etiket.png'; lk(m,t,'Color',b,'Base Color'); lk(m,t,'Color',b,'Emission Color'); b.inputs['Emission Strength'].default_value=.10
    n=nd(m,'ShaderNodeTexNoise',-520,-200); n.inputs['Scale'].default_value=60; bp=nd(m,'ShaderNodeBump',-260,-200); bp.inputs['Strength'].default_value=.05; lk(m,n,'Fac',bp,'Height'); lk(m,bp,'Normal',b,'Normal'); return m
def mat_yaprak():
    m=bpy.data.materials.get('Yaprak_Alfa')
    if m: return m
    m=mal('Yaprak_Alfa',(.16,.26,.05),.55); b=m.node_tree.nodes['Principled BSDF']; b.inputs['Transmission Weight'].default_value=0
    u=nd(m,'ShaderNodeTexCoord',-900,0); s=nd(m,'ShaderNodeSeparateXYZ',-720,0); lk(m,u,'UV',s,0)
    # yaprak şekli: alfa maskesi |x-.5| < .5*sin(pi*y)
    a=nd(m,'ShaderNodeMath',-540,80,operation='SUBTRACT'); a.inputs[1].default_value=.5; lk(m,s,'X',a,0); a2=nd(m,'ShaderNodeMath',-400,80,operation='ABSOLUTE'); lk(m,a,0,a2,0)
    p=nd(m,'ShaderNodeMath',-540,-100,operation='MULTIPLY'); p.inputs[1].default_value=math.pi; lk(m,s,'Y',p,0); q=nd(m,'ShaderNodeMath',-400,-100,operation='SINE'); lk(m,p,0,q,0); w=nd(m,'ShaderNodeMath',-260,-100,operation='MULTIPLY'); w.inputs[1].default_value=.42; lk(m,q,0,w,0)
    c=nd(m,'ShaderNodeMath',-200,80,operation='LESS_THAN'); lk(m,a2,0,c,0); lk(m,w,0,c,1); lk(m,c,0,b,'Alpha'); return m
def mat_su():
    m=bpy.data.materials.get('Dere_Suyu')
    if m: return m
    m=mal('Dere_Suyu',(.10,.17,.17),.06,Specular_IOR_Level=.8); b=m.node_tree.nodes['Principled BSDF']; t=nd(m,'ShaderNodeTexCoord',-1100,0); f=nd(m,'ShaderNodeMapping',-900,0); f.label='Akis_Haritasi'; f.name='Akis'; f.inputs['Scale'].default_value=(3,.8,1); n=nd(m,'ShaderNodeTexNoise',-680,0); n.inputs['Scale'].default_value=2.4; n.inputs['Detail'].default_value=5; n.inputs['Distortion'].default_value=1.2; bp=nd(m,'ShaderNodeBump',-420,-100); bp.inputs['Strength'].default_value=.35; bp.inputs['Distance'].default_value=.08
    lk(m,t,'UV',f,'Vector'); lk(m,f,'Vector',n,'Vector'); lk(m,n,'Fac',bp,'Height'); lk(m,bp,'Normal',b,'Normal'); return m
# ---------- Erciyes (gerçek yükseklik verisi) ----------
DX,DY=.375,.36
def dag_h():
    h=np.load(H+'dag.npy'); q=(h-1500)/2417*13.5; return np.maximum(q,-1.5)
def dag(z=None):
    h=dag_h() if z is None else z; ny,nx=h.shape; X=(np.arange(nx)-nx/2)*DX; Y=30+np.arange(ny)*DY
    V=[(X[i],Y[j],h[j,i]) for j in range(ny) for i in range(nx)]; F=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)]
    return mesh('Erciyes',V,F,mat=mat_dag())
# ---------- buğday ----------
def tane_mesh():
    V=[];F=[];n=8;R=6
    for j in range(R+1):
        t=j/R; r=math.sin(math.pi*t**.85)*.5*(1-.25*t)
        for i in range(n): a=2*math.pi*i/n; V.append((r*math.cos(a),r*math.sin(a)*.8,t))
    for j in range(R):
        for i in range(n): F.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    return np.array(V),F
def basak_parcalari(rng,kisa=False):
    """parça listesi: (tür,V,F)"""
    out=[]; TV,TF=tane_mesh(); boy=1.35 if not kisa else .15
    def sap(p0,p1,r0,r1,n=6,seg=6,bend=0):
        V=[];F=[]
        for j in range(seg+1):
            t=j/seg; c=Vector(p0).lerp(Vector(p1),t)+Vector((bend*t*t,0,0)); r=r0+(r1-r0)*t
            for i in range(n): a=2*math.pi*i/n; V.append((c.x+r*math.cos(a),c.y+r*math.sin(a),c.z))
        for j in range(seg):
            for i in range(n): F.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
        return np.array(V),F
    out.append(('sap',*sap((0,0,0),(0,0,boy),.014,.010)))
    N=17
    for k in range(N):
        z=boy+k*.030; s=.088*(1-.35*(k/N)**2)*(.75+.25*min(1,k/3))
        for sd in (-1,1):
            for w in ((-.35,0.35) if k<N-1 else (0,)):
                e=Euler((w*.9,sd*.34,0)).to_matrix(); V=(TV*np.array([s*.55,s*.55,s*1.25]))@np.array(e).T+np.array([sd*.011,w*.05,z]); out.append(('tane',V,TF))
            L=.42+.16*rng.random(); d=Vector((sd*(.25+.1*rng.random()),rng.uniform(-.16,.16),1)).normalized(); b=Vector((sd*.045,0,z+s)); 
            q=[b+Vector((.0034*math.cos(a),.0034*math.sin(a),0)) for a in (0,2.1,4.2)]; out.append(('kilcik',np.array([*q,b+d*L]),[(0,1,3),(1,2,3),(2,0,3)]))
    if not kisa:
        for sd,z0 in ((1,.55),(-1,.85)):
            V=[];F=[];S=9
            for j in range(S+1):
                t=j/S; c=Vector((sd*(.02+.42*t),.05*math.sin(3*t),z0+.42*t-.62*t*t)); w=.028*math.sin(math.pi*min(1,.15+t*.85)); V+=[c+Vector((0,-w,0)),c+Vector((0,w,.01))]
            for j in range(S): F.append((2*j,2*j+1,2*j+3,2*j+2))
            out.append(('yaprak',np.array(V),F))
    return out
def birlestir(P):
    V=[];F=[];n=0
    for _,v,f in P: V.append(v); F+=[tuple(i+n for i in q) for q in f]; n+=len(v)
    return np.concatenate(V),F
def mat_basak(): 
    m=dokulu('Bugday_Altin',(.62,.36,.10),(.86,.60,.24),9,.6,.15)
    return m
def basak(ad='Basak',seed=1,kisa=False,link=True):
    V,F=birlestir(basak_parcalari(random.Random(seed),kisa)); return mesh(ad,V,F,mat=mat_basak(),link=link)
def dere_x(y): return -1.95+1.0*math.sin((y-1)*.33)-.06*max(0,y-6)
def zemin_z(x,y): return -.42+.10*math.sin(x*.7+1)*math.cos(y*.45)+max(0,y-9)*.02
def tarla_yerleri(n=2600,seed=4):
    r=random.Random(seed); L=[]
    while len(L)<n:
        y=2.6+27*r.random()**1.5; x=r.uniform(-1,1)*(3.4+y*.36)
        if abs(x-dere_x(y))<.62 and y<10: continue
        if y<10.8 and x<-.75-(y-2.6)*.03 and x>-5.6: continue
        if math.hypot(x-2.75,y-9)<.35: continue
        L.append((x+.0*y,y,zemin_z(x,y)-.05,r.uniform(.82,1.12),r.uniform(0,6.28),r.uniform(-.12,.12),r.uniform(-.05,.16)))
    L.sort(key=lambda p:p[1]); return L
def tarla_ekle(P,kaynak,col,ofs=0):
    for i,(x,y,z,s,rz,rx,ry) in enumerate(P):
        o=bpy.data.objects.new(f'Basak_{ofs+i:04d}',kaynak[(ofs+i)%len(kaynak)].data); o.location=(x,y,z); o.scale=(s,s,s); o.rotation_euler=(rx,ry,rz); col.objects.link(o)
# ---------- değirmen ----------
def kutu(cx,cy,cz,sx,sy,sz,rng=None,j=0):
    V=[(cx+a*sx/2+(rng.uniform(-j,j) if rng else 0),cy+b*sy/2+(rng.uniform(-j,j) if rng else 0),cz+c*sz/2+(rng.uniform(-j,j) if rng else 0)) for a in(-1,1) for b in(-1,1) for c in(-1,1)]
    return np.array(V),[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
MX,MY=-2.55,8.6; MW,MD,MH=2.7,1.9,1.75
def tas_sirasi(k):
    """k. taş sırası (14 sıra)"""
    r=random.Random(50+k); h=MH/12; z=-.35+h*(k+.5); P=[]
    for (ax,L,fx,fy) in (('x',MW,0,-MD/2),('x',MW,0,MD/2),('y',MD,-MW/2,0),('y',MD,MW/2,0)):
        p=-L/2-(.12 if k%2 else 0)
        while p<L/2:
            w=r.uniform(.2,.42); w=min(w,L/2-p+.05); c=p+w/2; p+=w
            if ax=='x' and fy<0 and abs(c+1.02)<.2 and 5<=k<=8: continue
            v=kutu(MX+(c if ax=='x' else fx),MY+(fy if ax=='x' else c),z,(w-.022) if ax=='x' else .24,.24 if ax=='x' else (w-.022),h-.02,r,.012); P.append(('t',*v))
    V,F=birlestir(P); return V,F
def cati_parca(k):
    """ahşap padavra sıraları 0..15 iki yüz"""
    r=random.Random(90+k); P=[]; yon=-1 if k<8 else 1; i=k%8; e=MD/2+.32; t0=i/8; hz=.95
    for q in range(15):
        w=(MW+.5)/15; x=MX-(MW+.5)/2+w*(q+.5); y=MY+yon*e*(1-t0-.07); z=-.35+MH-.12+hz*(t0+.07)+.04
        v,f=kutu(0,0,0,w-.012,.30,.03,r,.008); a=yon*-math.atan2(hz,e)*1; M=np.array(Euler((a if yon>0 else -math.atan2(hz,e)*-1,0,0)).to_matrix()); P.append(('p',v@M.T+np.array([x,y,z+r.uniform(-.008,.008)]),f))
    return birlestir(P)
def alinlik():
    P=[]; 
    for sx in (-1,1):
        x=MX+sx*(MW/2-.02); V=np.array([(x+d,MY+a,z) for d in(-.08,.08) for a,z in((-MD/2,-.35+MH-.02),(MD/2,-.35+MH-.02),(0,-.35+MH+.78))]); P.append(('a',V,[(0,1,2),(5,4,3),(0,3,4,1),(1,4,5,2),(2,5,3,0)]))
    return birlestir(P)
WX,WY,WZ,WR=-2.35,MY-MD/2-.42,.66,1.12
def carki_parcalari():
    """çark, merkezde; eksen y"""
    P=[]
    for y in (-.2,.2):
        for r in (WR,WR*.60):
            V=[];F=[];n=48
            for i in range(n):
                a=2*math.pi*i/n
                for dr,dy in((-.045,-.03),(.045,-.03),(.045,.03),(-.045,.03)): V.append(((r+dr)*math.cos(a),y+dy,(r+dr)*math.sin(a)))
            for i in range(n):
                for j in range(4): a,b=i*4+j,i*4+(j+1)%4; c,d=((i+1)%n)*4+(j+1)%4,((i+1)%n)*4+j; F.append((a,b,c,d))
            P.append(('halka',np.array(V),F))
    for i in range(12):
        a=2*math.pi*i/12; M=np.array(Euler((0,-a,0)).to_matrix())
        for y in(-.2,.2): v,f=kutu(WR/2,y,0,WR,.05,.07); P.append(('kol',v@M.T,f))
    for i in range(24):
        a=2*math.pi*i/24; M=np.array(Euler((0,-a,0)).to_matrix()); v,f=kutu(WR*.98,0,0,.26,.46,.028); P.append(('kanat',v@M.T,f))
    V=[];F=[];n=16
    for y in(-.42,.55):
        for i in range(n): V.append((.10*math.cos(2*math.pi*i/n),y,.10*math.sin(2*math.pi*i/n)))
    F=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))]; P.append(('mil',np.array(V),F)); return P
def pencere():
    P=[]; x,y,z=MX-1.02,MY-MD/2-.1,-.35+MH/12*7; w,h=.40,.58
    for a in((x-w/2,z,.05,h),(x+w/2,z,.05,h),(x,z,.03,h),(x,z-h/2,w,.05),(x,z+h/2,w,.05),(x,z,w,.03)): P.append(('c',*kutu(a[0],y,a[1],a[2],.08,a[3])))
    return birlestir(P)
def oluk():
    P=[('o',*kutu(WX-1.9,WY,WZ+WR+.16,3.7,.34,.04)),('o',*kutu(WX-1.9,WY-.17,WZ+WR+.25,3.7,.04,.2)),('o',*kutu(WX-1.9,WY+.17,WZ+WR+.25,3.7,.04,.2)),('o',*kutu(WX-1.2,WY,.75,.09,.3,2.1)),('o',*kutu(WX-2.6,WY,.75,.09,.3,2.1))]; return birlestir(P)
# ---------- zemin, dere, taş, ağaç ----------
def zemin():
    n,m=90,120; X=np.linspace(-26,26,n); Y=-6+np.linspace(0,1,m)**1.4*48; V=[]
    for y in Y:
        for x in X:
            z=zemin_z(x,y); d=abs(x-dere_x(y)); z-= .34*max(0,1-(d/.75)**2) if -3<y<9 else 0; V.append((x,y,z))
    F=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(m-1) for i in range(n-1)]
    return mesh('Toprak',V,F,mat=dokulu('Toprak_Cim',(.20,.17,.06),(.42,.32,.14),1.4,.95,.6))
def dere():
    V=[];F=[];U=[]; S=60
    for j in range(S+1):
        y=-5+j/S*13.4; x=dere_x(y)
        for i in range(5): V.append((x+(i/4-.5)*1.5,y,-.50)); U.append((i/4,j/S*8))
    for j in range(S):
        for i in range(4): F.append((j*5+i,j*5+i+1,(j+1)*5+i+1,(j+1)*5+i))
    return mesh('Dere',V,F,uv=U,mat=mat_su())
def selale():
    V=[];F=[];U=[]
    for j in range(13):
        t=j/12; x=WX+.02+.55*t**.6+.34; z=WZ+WR+.2-1.9*t*t-.1*t
        for i in range(4): V.append((x-.28+.03*math.sin(i*2+j),WY-.16+i/3*.32,z)); U.append((i/3,t*3))
    for j in range(12):
        for i in range(3): F.append((j*4+i,j*4+i+1,(j+1)*4+i+1,(j+1)*4+i))
    m=dokulu('Su_Kopuk',(.55,.66,.68),(.95,.97,.98),7,.2,.4,coord='UV'); m.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.78; return mesh('Oluk_Suyu',V,F,uv=U,mat=m)
def tas_altlik():
    r=random.Random(3); n=72; V=[];F=[]; prof=[(0,0),(.55,.005),(.93,.0),(.985,-.03),(1,-.09),(.985,-.26),(1.0,-.42),(.9,-.5)]
    for k,(q,z) in enumerate(prof):
        for i in range(n):
            a=2*math.pi*i/n; e=(abs(math.cos(a))**3.2+abs(math.sin(a))**3.2)**(-1/3.2); j=1+.018*math.sin(5*a+1)+.012*math.sin(11*a)+(r.uniform(-.008,.008) if k>2 else 0); V.append((1.85*e*q*j*math.cos(a),1.0*e*q*j*math.sin(a)+.05,z))
    for k in range(len(prof)-1):
        for i in range(n): F.append((k*n+i,(k+1)*n+i,(k+1)*n+(i+1)%n,k*n+(i+1)%n))
    return mesh('Traverten_Tas',V,F,mat=dokulu('Traverten',(.42,.33,.23),(.66,.55,.42),3.2,.85,.7))
def cakil(n=46):
    r=random.Random(8); P=[]
    for i in range(n):
        y=r.uniform(-2.5,8); sd=r.choice((-1,1)); x=dere_x(y)+sd*r.uniform(.58,.86); s=r.uniform(.07,.2); V=[];F=[];a,b=8,5
        for j in range(b+1):
            for i2 in range(a): t=math.pi*j/b; f=2*math.pi*i2/a; q=1+r.uniform(-.1,.1); V.append((x+s*1.3*q*math.sin(t)*math.cos(f),y+s*q*math.sin(t)*math.sin(f),-.44+s*.7*q*math.cos(t)))
        for j in range(b):
            for i2 in range(a): F.append((j*a+i2,(j+1)*a+i2,(j+1)*a+(i2+1)%a,j*a+(i2+1)%a))
        P.append(('c',np.array(V),F))
    V,F=birlestir(P); return mesh('Dere_Taslari',V,F,mat=dokulu('Dere_Tasi',(.30,.27,.24),(.55,.50,.44),5,.7,.4))
def agac_dallari(seed=11,derin=7):
    """özyinelemeli (fraktal) dal listesi: düzey, p0,p1,r0,r1"""
    r=random.Random(seed); L=[]
    def dal(p,d,l,rad,k):
        q=p+d*l; L.append((derin-k,p,q,rad,rad*.70))
        if k==0: return
        for s in range(2 if r.random()<.72 else 3):
            ax=Vector((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-.3,.3))).normalized(); e=(Matrix.Rotation(r.uniform(.32,.72),3,ax)@d+Vector((0,0,.10))).normalized(); dal(q,e,l*r.uniform(.70,.86),rad*.68,k-1)
    dal(Vector((2.75,9,-.35)),Vector((.03,0,1)),1.25,.16,derin); L.sort(key=lambda b:b[0]); return L
def agac_mesh(L):
    P=[]
    for _,p,q,a,b in L:
        d=(q-p).normalized(); u=d.orthogonal().normalized(); v=d.cross(u); n=6; V=[p+(u*math.cos(t)+v*math.sin(t))*a for t in[2*math.pi*i/n for i in range(n)]]+[q+(u*math.cos(t)+v*math.sin(t))*b for t in[2*math.pi*i/n for i in range(n)]]; P.append(('d',np.array([tuple(x) for x in V]),[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]))
    return birlestir(P)
def yapraklar(L,oran=1.):
    r=random.Random(21); V=[];F=[];U=[]
    uc=[b for b in L if b[0]>=5]
    for _,p,q,a,b in uc[:int(len(uc)*oran)]:
        for i in range(6):
            c=p.lerp(q,r.random()); M=Euler((r.uniform(-1.2,1.2),r.uniform(-1.2,1.2),r.uniform(0,6.3))).to_matrix(); s=r.uniform(.15,.25); k=len(V)
            for x,y in((-.5,0),(.5,0),(.5,1),(-.5,1)): V.append(c+M@Vector((x*s*.9,y*s*1.4,0))); U.append((x+.5,y))
            F.append((k,k+1,k+2,k+3))
    return V,F,U
# ---------- un paketi ----------
PH=2.42
def paket_v(nu=24,nv=40,sekil=1.):
    """sekil 0: kutu, 1: gerçek paket silueti"""
    S=np.load(H+'sil.npz'); y0,y1,L,R=int(S['y0']),int(S['y1']),S['L'].astype(float),S['R'].astype(float); W0,H0=1366,2048; k=PH/(y1-y0); cx=(L.mean()+R.mean())/2; V=[];U=[];F=[]
    for j in range(nv+1):
        t=j/nv; row=int(round((1-t)*(y1-y0))); l,r=L[row]+3,R[row]-3; z=t*PH
        bl,br=(-.70,.70); xl,xr=(l-cx)*k,(r-cx)*k; xl=bl+(xl-bl)*sekil; xr=br+(xr-br)*sekil
        dep=.40; top=max(0,(t-.80)/.20); d=dep*(1-sekil*.86*top**1.3)*(1-sekil*.05*(1-min(1,t*8)))
        for i in range(nu+1):
            u=i/nu; b=sekil*(.07*math.sin(math.pi*u)*math.sin(math.pi*min(1,t*1.15))+.010*math.sin(9*u+3*t)*math.sin(7*t)); V.append((xl+(xr-xl)*u,-d-b,z)); U.append(((l+(r-l)*u)/W0,1-(y0+row)/H0))
        for i in range(nu+1):
            u=1-i/nu; e=.02 if i in(0,nu) else 0; V.append((xl+(xr-xl)*u,d+sekil*.05*math.sin(math.pi*u),z)); uu=.02 if False else 0; px=(l+12) if u<.5 else (r-12); U.append((px/W0,1-(y0+row)/H0))
    m=2*(nu+1)
    for j in range(nv):
        for i in range(m): a,b=j*m+i,j*m+(i+1)%m; F.append((a,b,b+m,a+m))
    F.append(tuple(range(m))[::-1]); F.append(tuple(nv*m+i for i in range(m))); return V,F,U
def paket(sekil=1.,mat=True,nu=24,nv=40):
    V,F,U=paket_v(nu,nv,sekil); return mesh('Un_Paketi',V,F,uv=U,mat=mat_paket() if mat else None)
def taneler():
    r=random.Random(5); TV,TF=tane_mesh(); P=[]
    for i in range(170):
        q=r.random()**.7*.36; a=r.uniform(0,6.3); x=1.17+q*math.cos(a)*1.15; y=-.52+q*math.sin(a)*.7; z=.012+max(0,.10*(1-q/.27))*r.random(); s=r.uniform(.075,.095); M=np.array(Euler((math.pi/2+r.uniform(-.4,.4),r.uniform(-.5,.5),r.uniform(0,6.3))).to_matrix()); P.append(('t',(TV*np.array([s*.5,s*.5,s])-np.array([0,0,s/2]))@M.T+np.array([x,y,z+.02]),TF))
    V,F=birlestir(P); return mesh('Bugday_Taneleri',V,F,mat=mat_basak())
def demet(src):
    r=random.Random(12); L=[]
    for i in range(6):
        o=bpy.data.objects.new(f'Demet_{i}',src.data); s=.8; o.scale=(s,s,s); a=r.uniform(-.24,.24); 
        o.matrix_world=Matrix.Translation((.10-.03*i,-.80-.035*i,.045+.03*(i%3)))@Euler((0,-math.pi/2+.03+.012*i,a*.5+.05),'XYZ').to_matrix().to_4x4()@Matrix.Rotation(r.uniform(0,6.3),4,'Z')@Matrix.Scale(.74,4); bpy.context.scene.collection.objects.link(o); L.append(o)
    return L
# ---------- ışık, kamera, dünya ----------
def dunya():
    w=bpy.data.worlds.get('Ruya_Gok') or bpy.data.worlds.new('Ruya_Gok'); bpy.context.scene.world=w; w.use_nodes=True; T=w.node_tree; T.nodes.clear(); o=T.nodes.new('ShaderNodeOutputWorld'); b=T.nodes.new('ShaderNodeBackground'); r=T.nodes.new('ShaderNodeValToRGB'); s=T.nodes.new('ShaderNodeSeparateXYZ'); g=T.nodes.new('ShaderNodeTexCoord')
    e=r.color_ramp.elements; e[0].position=.0; e[0].color=(.95,.74,.50,1); e[1].position=.55; e[1].color=(.20,.40,.68,1); x=e.new(.10); x.color=(.93,.78,.62,1); x=e.new(.26); x.color=(.56,.68,.78,1)
    n=T.nodes.new('ShaderNodeTexNoise'); mp=T.nodes.new('ShaderNodeMapping'); mp.name='Bulut'; mp.inputs['Scale'].default_value=(1.6,1.6,6); n.inputs['Scale'].default_value=2.3; n.inputs['Detail'].default_value=9; mr=T.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=.50; mr.inputs['From Max'].default_value=.72; mr.inputs['To Max'].default_value=.75; mx=T.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[7].default_value=(1,.93,.85,1)
    K=T.links.new; K(g.outputs['Generated'],s.inputs[0]); K(s.outputs['Z'],r.inputs[0]); K(g.outputs['Generated'],mp.inputs[0]); K(mp.outputs[0],n.inputs[0]); K(n.outputs[0],mr.inputs[0]); K(mr.outputs[0],mx.inputs[0]); K(r.outputs[0],mx.inputs[6]); K(mx.outputs[2],b.inputs[0]); K(b.outputs[0],o.inputs[0]); b.inputs[1].default_value=.85
    for i,q in enumerate((g,s,mp,n,mr,r,mx,b,o)): q.location=(-1200+i*190,(-150 if i%2 else 120))
    return w
def gunes():
    L=bpy.data.lights.new('Gunes','SUN'); L.energy=3.0; L.angle=.03; L.color=(1,.76,.48); o=bpy.data.objects.new('Gunes',L); o.location=(-5,-5,8); o.rotation_euler=Euler((math.radians(52),0,math.radians(-48))); bpy.context.scene.collection.objects.link(o)
    A=bpy.data.lights.new('Dolgu','AREA'); A.energy=60; A.size=4; A.color=(1,.90,.78); a=bpy.data.objects.new('Dolgu',A); a.location=(3.2,-5.5,3.6); a.rotation_euler=(Vector((0,0,1.2))-a.location).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.collection.objects.link(a)
    return o
def kamera():
    c=bpy.data.cameras.new('Kamera'); c.lens=46; o=bpy.data.objects.new('Kamera',c); bpy.context.scene.collection.objects.link(o); o.location=(.0,-9.3,2.75); o.rotation_euler=(math.radians(87.6),0,0); c.dof.use_dof=True; c.dof.focus_distance=8.75; c.dof.aperture_fstop=.9; bpy.context.scene.camera=o; return o
def render_ayar(w=1080,h=1920,spp=32,yuzde=100):
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=spp; s.cycles.use_denoising=True; s.cycles.max_bounces=5; s.cycles.transparent_max_bounces=12; s.cycles.caustics_reflective=False; s.cycles.caustics_refractive=False; s.render.resolution_x=w; s.render.resolution_y=h; s.render.resolution_percentage=yuzde; s.view_settings.view_transform='Standard'; s.view_settings.look='None'; s.render.use_persistent_data=True; s.render.fps=30
def ot(n=9000):
    r=random.Random(31); V=[];F=[]
    while len(F)<n*2:
        y=-6.5+11*r.random(); x=r.uniform(-4.5,4.5)
        if abs(x-dere_x(y))<.62 or (abs(x)<2 and -1.05<y<1.2): continue
        z=zemin_z(x,y)-.02
        for q in range(4):
            a=r.uniform(0,6.3); h=r.uniform(.08,.34); w=.012; dx,dy=math.cos(a),math.sin(a); k=len(V); px,py=x+r.uniform(-.05,.05),y+r.uniform(-.05,.05); V+=[(px-dy*w,py+dx*w,z),(px+dy*w,py-dx*w,z),(px+dx*h*.25+dy*w*.7,py+dy*h*.25-dx*w*.7,z+h*.6),(px+dx*h*.25-dy*w*.7,py+dy*h*.25+dx*w*.7,z+h*.6),(px+dx*h*.6,py+dy*h*.6,z+h)]; F+=[(k,k+1,k+2,k+3),(k+3,k+2,k+4)]
    return mesh('Kuru_Ot',V,F,mat=dokulu('Kuru_Ot',(.30,.27,.08),(.62,.48,.20),2.2,.8,.0))
def toz():
    """havada un tozu: gerçek parçacık sistemi"""
    e=mesh('Un_Tozu_Kaynak',[(-3.5,1.0,.3),(3.5,1.0,.3),(3.5,5.5,4.6),(-3.5,5.5,4.6)],[(0,1,2,3)]); V,F=tane_mesh(); d=mesh('Toz_Tanesi',V*1.,F,mat=mal('Toz_Isik',(1,.85,.6),.5,Emission_Color=(1,.80,.50,1),Emission_Strength=3.2)); d.location=(0,0,-60)
    e.modifiers.new('Un_Tozu','PARTICLE_SYSTEM'); p=e.particle_systems[0].settings; p.count=260; p.frame_start=-200; p.frame_end=60; p.lifetime=400; p.normal_factor=.02; p.brownian_factor=.35; p.effector_weights.gravity=.0; p.render_type='OBJECT'; p.instance_object=d; p.particle_size=.015; p.size_random=.7; e.show_instancer_for_render=False; e.show_instancer_for_viewport=False; return e
def isima():
    """compositor: parlama (bloom) + güneş huzmesi"""
    s=bpy.context.scene; g=bpy.data.node_groups.new('Isik_Huzmesi','CompositorNodeTree'); s.compositing_node_group=g; s.render.compositor_device='CPU'; g.interface.new_socket('Image',in_out='OUTPUT',socket_type='NodeSocketColor'); r=g.nodes.new('CompositorNodeRLayers'); o=g.nodes.new('NodeGroupOutput'); p=r.outputs[0]
    for i,(t,k) in enumerate((('Bloom',dict(Threshold=.92,Strength=.35,Size=.55)),('Sun Beams',dict(Threshold=.80,Strength=.22,Size=.55)))):
        n=g.nodes.new('CompositorNodeGlare'); n.location=(300+i*260,0)
        n.inputs['Type'].default_value=t
        for a,v in k.items():
            if a in n.inputs: n.inputs[a].default_value=v
        if 'Sun Position' in n.inputs: n.inputs['Sun Position'].default_value=(.12,.93)
        g.links.new(p,n.inputs[0]); p=n.outputs[0]
    o.location=(860,0); g.links.new(p,o.inputs[0])
def canlandir(f1=300):
    c=bpy.data.objects['Su_Carki']; c.rotation_euler=(0,0,0); c.keyframe_insert('rotation_euler',index=1,frame=1); c.rotation_euler=(0,math.radians(38*f1/30),0); c.keyframe_insert('rotation_euler',index=1,frame=f1)
    a=bpy.data.materials['Dere_Suyu'].node_tree.nodes['Akis'].inputs['Location']; a.default_value=(0,0,0); a.keyframe_insert('default_value',frame=1); a.default_value=(0,f1/30*.7,.8); a.keyframe_insert('default_value',frame=f1)
    for act in bpy.data.actions:
        for l in act.layers:
            for st in l.strips:
                for cb in st.channelbags:
                    for fc in cb.fcurves:
                        for k in fc.keyframe_points: k.interpolation='LINEAR'
def hepsi():
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    dag(); zemin(); dere(); cakil(); K=[basak(f'Kaynak_{i}',i+1,link=False) for i in range(3)]; c=koleksiyon('Tarla'); tarla_ekle(tarla_yerleri(),K,c)
    V,F=birlestir([('t',*tas_sirasi(k)) for k in range(12)]); mesh('Degirmen_Duvar',V,F,smooth=False,mat=dokulu('Kesme_Tas',(.42,.33,.23),(.70,.58,.42),4,.9,.5))
    ah=dokulu('Eski_Ahsap',(.20,.12,.06),(.40,.26,.14),6,.8,.5); V,F=birlestir([('p',*cati_parca(k)) for k in range(16)]); mesh('Cati',V,F,smooth=False,mat=ah); mesh('Alinlik',*alinlik(),smooth=False,mat=bpy.data.materials['Kesme_Tas']); mesh('Pencere',*pencere(),smooth=False,mat=ah); mesh('Oluk',*oluk(),smooth=False,mat=ah)
    V,F=birlestir(carki_parcalari()); o=mesh('Su_Carki',V,F,smooth=False,mat=ah); o.location=(WX,WY,WZ)
    selale(); L=agac_dallari(); mesh('Ceviz_Agaci',*agac_mesh(L),mat=ah); v,f,u=yapraklar(L); mesh('Yapraklar',v,f,uv=u,mat=mat_yaprak()); tas_altlik(); paket(); taneler(); demet(basak('Demet_Kaynak',7,link=False)); ot(); toz(); isima(); canlandir(); dunya(); gunes(); kamera()
