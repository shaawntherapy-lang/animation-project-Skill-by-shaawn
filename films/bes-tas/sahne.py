import bpy,math,random,numpy as np
from mathutils import Vector,Matrix,Euler,noise as N
AS='/home/user/animation-project-skill-by-shaawn/outputs/assets/'
R=random.Random(7)
def ss(a,b,x): x=min(1,max(0,(x-a)/(b-a))); return x*x*(3-2*x)
def lerp(a,b,t): return a+(b-a)*t
class NT:
    def __init__(s,t): s.t=t
    def n(s,ty,**k):
        o=s.t.nodes.new(ty)
        for a,v in k.items():
            if a[0]=='i' and a[1:].isdigit(): o.inputs[int(a[1:])].default_value=v
            else: setattr(o,a,v)
        return o
    def l(s,a,b): s.t.links.new(a,b)
FOG=[]
def sis(m,kar=0,renk=None,parla=False):
    """malzemeye kar, renk ayarı, sis ve ışıma ekler"""
    t=m.node_tree; T=NT(t); out=next(n for n in t.nodes if n.type=='OUTPUT_MATERIAL' and n.is_active_output); src=out.inputs[0].links[0].from_socket
    P=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED')
    if renk:
        b=P.inputs['Base Color']; k=b.links[0].from_socket; hs=T.n('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=renk[1]; hs.inputs['Value'].default_value=renk[2]; T.l(k,hs.inputs['Color'])
        mx=T.n('ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY'); mx.inputs[0].default_value=1; T.l(hs.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(*renk[0],1); T.l(mx.outputs[2],b)
    geo=T.n('ShaderNodeNewGeometry')
    if parla:
        a=T.n('ShaderNodeAttribute',attribute_type='OBJECT',attribute_name='parla'); T.l(a.outputs['Fac'],P.inputs['Emission Strength']); e2=T.n('ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY'); e2.inputs[0].default_value=1; T.l(P.inputs['Base Color'].links[0].from_socket,e2.inputs[6]); e2.inputs[7].default_value=(1,.62,.30,1); T.l(e2.outputs[2],P.inputs['Emission Color'])
    if kar:
        s=T.n('ShaderNodeSeparateXYZ'); T.l(geo.outputs['Normal'],s.inputs[0]); no=T.n('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=5; no.inputs['Detail'].default_value=8; T.l(geo.outputs['Position'],no.inputs['Vector']); ad=T.n('ShaderNodeMath',operation='MULTIPLY_ADD'); T.l(no.outputs[0],ad.inputs[0]); ad.inputs[1].default_value=.9; T.l(s.outputs[2],ad.inputs[2]); mr=T.n('ShaderNodeMapRange'); mr.inputs[1].default_value=1.45-kar; mr.inputs[2].default_value=1.62-kar; T.l(ad.outputs[0],mr.inputs[0])
        sn=T.n('ShaderNodeBsdfPrincipled'); sn.inputs['Base Color'].default_value=(.86,.9,.95,1); sn.inputs['Roughness'].default_value=.55; sn.inputs['Subsurface Weight'].default_value=.0; bu=T.n('ShaderNodeBump'); bu.inputs['Strength'].default_value=.5; bu.inputs['Distance'].default_value=.02; n2=T.n('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=60; T.l(geo.outputs['Position'],n2.inputs['Vector']); T.l(n2.outputs[0],bu.inputs['Height']); T.l(bu.outputs[0],sn.inputs['Normal'])
        ms=T.n('ShaderNodeMixShader'); T.l(mr.outputs[0],ms.inputs[0]); T.l(src,ms.inputs[1]); T.l(sn.outputs[0],ms.inputs[2]); src=ms.outputs[0]
    cd=T.n('ShaderNodeCameraData'); mr=T.n('ShaderNodeMath',operation='MULTIPLY'); of=T.n('ShaderNodeMath',operation='SUBTRACT',use_clamp=False); of.inputs[1].default_value=2.2; T.l(cd.outputs['View Distance'],of.inputs[0]); mm=T.n('ShaderNodeMath',operation='MAXIMUM'); mm.inputs[1].default_value=0; T.l(of.outputs[0],mm.inputs[0]); T.l(mm.outputs[0],mr.inputs[0]); va=T.n('ShaderNodeValue',label='SIS'); T.l(va.outputs[0],mr.inputs[1]); ex=T.n('ShaderNodeMath',operation='EXPONENT'); T.l(mr.outputs[0],ex.inputs[0]); su=T.n('ShaderNodeMath',operation='SUBTRACT'); su.inputs[0].default_value=1; T.l(ex.outputs[0],su.inputs[1]); lp=T.n('ShaderNodeLightPath'); mu=T.n('ShaderNodeMath',operation='MULTIPLY'); T.l(su.outputs[0],mu.inputs[0]); T.l(lp.outputs[0],mu.inputs[1])
    em=T.n('ShaderNodeEmission'); ms=T.n('ShaderNodeMixShader'); T.l(mu.outputs[0],ms.inputs[0]); T.l(src,ms.inputs[1]); T.l(em.outputs[0],ms.inputs[2]); T.l(ms.outputs[0],out.inputs[0]); FOG.append((va,em)); return m
def yeni(ad,renk=(.5,)*3,ruf=.6,**k):
    m=bpy.data.materials.new(ad); m.use_nodes=True; P=m.node_tree.nodes['Principled BSDF']; P.inputs['Base Color'].default_value=(*renk,1); P.inputs['Roughness'].default_value=ruf
    for a,v in k.items(): P.inputs[a.replace('_',' ')].default_value=v
    return m
def doku(ad,yol,olcek,res='2k',nor='exr',ruf='jpg'):
    m=yeni(ad); t=m.node_tree; T=NT(t); P=t.nodes['Principled BSDF']; g=T.n('ShaderNodeNewGeometry'); mp=T.n('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(olcek,)*3; T.l(g.outputs['Position'],mp.inputs[0]); d=AS+f'{yol}/textures/{yol}_'
    def im(k,e,c):
        n=T.n('ShaderNodeTexImage'); n.image=bpy.data.images.load(d+f'{k}_{res}.{e}'); n.image.colorspace_settings.name=c; n.projection='BOX'; n.projection_blend=.3; T.l(mp.outputs[0],n.inputs[0]); return n
    T.l(im('diff','jpg','sRGB').outputs[0],P.inputs['Base Color']); T.l(im('rough',ruf,'Non-Color').outputs[0],P.inputs['Roughness']); b=T.n('ShaderNodeBump'); b.inputs['Strength'].default_value=.9; b.inputs['Distance'].default_value=.03; T.l(im('disp','png','Non-Color').outputs[0],b.inputs['Height']); T.l(b.outputs[0],P.inputs['Normal']); return m
def mesh(ad,V,F,mat,smooth=True):
    me=bpy.data.meshes.new(ad); me.from_pydata([tuple(v) for v in V],[],F); me.polygons.foreach_set('use_smooth',[smooth]*len(me.polygons)); o=bpy.data.objects.new(ad,me); bpy.context.scene.collection.objects.link(o); me.materials.append(mat); return o
# --- duvar ---
KIM=[]
def kayalar():
    for i,l in ((2,3),(3,3),(4,3),(5,2),(6,3)):
        n=f'namaqualand_boulder_0{i}'
        with bpy.data.libraries.load(AS+f'{n}/{n}_1k.blend') as (a,b): b.objects=[f'{n}_LOD{l}']
        o=b.objects[0]; me=o.data; v=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); lo,hi=v.min(0),v.max(0); v=(v-(lo+hi)/2)/(hi-lo); d=hi-lo
        if d[1]>d[0]: v=np.stack([v[:,1],-v[:,0],v[:,2]],1)
        # daha dolgun, duvar taşı gibi: birim küreye değil süper-elipse doğru it
        r=np.linalg.norm(v,axis=1,keepdims=True); q=np.sign(v)*np.abs(v/np.abs(v).max(1,keepdims=True))**1; v=v*.62+.38*q*.5*np.clip(r/.42,.8,1.0)
        me.vertices.foreach_set('co',v.astype(np.float32).ravel()); me.update(); KIM.append(me)
def tas(k,boy,mat,ad,cev=0,ay=0):
    me=KIM[k].copy(); me.materials.clear(); me.materials.append(mat); o=bpy.data.objects.new(ad,me); bpy.context.scene.collection.objects.link(o); o['ic']=cev
    M=Matrix.Diagonal((*boy,1))@Euler((math.pi*(cev&1),0,math.pi*((cev>>1)&1))).to_matrix().to_4x4()
    me.transform(M); 
    if cev&1: me.update()
    return o
def ko(o,aci,r,z,egim=0,yana=0):
    a=math.radians(aci); o.matrix_world=Matrix.Translation((r*math.cos(a),r*math.sin(a),z))@Euler((egim,yana,a+math.pi/2)).to_matrix().to_4x4()
SIRA=[(.145,.31,15,0,.48),(.40,.27,15,.5,.45),(.61,.21,14,.2,.46)]
BOS=24.5
def kur():
    sc=bpy.context.scene
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    kayalar(); G={}
    MS=[]
    for k in range(5):
        n=f'namaqualand_boulder_0{k+2}'; ana=bpy.data.materials[n]
        MS.append([sis(ana.copy(),.62,(c,.25,v)) for c,v in (((.80,.86,.95),1.0),((.95,.92,.90),.85),((.7,.76,.85),.75))])
    HR=[(1.,.80,.58),(1.,.90,.76),(1.,.80,.68),(1.,.84,.50),(.98,.88,.84)]
    HM=[sis(bpy.data.materials[f'namaqualand_boulder_0{k+2}'].copy(),.22,(HR[k],.5,2.3),True) for k in range(5)]
    for s,(z,h,n,of,dr) in enumerate(SIRA):
        W=2*math.pi*1.24/n*1.13
        for i in range(n):
            a=-90+(i+of)*360/n; f=(a+90+180)%360-180
            if abs(f)<BOS: continue
            k=R.randrange(5); o=tas(k,(W*R.uniform(.97,1.1),dr*R.uniform(.9,1.12),h*R.uniform(1.02,1.2)),R.choice(MS[k]),f'd{s}_{i}',R.randrange(4)); ko(o,a+R.uniform(-1,1),1.24+R.uniform(-.03,.03),z,R.uniform(-.06,.06),R.uniform(-.05,.05))
    # kahraman taşlar: 2 alt, 2 orta, 1 üst
    Y=[(-90-11.8,.145,(.56,.50,.36)),(-90+12.2,.145,(.57,.48,.36)),(-90-12.4,.41,(.54,.47,.32)),(-90+11.6,.41,(.58,.48,.32)),(-90,.615,(.80,.47,.24))]
    G['h']=[]
    for i,(a,z,b) in enumerate(Y):
        o=tas(i,b,HM[i],f'k{i}',i%4); ko(o,a,1.24,z); o['parla']=0.; G['h'].append((o,o.matrix_world.copy()))
    # zemin
    n=300; L=26; g=np.linspace(-1,1,n); g=np.sign(g)*np.abs(g)**1.9*L/2; X,Yy=np.meshgrid(g,g-0.0); r=np.hypot(X,Yy); Z=np.zeros_like(X)
    for i in range(n):
        for j in range(n):
            p=Vector((X[i,j],Yy[i,j],0)); Z[i,j]=.10*N.fractal(p*.55,1,2,3)+.022*N.fractal(p*4,1,2,4)+.25*max(0,(p.length-6)/7)**2*(1+N.noise(p*.4))
    kap=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
    Z+=.13*np.exp(-((r-1.62)/.22)**2); ic=1-kap(.95,1.2,r); Z=Z*(1-ic)+ic*(.015+Z*.25)
    ang=np.degrees(np.arctan2(Yy,X)); gap=np.exp(-((((ang+90)+180)%360-180)/20)**2)*kap(.9,1.1,r)*(1-kap(1.7,2.1,r)); Z=Z*(1-gap)+gap*(.03+Z*.3)
    d=np.hypot((X-.35)/1.75,(Yy+3.15)/.8)+.13*np.sin(3*np.arctan2(Yy+3.15,X-.35)+1); buz=1-kap(.75,1.08,d); Z=Z*(1-buz)-.10*buz
    V=np.stack([X,Yy,Z],-1).reshape(-1,3); F=[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(n-1) for j in range(n-1)]
    kar=doku('kar','snow_02',.55); P=kar.node_tree.nodes['Principled BSDF']; P.inputs['Subsurface Weight'].default_value=.0
    G['zem']=mesh('zemin',V,F,sis(kar))
    # halkanın içi: toprak + yosun
    top=doku('toprak','worn_rock_natural_01',1.6,ruf='exr'); T=NT(top.node_tree); P=top.node_tree.nodes['Principled BSDF']; b=P.inputs['Base Color']; k=b.links[0].from_socket; ge=T.n('ShaderNodeNewGeometry'); no=T.n('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=5.5; no.inputs['Detail'].default_value=9; T.l(ge.outputs['Position'],no.inputs['Vector']); mr=T.n('ShaderNodeMapRange'); mr.inputs[1].default_value=.42; mr.inputs[2].default_value=.58; T.l(no.outputs[0],mr.inputs[0]); mx=T.n('ShaderNodeMix',data_type='RGBA'); T.l(mr.outputs[0],mx.inputs[0]); dk=T.n('ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY'); dk.inputs[0].default_value=1; T.l(k,dk.inputs[6]); dk.inputs[7].default_value=(.20,.17,.14,1); T.l(dk.outputs[2],mx.inputs[6]); mx.inputs[7].default_value=(.075,.13,.035,1); T.l(mx.outputs[2],b)
    m=90; q=np.linspace(-1.2,1.2,m); V=[];F=[]
    for i in range(m):
        for j in range(m):
            p=Vector((q[j],q[i],0)); rr=p.length; V.append((q[j],q[i],.075-.06*ss(.75,1.12,rr)+.022*N.fractal(p*5,1,2,4)+.05*math.exp(-(rr/.22)**2)-.1*ss(1.05,1.2,rr)))
    F=[(i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j) for i in range(m-1) for j in range(m-1) if math.hypot(q[j],q[i])<1.12]; mesh('ic',V,F,sis(top,.0))
    # yosun tutamları / ot
    otm=sis(yeni('ot',(.12,.26,.04),.5,Transmission_Weight=.0,Subsurface_Weight=.15)); V=[];F=[]
    for i in range(2600):
        a=R.uniform(0,6.283); rr=1.0*math.sqrt(R.random()); x,y=rr*math.cos(a),rr*math.sin(a)
        if N.noise(Vector((x*3,y*3,2)))<-.05 or rr<.07: continue
        h=R.uniform(.03,.085)*(1.1-.5*rr); b=R.uniform(0,6.283); w=.0035; dx,dy=math.cos(b),math.sin(b); e=R.uniform(.2,.7)*h; c=len(V); z=.06; V+=[(x-dy*w,y+dx*w,z),(x+dy*w,y-dx*w,z),(x+dx*e*.4+dy*w*.7,y+dy*e*.4-dx*w*.7,z+h*.6),(x+dx*e*.4-dy*w*.7,y+dy*e*.4+dx*w*.7,z+h*.6),(x+dx*e,y+dy*e,z+h)]; F+=[(c,c+1,c+2,c+3),(c+3,c+2,c+4)]
    mesh('otlar',V,F,otm)
    # buz
    bz=yeni('buz',(.30,.42,.50),.04,IOR=1.31,Coat_Weight=.6,Coat_Roughness=.03); T=NT(bz.node_tree); P=bz.node_tree.nodes['Principled BSDF']; g=T.n('ShaderNodeNewGeometry'); no=T.n('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=3; no.inputs['Detail'].default_value=10; no.inputs['Roughness'].default_value=.65; T.l(g.outputs['Position'],no.inputs['Vector']); mr=T.n('ShaderNodeMapRange'); mr.inputs[1].default_value=.45; mr.inputs[2].default_value=.75; mr.inputs[3].default_value=.03; mr.inputs[4].default_value=.35; T.l(no.outputs[0],mr.inputs[0]); T.l(mr.outputs[0],P.inputs['Roughness'])
    mesh('buz',[(-2.4,-4.6,-.012),(3,-4.6,-.012),(3,-1.9,-.012),(-2.4,-1.9,-.012)],[(0,1,2,3)],sis(bz))
    # fraktal ağaçlar
    ag=sis(yeni('agac',(.055,.045,.045),.85),.5)
    def agac(sd):
        r=random.Random(sd); V=[];F=[]
        def dal(p,d,l,w,k):
            n=6 if k>3 else 4; q=p.copy(); pr=None
            for s in range(4):
                u=d.orthogonal().normalized(); v=d.cross(u); ww=w*(1-.32*s/3); c=len(V)
                for i in range(n): a=6.283*i/n; V.append(q+(u*math.cos(a)+v*math.sin(a))*ww)
                if pr is not None: F.extend([(pr+i,pr+(i+1)%n,c+(i+1)%n,c+i) for i in range(n)])
                pr=c
                if s<3: d=(d+Vector((r.gauss(0,.1),r.gauss(0,.1),r.gauss(.03,.06)))).normalized(); q=q+d*l/3
            if k>0:
                for i in range(3 if k>1 and r.random()<.6 else 2):
                    ax=d.orthogonal().normalized(); ax.rotate(Matrix.Rotation(r.uniform(0,6.283),3,d)); e=d.copy(); e.rotate(Matrix.Rotation(r.uniform(.3,.85),3,ax)); dal(q-d*l*.03,e.normalized(),l*r.uniform(.66,.84),w*.64,k-1)
        dal(Vector((0,0,-.2)),Vector((0,0,1)),1.35,.12,6); return V,F
    TR=[agac(s) for s in (3,11,23)]; ME=[]
    for v,f in TR: o=mesh('agac',v,f,ag); ME.append(o.data); bpy.data.objects.remove(o)
    for x,y,s,k in ((-2.9,4.6,1.25,0),(3.3,5.4,1.35,1),(-5.2,7.5,1.5,2),(.9,8.6,1.4,0),(5.8,8.2,1.6,2),(-1.6,10,1.6,1),(-7.6,10.5,1.7,0),(3.2,11.5,1.7,2),(8.2,11.5,1.8,1),(-4.4,12,1.8,2),(-4.2,2.4,.9,1),(5.0,2.8,1.0,0)):
        o=bpy.data.objects.new('ag',ME[k]); sc.collection.objects.link(o); o.location=(x,y,0); o.scale=(s,)*3; o.rotation_euler=(0,0,R.uniform(0,6))
    # filiz
    yp=yeni('yaprak',(.16,.42,.05),.38,Subsurface_Weight=.0); T=NT(yp.node_tree); P=yp.node_tree.nodes['Principled BSDF']; tr=T.n('ShaderNodeBsdfTranslucent'); tr.inputs[0].default_value=(.42,.75,.10,1); ms=T.n('ShaderNodeMixShader'); ms.inputs[0].default_value=.42; T.l(P.outputs[0],ms.inputs[1]); T.l(tr.outputs[0],ms.inputs[2]); T.l(ms.outputs[0],yp.node_tree.nodes['Material Output'].inputs[0]); uv=T.n('ShaderNodeUVMap'); w=T.n('ShaderNodeTexWave',wave_type='BANDS',bands_direction='DIAGONAL'); w.inputs['Scale'].default_value=3.2; w.inputs['Distortion'].default_value=.6; T.l(uv.outputs[0],w.inputs[0]); b=T.n('ShaderNodeBump'); b.inputs['Strength'].default_value=.35; b.inputs['Distance'].default_value=.004; T.l(w.outputs[1],b.inputs['Height']); T.l(b.outputs[0],P.inputs['Normal']); T.l(b.outputs[0],tr.inputs['Normal']); sis(yp)
    sp=sis(yeni('sap',(.22,.42,.10),.45)); G['y']=[]
    kok=bpy.data.objects.new('kok',None); sc.collection.objects.link(kok); kok.location=(0,0,.1); G['kok']=kok; V=[];F=[]; S=14; n=8; H=.36
    ek=lambda u:Vector((.035*math.sin(u*2.4),.02*math.sin(u*3+1)-.017,H*u))
    for i in range(S+1):
        u=i/S; p=ek(u); w=.0105*(1-.5*u)
        for j in range(n): a=6.283*j/n; V.append(p+Vector((w*math.cos(a),w*math.sin(a),0)))
    F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(S) for j in range(n)]; o=mesh('sap',V,F,sp); o.parent=kok
    for i,(u,az,bo,en,ac) in enumerate(((.50,20,.150,.075,.95),(.50,205,.145,.072,.9),(.78,110,.150,.072,.78),(.78,292,.150,.07,.8),(.97,40,.095,.042,.42),(.97,222,.10,.044,.45))):
        V=[];F=[];A,B=18,8;UV=[]
        for k in range(A+1):
            t=k/A; w=en*math.sin(math.pi*min(1,t*.97+.02)**.78)**.9*(1-.25*t); x=t*bo
            for m2 in range(-B,B+1):
                s=m2/B; V.append((x,s*w*(1+.03*math.sin(t*40)),.02*math.sin(t*3.1)-.05*t*t+.32*abs(s)*w*(1-.4*t)-.006*(1-abs(s))**8)); UV.append((t,abs(s)))
        c=2*B+1; F=[(k*c+j,k*c+j+1,(k+1)*c+j+1,(k+1)*c+j) for k in range(A) for j in range(2*B)]
        o=mesh(f'y{i}',V,F,yp); l=o.data.uv_layers.new(name='UVMap'); l.data.foreach_set('uv',[x for lp in o.data.loops for x in UV[lp.vertex_index]]); o.parent=kok; o.location=ek(u); G['y'].append((o,math.radians(az),ac))
    # ışık
    wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; T=NT(wd.node_tree); bg=wd.node_tree.nodes['Background']; e=T.n('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(AS+'snow_field/snow_field_1k.hdr'); hs=T.n('ShaderNodeHueSaturation'); T.l(e.outputs[0],hs.inputs['Color']); hs.inputs['Saturation'].default_value=.6; tn=T.n('ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY'); tn.inputs[0].default_value=1; T.l(hs.outputs[0],tn.inputs[6]); T.l(tn.outputs[2],bg.inputs[0]); lp=T.n('ShaderNodeLightPath'); b2=T.n('ShaderNodeBackground'); ms=T.n('ShaderNodeMixShader'); T.l(lp.outputs[0],ms.inputs[0]); T.l(bg.outputs[0],ms.inputs[1]); T.l(b2.outputs[0],ms.inputs[2]); T.l(ms.outputs[0],wd.node_tree.nodes['World Output'].inputs[0]); G['bg'],G['ton'],G['gok']=bg,tn,b2
    def isik(ad,tip,**k):
        d=bpy.data.lights.new(ad,tip); o=bpy.data.objects.new(ad,d); sc.collection.objects.link(o)
        for a,v in k.items(): setattr(d,a,v)
        return o
    G['gun']=isik('gun','SUN',angle=.05,color=(1,.72,.45)); G['gun'].rotation_euler=(math.radians(66),0,math.radians(205+180-52))
    G['sic']=isik('sic','AREA',size=1.3,color=(1,.60,.30)); G['sic'].location=(0,.1,1.7); G['sic'].visible_glossy=False; G['sic'].visible_camera=False
    G['ic']=isik('icl','POINT',shadow_soft_size=.12,color=(1,.55,.24)); G['ic'].location=(0,-.75,.30); G['ic'].visible_glossy=False
    # ürünün yerini tutan gövde: yalnız gölge ve yansıma verir, görüntüye gerçek fotoğraf konur
    n=64; pr=[(0,0),(.235,0),(.25,.02),(.25,.20),(.215,.225),(.215,.285),(.19,.285),(0,.30)]; V=[(r*math.cos(6.2832*i/n),r*math.sin(6.2832*i/n),z) for r,z in pr for i in range(n)]; F=[(a*n+i,a*n+(i+1)%n,(a+1)*n+(i+1)%n,(a+1)*n+i) for a in range(len(pr)-1) for i in range(n)]; o=mesh('kap',V,F,yeni('kap',(.92,.66,.42),.25)); o.location=(.30,-3.0,-.012); o.visible_camera=False; G['kap']=o
    c=bpy.data.cameras.new('K'); o=bpy.data.objects.new('K',c); sc.collection.objects.link(o); sc.camera=o; G['cam']=o; c.dof.use_dof=True; c.sensor_fit='VERTICAL'; c.sensor_height=36
    return G
# --- zaman ---
KALK=[9.3,9.65,10.0,10.35,10.7]; OTUR=[12.5,12.95,13.45,13.9,14.8]
ASK=[(-.50,-1.8,.90),(.50,-1.8,.92),(-.47,-1.85,1.23),(.47,-1.85,1.25),(0,-1.75,1.52)]
def bak(o,p,h,egik=0): o.location=p; o.rotation_mode='QUATERNION'; o.rotation_quaternion=(Vector(h)-Vector(p)).to_track_quat('-Z','Y')
def an(G,t,plan=None):
    if plan is None: plan='A' if t<5.2 else 'B' if t<9.4 else 'C' if t<15.6 else 'D' if t<21.8 else 'E'
    # taşlar
    for i,(o,M) in enumerate(G['h']):
        k=ss(0,1.3,t-KALK[i]); d0=OTUR[i]-1.35; q=ss(0,1.35,t-d0); q=1-(1-q)**1.5 if q<1 else 1
        yr=Vector((ASK[i][0]*1.05,ASK[i][1]-.15,-.35)); hv=Vector(ASK[i])+Vector((0,0,.035*math.sin(t*1.5+i*1.7))); p=yr.lerp(hv,1-(1-k)**2)
        T=M.to_translation(); on=T+Vector((0,-.42,.02)); u=ss(0,.72,q); v=ss(.62,1,q); p=p.lerp(on,u).lerp(T,v); s=1-q
        rq=Euler((.5*s*math.sin(t*.7+i),.4*s*math.sin(t*.55+i*2),s*(.6*math.sin(t*.4+i*1.3)))).to_quaternion(); o.matrix_world=Matrix.Translation(p)@(M.to_quaternion()@rq).to_matrix().to_4x4(); o.scale=(1,1,1)
        vur=math.exp(-max(0,t-OTUR[i])/.75) if t>=OTUR[i]-.12 else 0; o['parla']=.10*ss(.3,1.2,t-KALK[i])*(1-ss(15.5,18,t))+1.1*vur*(ss(-.12,.02,t-OTUR[i])); o.update_tag()
    kap=ss(14.6,15.4,t); sak=ss(14.9,16.6,t)
    # filiz: rüzgârda titrer, duvar kapanınca durur, yaprakları açılır
    rz=lerp(1,.05,ss(13.9,15.4,t)); w=rz*(.30+.13*math.sin(t*2.3)+.07*math.sin(t*5.1+1)); G['kok'].rotation_euler=(-w*.75,w*.5*math.sin(t*1.7),0)
    for i,(o,az,ac) in enumerate(G['y']):
        kpl=.55*rz; o.rotation_euler=(rz*.22*math.sin(t*7.3+i*1.9),-(ac*.6+kpl)+rz*.16*math.sin(t*6.1+i*2.3)+.0,az); o.scale=(1,)*3
    # ışık
    s=lerp(.36,.42,sak); G['bg'].inputs[1].default_value=s; c=[lerp(a,b,sak) for a,b in zip((.50,.66,1.),(.74,.80,1.))]; G['ton'].inputs[7].default_value=(*c,1)
    f=[lerp(a,b,sak*.9) for a,b in zip((.085,.125,.20),(.36,.32,.32))]; G['gok'].inputs[0].default_value=(*f,1)
    for va,em in FOG: va.outputs[0].default_value=-lerp(.115,.05,sak); em.inputs[0].default_value=(*f,1)
    va=[x for x in FOG]
    G['gun'].data.energy=lerp(.0,4.2,sak); G['sic'].data.energy=lerp(1.5,27,sak); G['ic'].data.energy=lerp(3.5,16,ss(11.5,15.2,t))*lerp(1,.35,ss(15.6,17.5,t))
    # kamera
    K=G['cam']; D=K.data; h=lambda a:.006*math.sin(t*1.13+a)+.004*math.sin(t*2.41+a*2)
    if plan=='A': u=ss(-1.2,6.2,t); bak(K,(lerp(.75,.10,u)+h(0),lerp(-7.6,-5.3,u),lerp(1.05,.88,u)+h(2)),(0,-.6,lerp(.95,.62,u))); D.lens=42; D.dof.focus_distance=lerp(6.8,4.6,u); D.dof.aperture_fstop=2.4
    elif plan=='B': u=ss(4.4,10.2,t); bak(K,(lerp(-.62,-.38,u)+h(0),lerp(1.02,.92,u),lerp(.52,.46,u)+h(2)),(lerp(.06,.02,u),-.35,.33)); D.lens=30; D.dof.focus_distance=lerp(1.16,.98,u); D.dof.aperture_fstop=1.6
    elif plan=='C': u=ss(8.6,16.4,t); bak(K,(lerp(-.55,.12,u)+h(0),lerp(-5.6,-4.35,u),lerp(1.12,.92,u)+h(2)),(0,-1.35,lerp(1.17,.86,u))); D.lens=36; D.dof.focus_distance=lerp(3.7,3.15,u); D.dof.aperture_fstop=2.8
    elif plan=='D': u=ss(15.2,21.6,t); bak(K,(lerp(.95,0,u)+h(0)*(1-u),lerp(-1.75,-5.4,u),lerp(1.35,3.15,u)+h(2)*(1-u)),(0,lerp(0,-.12,u),lerp(.33,.33,u))); D.lens=lerp(40,44,u); D.dof.focus_distance=lerp(2.2,6.1,u); D.dof.aperture_fstop=lerp(2.,4,u)
    if plan=='E':
        u=ss(20,29,t); d=Vector((-.02,-2.35,.92)); p=Vector((.30,-3.0,.20)); bak(K,p+d*lerp(1.14,.98,u),p+Vector((0,0,.07))); D.lens=60; D.dof.focus_distance=(d*lerp(1.14,.98,u)).length-.2; D.dof.aperture_fstop=.55
    G['kap'].hide_render=plan!='E'
    if plan=='B': G['sic'].data.energy=8; G['ic'].data.energy=5
    if plan=='E': G['sic'].data.energy=30; G['gun'].data.energy=3.2
def ayar(w=720,h=1280,spp=24,th=2):
    s=bpy.context.scene; r=s.render; r.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.08; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=4; c.diffuse_bounces=2; c.glossy_bounces=2; c.transmission_bounces=2; c.sample_clamp_indirect=3; c.caustics_reflective=c.caustics_refractive=False
    r.resolution_x,r.resolution_y,r.resolution_percentage=w,h,100; r.threads_mode='FIXED'; r.threads=th; r.use_persistent_data=True; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=.75; r.image_settings.file_format='PNG'; r.film_transparent=False; r.use_motion_blur=False
