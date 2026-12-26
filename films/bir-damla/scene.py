"""Bir Damla, İki Toprak. blender -b -P scene.py -- <A|B|C|D> <çıktı> <res%> <örnek> [kare,kare | baş-son]"""
import bpy, sys, math, random, json, pathlib
import numpy as np
from mathutils import Vector, Euler, Matrix, noise
SHOT, OUT, PCT, SPP = sys.argv[sys.argv.index("--")+1:][:4]
SEL = sys.argv[sys.argv.index("--")+5] if len(sys.argv) > sys.argv.index("--")+5 else None
AS = pathlib.Path(__file__).resolve().parents[2] / "outputs/bevira/assets"
FPS = 24; LEN = {"A": 80, "B": 176, "C": 34, "D": 122}[SHOT]
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene; COL = S.collection
R = random.Random(7); N = np.random.default_rng(7)

# ---------- malzeme ----------
def mat(name, **kw):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    for k, v in kw.items(): b.inputs[k.replace("_", " ")].default_value = v
    return m, m.node_tree, b
FOG = None
def fog_group():
    g = bpy.data.node_groups.new("Fog", "ShaderNodeTree")
    g.interface.new_socket("S", in_out="INPUT", socket_type="NodeSocketShader")
    g.interface.new_socket("S", in_out="OUTPUT", socket_type="NodeSocketShader")
    n, l = g.nodes, g.links
    i, o = n.new("NodeGroupInput"), n.new("NodeGroupOutput")
    cd = n.new("ShaderNodeCameraData"); mr = n.new("ShaderNodeMapRange"); mr.name = "range"
    mr.inputs[1].default_value, mr.inputs[2].default_value = 2.5, 11; mr.inputs[4].default_value = .8
    lp = n.new("ShaderNodeLightPath"); mu = n.new("ShaderNodeMath"); mu.operation = "MULTIPLY"
    em = n.new("ShaderNodeEmission"); em.name = "col"; mx = n.new("ShaderNodeMixShader")
    l.new(cd.outputs["View Distance"], mr.inputs[0]); l.new(mr.outputs[0], mu.inputs[0]); l.new(lp.outputs[0], mu.inputs[1])
    l.new(mu.outputs[0], mx.inputs[0]); l.new(i.outputs[0], mx.inputs[1]); l.new(em.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], o.inputs[0])
    return g
def finish(m, shader):
    nt = m.node_tree; out = nt.nodes["Material Output"]
    if FOG:
        f = nt.nodes.new("ShaderNodeGroup"); f.node_tree = FOG
        nt.links.new(shader, f.inputs[0]); shader = f.outputs[0]
    nt.links.new(shader, out.inputs[0])
def leafy(name, lo, hi, trans=.35, rough=.5, spec=.35, var=.25):
    """Köşe rengi 'v' (0 dip, 1 uç) ile geçişli, ışığı geçiren yaprak/taç yaprağı."""
    m, nt, b = mat(name, Roughness=rough); b.inputs["Specular IOR Level"].default_value = spec
    n, l = nt.nodes, nt.links
    at = n.new("ShaderNodeAttribute"); at.attribute_name = "v"
    mx = n.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.inputs[6].default_value = (*lo, 1); mx.inputs[7].default_value = (*hi, 1)
    l.new(at.outputs["Fac"], mx.inputs[0])
    oi = n.new("ShaderNodeObjectInfo"); hs = n.new("ShaderNodeHueSaturation")
    mr = n.new("ShaderNodeMapRange"); mr.inputs[3].default_value = 1-var; mr.inputs[4].default_value = 1+var
    l.new(oi.outputs["Random"], mr.inputs[0]); l.new(mr.outputs[0], hs.inputs["Value"]); l.new(mx.outputs[2], hs.inputs["Color"])
    l.new(hs.outputs[0], b.inputs["Base Color"])
    if SHOT != "B":
        w_ = n.new("ShaderNodeTexNoise"); w_.inputs["Scale"].default_value = 38; w_.inputs["Detail"].default_value = 5; tc_ = n.new("ShaderNodeTexCoord"); l.new(tc_.outputs["Object"], w_.inputs[0])
        bp_ = n.new("ShaderNodeBump"); bp_.inputs["Strength"].default_value = .22; bp_.inputs["Distance"].default_value = .012; l.new(w_.outputs[0], bp_.inputs["Height"]); l.new(bp_.outputs[0], b.inputs["Normal"])
    t = n.new("ShaderNodeBsdfTranslucent"); l.new(hs.outputs[0], t.inputs[0])
    ms = n.new("ShaderNodeMixShader"); ms.inputs[0].default_value = trans
    l.new(b.outputs[0], ms.inputs[1]); l.new(t.outputs[0], ms.inputs[2]); finish(m, ms.outputs[0]); return m
def glass(name, ior=1.33, tint=(1, 1, 1)):
    m, nt, b = mat(name); n, l = nt.nodes, nt.links
    g = n.new("ShaderNodeBsdfGlass"); g.inputs["IOR"].default_value = ior; g.inputs["Roughness"].default_value = 0; g.inputs[0].default_value = (*tint, 1)
    t = n.new("ShaderNodeBsdfTransparent"); lp = n.new("ShaderNodeLightPath"); mx = n.new("ShaderNodeMixShader")
    l.new(lp.outputs["Is Shadow Ray"], mx.inputs[0]); l.new(g.outputs[0], mx.inputs[1]); l.new(t.outputs[0], mx.inputs[2])
    l.new(mx.outputs[0], n["Material Output"].inputs[0]); return m

# ---------- geometri ----------
def mesh(name, V, F, m, v=None, smooth=True):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in V], [], [tuple(f) for f in F])
    if v is not None:
        me.attributes.new("v", "FLOAT", "POINT").data.foreach_set("value", np.asarray(v, "f"))
    if m: me.materials.append(m)
    if smooth: me.shade_smooth()
    return me
def obj(me, loc=(0, 0, 0), rot=(0, 0, 0), sc=1, col=None, parent=None):
    o = bpy.data.objects.new(me.name if me else "e", me); o.location = loc; o.rotation_euler = rot
    o.scale = (sc,)*3 if isinstance(sc, (int, float)) else sc
    (col or COL).objects.link(o); o.parent = parent; return o
def sub(o, k=2):
    m = o.modifiers.new("s", "SUBSURF"); m.levels = m.render_levels = k; return o
def merge(parts):
    V, F, A, k = [], [], [], 0
    for v, f, a in parts:
        V.append(v); F.append(f+k); A.append(a); k += len(v)
    return np.concatenate(V), np.concatenate(F), np.concatenate(A)
def gridf(nu, nv):
    return np.array([[j*nu+i, j*nu+i+1, (j+1)*nu+i+1, (j+1)*nu+i] for j in range(nv-1) for i in range(nu-1)])
def petal(L, W, op, curl, cup, nu=7, nv=8, seed=0):
    v = np.linspace(0, 1, nv); ang = op*(.25+1.0*v)+curl*v**5
    r = np.concatenate([[0], np.cumsum(np.sin(ang[1:])*L/(nv-1))]); z = np.concatenate([[0], np.cumsum(np.cos(ang[1:])*L/(nv-1))])
    w = W*np.clip(np.sin(np.pi*(.08+.72*v**.9)), 0, 1)**.75; u = np.linspace(-1, 1, nu)
    U, VV = np.meshgrid(u, v); X = U*w[:, None]; ph = seed*1.7
    ve = VV*(1-.30*np.abs(U)**2.6*VV**1.5)+.02*np.cos(5*U+ph)*VV**4      # yuvarlak uç
    Y = np.interp(ve, v, r)-cup*(X**2)/max(W, .01)+.035*L*np.sin(3*U+ph)*VV**2
    Z = np.interp(ve, v, z)+.022*L*np.sin(4*U+ph*2)*VV**3
    return np.stack([X, Y, Z], -1).reshape(-1, 3), gridf(nu, nv), VV.reshape(-1)
def rotz(P, a): c, s = math.cos(a), math.sin(a); return P@np.array([[c, s, 0], [-s, c, 0], [0, 0, 1]])
def rose(n=30, hi=True, openk=1.0):
    ps = []
    for i in range(n):
        t = i/(n-1); L = .42+.6*t**.8; W = .2+.36*t
        P, F, A = petal(L, W, math.radians(4+66*t**1.25)*openk, math.radians(10+55*t), .55-.35*t, *((13, 13) if hi else (4, 5)), seed=i)
        P = P+np.array([0, .02+.08*t, .12*(1-t)]); ps.append((rotz(P, i*2.39996+R.uniform(-.15, .15)), F, A))
    return merge(ps)
def leaf(L=1, W=.28, fold=.25, bend=.5, nu=3, nv=6):
    v = np.linspace(0, 1, nv); w = W*np.sin(np.pi*np.clip(v, 0.02, .985)**.85)**.85; u = np.linspace(-1, 1, nu)
    U, VV = np.meshgrid(u, v); X = U*w[:, None]
    return np.stack([X, VV*L*(1-.12*bend*VV), np.abs(X)*fold*2-bend*.35*L*VV**2], -1).reshape(-1, 3), gridf(nu, nv), VV.reshape(-1)*.7+.3*(1-np.abs(U)).reshape(-1)
def rand_euler(x, y, z): return np.array(Euler((x, y, z)).to_matrix())
def bush(n, rx, ry, h, size, upright, tips=0.0):
    ps = []
    for i in range(n):
        a = R.uniform(0, 2*math.pi); e = math.asin(R.uniform(.0, 1)); k = R.uniform(.82, 1.0)
        d = np.array([math.cos(a)*math.cos(e), math.sin(a)*math.cos(e), math.sin(e)])
        tip = R.random() < tips*max(0, d[2])
        P, F, A = leaf(size*R.uniform(.7, 1.2), size*.3, bend=R.uniform(.1, .8), nv=4)
        P = P@rand_euler((R.uniform(.7, 1.4) if tip else upright*R.uniform(.2, 1.1)), R.uniform(-.4, .4), a-math.pi/2+R.uniform(-.7, .7)).T
        ps.append((P+d*np.array([rx, ry, h])*k, F, A*.55+(.45 if tip else .25*k*max(0, d[2]))))
    return merge(ps)

def build_planet(M, RAD=12.0):
    """Yarısı gül, yarısı çay; aralarında su. X ekseni etrafında döner. Koleksiyon döndürür."""
    pc = bpy.data.collections.new("planet"); root = obj(None, col=pc); root.name = "root"
    vr = []
    for k in range(4):
        P, F, A = bush(330, .52, .5, .55, .24, .7)
        g = [(P, F, A)]; me = mesh(f"rb{k}", P, F, M["rleaf"], A)
        ro = []
        for _ in range(17):
            a = R.uniform(0, 6.28); e = R.uniform(.35, 1.5); d = np.array([math.cos(a)*math.cos(e)*.54, math.sin(a)*math.cos(e)*.52, math.sin(e)*.6])
            Q, F2, A2 = roselo; s = R.uniform(.14, .23)
            T = np.array(Vector((d[0], d[1], d[2]*1.3)).to_track_quat("Z", "Y").to_matrix())
            ro.append(((Q*s)@T.T+d, F2, A2))
        vr.append((me, mesh(f"rf{k}", *merge(ro)[:2], M["petal"], merge(ro)[2])))
    vt = [mesh(f"tb{k}", *(lambda b: (b[0], b[1], M["tea"], b[2]))(bush(620, .60, .55, .62, .19, .9, tips=.75))) for k in range(4)]
    vh = [mesh(f"core{k}", *core(k), M["core"]) for k in range(1)]
    gap = .13; x = -10.32
    while x < 10.4:
        rr = math.sqrt(RAD**2-x*x); st = .78/rr; nA = int(2*math.pi/st)
        for i in range(nA):
            th = 2*math.pi*i/nA; half = math.sin(th)          # >0 gül, <0 çay
            if abs(half) < gap: continue
            nrm = Vector((x/RAD, -math.cos(th)*rr/RAD, math.sin(th)*rr/RAD))
            q = nrm.to_track_quat("Z", "X") if False else Matrix((Vector((1, 0, 0)).cross(nrm).cross(nrm).normalized()*-1, nrm.cross(Vector((1, 0, 0))).normalized(), nrm)).transposed().to_quaternion()
            p = nrm*RAD; s = R.uniform(.88, 1.12)
            if half > 0:
                a, b = vr[R.randrange(4)]; e = Matrix.Rotation(R.uniform(0, 6.28), 3, "Z").to_quaternion()
                for me in (a, b):
                    o = obj(me, p, (0, 0, 0), s, pc, root); o.rotation_mode = "QUATERNION"; o.rotation_quaternion = q@e
            else:
                o = obj(vt[R.randrange(4)], p, (0, 0, 0), s, pc, root); o.rotation_mode = "QUATERNION"; o.rotation_quaternion = q
                o = obj(vh[0], p, (0, 0, 0), s, pc, root); o.rotation_mode = "QUATERNION"; o.rotation_quaternion = q
        x += 1.72
    bpy.ops.mesh.primitive_uv_sphere_add(segments=420, ring_count=210, radius=RAD); g = bpy.context.object
    for v in g.data.vertices:                                    # displacement: toprak kabarır, su düz kalır
        k = min(1, max(0, (abs(v.co.z)/RAD-.115)*14))
        v.co *= 1+k*(.035*noise.fractal(v.co*1.3, 1, 2, 4)+.025*noise.noise(v.co*7))/RAD-(1-k)*.004
    for kind, zz in (("rleaf", 1), ("tea", -1)):
        tr = [tree(M[kind]) for _ in range(3)]
        for i in range(34):
            th = R.uniform(.24, math.pi-.24)*zz; x = R.choice([-.86, 2.58, -.86, 2.58, -2.58, 4.3, -4.3, 6.0, -6.0]); rr = math.sqrt(RAD**2-x*x)
            nr = Vector((x/RAD, -math.cos(th)*rr/RAD, math.sin(th)*rr/RAD)); q = nr.to_track_quat("Z", "Y")@Matrix.Rotation(R.uniform(0, 6), 3, "Z").to_quaternion()
            sc = R.uniform(.75, 1.15); w_, l_ = tr[R.randrange(3)]
            for me in (w_, l_): o = obj(me, nr*(RAD-.05), (0, 0, 0), sc, pc, root); o.rotation_mode = "QUATERNION"; o.rotation_quaternion = q
    g.data.shade_smooth(); g.data.materials.append(M["ground"]); COL.objects.unlink(g); pc.objects.link(g); g.parent = root
    return pc, root
BARK = []
def tree(leafm, depth=6):
    """Fraktal ağaç: her dal, kendine benzeyen 2-3 dala ayrılır."""
    if not BARK: m, nt, b = mat("bark", Base_Color=(.10, .06, .035, 1), Roughness=.95); finish(m, b.outputs[0]); BARK.append(m)
    V, F, lv = [], [], []
    def grow(p, d, L, rad, k):
        q = p+d*L; a = d.to_track_quat("Z", "Y").to_matrix(); b0 = len(V)
        for c_, r_ in ((p, rad), (q, rad*.68)):
            for i in range(6): V.append(c_+a@Vector((math.cos(i*math.pi/3)*r_, math.sin(i*math.pi/3)*r_, 0)))
        for i in range(6): F.append((b0+i, b0+(i+1) % 6, b0+6+(i+1) % 6, b0+6+i))
        if k <= 2:
            for _ in range(7):
                P, G, A_ = leaf(R.uniform(.10, .17), .042, nv=3); lv.append((P@rand_euler(R.uniform(-1, 1.4), R.uniform(-.8, .8), R.uniform(0, 6.3)).T+np.array(p.lerp(q, R.uniform(.2, 1.1)))+N.normal(0, .035, 3), G, A_))
        if k == 0: return
        for i in range(3 if k > 3 else 2):
            az = i*2.4+R.uniform(0, 6.3) if k < depth else i*2.1; sp = R.uniform(.35, .75)
            grow(q, (a@Vector((math.cos(az)*math.sin(sp), math.sin(az)*math.sin(sp), math.cos(sp)))+Vector((0, 0, .12))).normalized(), L*R.uniform(.68, .82), rad*.66, k-1)
    grow(Vector((0, 0, 0)), Vector((0, 0, 1)), .62, .065, depth); P, G, A_ = merge(lv)
    return mesh("bark", V, F, BARK[0]), mesh("crown", P, G, leafm, A_*.8)
def core(k):
    V, F = [], []; n, m = 14, 5
    for j in range(m):
        e = j/(m-1)*math.pi/2
        for i in range(n): a = i/n*2*math.pi; V.append((math.cos(a)*math.cos(e)*.52, math.sin(a)*math.cos(e)*.5, math.sin(e)*.54))
    for j in range(m-1):
        for i in range(n): F.append((j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i))
    return V, F
def ground_mat():
    m, nt, b = mat("ground", Roughness=.9); n, l = nt.nodes, nt.links
    tc = n.new("ShaderNodeTexCoord"); sx = n.new("ShaderNodeSeparateXYZ"); l.new(tc.outputs["Object"], sx.inputs[0])
    ns = n.new("ShaderNodeTexNoise"); ns.inputs["Scale"].default_value = 3.5; ns.inputs["Detail"].default_value = 6; l.new(tc.outputs["Object"], ns.inputs[0])
    def ramp(stops):
        c = n.new("ShaderNodeValToRGB"); e = c.color_ramp.elements
        while len(e) < len(stops): e.new(.5)
        for q, (p, col) in zip(e, stops): q.position = p; q.color = (*col, 1)
        return c
    z = n.new("ShaderNodeMath"); z.operation = "MULTIPLY_ADD"; z.inputs[1].default_value = 1/24; z.inputs[2].default_value = .5; l.new(sx.outputs[2], z.inputs[0])
    nz = n.new("ShaderNodeMath"); nz.operation = "MULTIPLY_ADD"; nz.inputs[1].default_value = .03; l.new(ns.outputs[0], nz.inputs[0]); l.new(z.outputs[0], nz.inputs[2])
    c = ramp([(.445, (.15, .15, .06)), (.47, (.17, .17, .07)), (.482, (.015, .10, .11)), (.545, (.02, .12, .13)), (.557, (.5, .33, .2)), (.60, (.20, .10, .045))]); l.new(nz.outputs[0], c.inputs[0])
    w = ramp([(.476, (0, 0, 0)), (.483, (1, 1, 1)), (.545, (1, 1, 1)), (.552, (0, 0, 0))]); l.new(nz.outputs[0], w.inputs[0])
    hs = n.new("ShaderNodeHueSaturation"); l.new(c.outputs[0], hs.inputs["Color"]); mr = n.new("ShaderNodeMapRange"); mr.inputs[3].default_value = .5; mr.inputs[4].default_value = 1.5
    l.new(ns.outputs[0], mr.inputs[0]); l.new(mr.outputs[0], hs.inputs["Value"]); l.new(hs.outputs[0], b.inputs["Base Color"])
    fl_ = n.new("ShaderNodeTexNoise"); fl_.inputs["Scale"].default_value = .45; l.new(tc.outputs["Object"], fl_.inputs[0])     # akış yönü
    vs = n.new("ShaderNodeVectorMath"); vs.operation = "SCALE"; vs.name = "flow"; l.new(fl_.outputs["Color"], vs.inputs[0]); va = n.new("ShaderNodeVectorMath"); l.new(tc.outputs["Object"], va.inputs[0]); l.new(vs.outputs[0], va.inputs[1])
    rp = n.new("ShaderNodeTexNoise"); rp.noise_dimensions = "4D"; rp.name = "ripple"; rp.inputs["Scale"].default_value = 5; rp.inputs["Detail"].default_value = 3; l.new(va.outputs[0], rp.inputs[0])
    for f_, v_ in ((1, 0), (200, 1)): vs.inputs["Scale"].default_value = .6+v_*3.2; vs.inputs["Scale"].keyframe_insert("default_value", frame=f_); rp.inputs["W"].default_value = v_*2.5; rp.inputs["W"].keyframe_insert("default_value", frame=f_)
    ro = n.new("ShaderNodeMapRange"); ro.inputs[3].default_value = .95; ro.inputs[4].default_value = .06; l.new(w.outputs[0], ro.inputs[0]); l.new(ro.outputs[0], b.inputs["Roughness"])
    bp = n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .25; bp.inputs["Distance"].default_value = .1; hm = n.new("ShaderNodeMix"); l.new(w.outputs[0], hm.inputs[0]); l.new(ns.outputs[0], hm.inputs[2]); l.new(rp.outputs[0], hm.inputs[3])
    l.new(hm.outputs[0], bp.inputs["Height"]); l.new(bp.outputs[0], b.inputs["Normal"])
    finish(m, b.outputs[0]); return m

# ---------- ışık / gökyüzü ----------
def sky(stops, strength=1.0):
    w = bpy.data.worlds.new("W"); S.world = w; w.use_nodes = True; n, l = w.node_tree.nodes, w.node_tree.links
    tc = n.new("ShaderNodeTexCoord"); sx = n.new("ShaderNodeSeparateXYZ"); l.new(tc.outputs["Generated"], sx.inputs[0])
    c = n.new("ShaderNodeValToRGB"); c.name = "ramp"; e = c.color_ramp.elements
    while len(e) < len(stops): e.new(.5)
    for q, (p, col) in zip(e, stops): q.position = p; q.color = (*col, 1)
    mr = n.new("ShaderNodeMapRange"); mr.inputs[1].default_value = -1; l.new(sx.outputs[2], mr.inputs[0]); l.new(mr.outputs[0], c.inputs[0])
    l.new(c.outputs[0], n["Background"].inputs[0]); n["Background"].inputs[1].default_value = strength; return c
def light(kind, loc, tgt, energy, col, size=1):
    d = bpy.data.lights.new(kind, kind); d.energy = energy; d.color = col
    if kind == "AREA": d.size = size; d.shape = "DISK"
    if kind == "SUN": d.angle = size
    o = bpy.data.objects.new(kind, d); COL.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(tgt)-Vector(loc)).to_track_quat("-Z", "Y").to_euler(); return o
def camera(lens=35):
    c = bpy.data.cameras.new("C"); c.lens = lens; c.sensor_fit = "VERTICAL"; c.sensor_height = 36; c.clip_start = .005
    o = bpy.data.objects.new("C", c); COL.objects.link(o); S.camera = o; o.rotation_mode = "QUATERNION"; return o
def smooth(a, b, x): t = min(1, max(0, (x-a)/(b-a))); return t*t*t*(t*(6*t-15)+10)
def lerp(a, b, t): return a+(b-a)*t
def mix3(a, b, t): return tuple(lerp(p, q, t) for p, q in zip(a, b))
def aim(cam, loc, tgt, f, roll=0):
    cam.location = loc; q = (Vector(tgt)-Vector(loc)).to_track_quat("-Z", "Y"); q = q@Matrix.Rotation(roll, 3, "Z").to_quaternion()
    if hasattr(aim, "q") and aim.q.dot(q) < 0: q.negate()
    aim.q = q.copy(); cam.rotation_quaternion = q; cam.keyframe_insert("location", frame=f); cam.keyframe_insert("rotation_quaternion", frame=f)

PINK_LO, PINK_HI = (.62, .035, .13), (.93, .30, .42)
def mats():
    return {"petal": leafy("petal", PINK_LO, PINK_HI, .42, .45, .3, .18), "rleaf": leafy("rleaf", (.02, .06, .015), (.09, .20, .045)),
            "tea": leafy("tea", (.015, .07, .01), (.33, .56, .07), .38, .38, .5, .12), "ground": ground_mat(),
            "core": (lambda m: (finish(m[0], m[2].outputs[0]), m[0])[1])(mat("core", Base_Color=(.012, .04, .008, 1), Roughness=1))}
roselo = rose(13, False, .95)
WARM, COOL = (1.0, .62, .36), (.72, .90, .86)

if SHOT == "B":
    FOG = fog_group(); M = mats(); pc, root = build_planet(M); COL.children.link(pc)
    ramp = sky([(0, WARM), (.47, WARM), (.56, (.95, .66, .55)), (.8, (.45, .5, .72))], 1.15)
    light("SUN", (3, -6, 6), (0, 0, 0), 1.3, (1, .84, .82), .3)
    sun = light("SUN", (-5, 14, 4.6), (0, 0, 0), 6, (1, .72, .45), .03)
    sm, nt, b = mat("sun"); em = nt.nodes.new("ShaderNodeEmission"); em.inputs[0].default_value = (1, .74, .42, 1); em.inputs[1].default_value = 14
    nt.links.new(em.outputs[0], nt.nodes["Material Output"].inputs[0])
    bpy.ops.mesh.primitive_uv_sphere_add(radius=2.0, location=(-9, 60, 13.5)); disc = bpy.context.object; disc.data.materials.append(sm); disc.data.shade_smooth(); disc.visible_diffuse = disc.visible_shadow = False
    cl, nt, b = mat("mist"); n, l = nt.nodes, nt.links; tc = n.new("ShaderNodeTexCoord"); oi = n.new("ShaderNodeObjectInfo"); no = n.new("ShaderNodeTexNoise"); no.noise_dimensions = "4D"; no.inputs["Scale"].default_value = 2.6; no.inputs["Detail"].default_value = 6
    l.new(tc.outputs["UV"], no.inputs[0]); mw = n.new("ShaderNodeMath"); mw.operation = "MULTIPLY"; mw.inputs[1].default_value = 9; l.new(oi.outputs["Random"], mw.inputs[0]); l.new(mw.outputs[0], no.inputs["W"])
    gr = n.new("ShaderNodeTexGradient"); gr.gradient_type = "SPHERICAL"; mp = n.new("ShaderNodeMapping"); mp.inputs[1].default_value = (-1, -1, 0); mp.inputs[3].default_value = (2, 2, 1); l.new(tc.outputs["UV"], mp.inputs[0]); l.new(mp.outputs[0], gr.inputs[0])
    mr = n.new("ShaderNodeMapRange"); mr.inputs[1].default_value = .42; mr.inputs[2].default_value = .72; l.new(no.outputs[0], mr.inputs[0]); mm = n.new("ShaderNodeMath"); mm.operation = "MULTIPLY"; l.new(mr.outputs[0], mm.inputs[0]); l.new(gr.outputs[1], mm.inputs[1])
    ce = n.new("ShaderNodeEmission"); ce.inputs[0].default_value = (1, .90, .84, 1); tp = n.new("ShaderNodeBsdfTransparent"); mx = n.new("ShaderNodeMixShader"); l.new(mm.outputs[0], mx.inputs[0]); l.new(tp.outputs[0], mx.inputs[1]); l.new(ce.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], n["Material Output"].inputs[0])
    for i in range(9):
        bpy.ops.mesh.primitive_plane_add(size=1, location=(R.uniform(-15, 15), R.uniform(24, 40), R.uniform(8.5, 18)), rotation=(math.pi/2, 0, 0)); o = bpy.context.object; o.scale = (R.uniform(12, 22), R.uniform(3, 5.5), 1); o.data.materials.append(cl); o.visible_shadow = o.visible_diffuse = False
        o.keyframe_insert("location", frame=1); o.location.x += R.uniform(.8, 2); o.keyframe_insert("location", frame=LEN)
    cam = camera(24); T0, T1 = math.radians(52), math.radians(-46)   # gülden çaya
    root.rotation_mode = "XYZ"
    tm, tnt, tb = mat("dummy")
    fl = []                                                          # uçuşan yapraklar
    pme = mesh("fp", *(lambda p: (p[0], p[1], M["petal"], p[2]))(petal(.11, .055, .5, .8, .5, 5, 6)))
    lme = mesh("fl", *(lambda p: (p[0], p[1], M["tea"], p[2]))(leaf(.13, .035)))
    for i in range(70): fl.append((obj(pme if i < 48 else lme), R.uniform(-2.2, 2.2), R.uniform(0, 1), R.uniform(.35, 3.2), R.uniform(0, 6.28), R.uniform(.8, 2), i < 48))
    c0 = 12.0
    for f in range(1, LEN+1):
        t = (f-1)/(LEN-1); e = lerp(t, smooth(0, 1, t), .35); th = lerp(T0, T1, e)
        root.rotation_euler = (math.pi/2-th-math.pi/2, 0, 0) if False else (-(th-math.pi/2)+0, 0, 0); root.keyframe_insert("rotation_euler", frame=f)
        mid = smooth(.36, .5, t)*(1-smooth(.56, .72, t)); g = smooth(.44, .62, t)
        h = 1.02+1.15*mid+.10*math.sin(t*9); x = .86+.12*math.sin(t*7)
        aim(cam, (x, 0, c0+h), (x+.10*math.sin(t*5)-.1, 5, c0+h-1.25-.6*mid), f, roll=.10*math.sin(t*2*math.pi)-.16*mid)
        ho = mix3(WARM, COOL, g); up = mix3((.95, .60, .50), (.62, .84, .88), g); ze = mix3((.42, .45, .70), (.25, .52, .62), g)
        for q, c in zip(ramp.color_ramp.elements, (ho, ho, up, ze)): q.color = (*c, 1); q.keyframe_insert("color", frame=f)
        FOG.nodes["col"].inputs[0].default_value = (*tuple(v*.85 for v in ho), 1); FOG.nodes["col"].inputs[0].keyframe_insert("default_value", frame=f)
        sun.data.color = mix3((1, .66, .38), (1, .93, .78), g); sun.data.keyframe_insert("color", frame=f)
        em.inputs[0].default_value = (*mix3((1, .62, .30), (1, .95, .82), g), 1); em.inputs[0].keyframe_insert("default_value", frame=f)
        for o, px, ph, pz, sp, k, isp in fl:
            y = 7-((ph*8+t*9*k*.8) % 8); vis = (1-g) if isp else g
            o.location = (px+.35*math.sin(t*6*k+sp), y, c0-.5*(y/3.4)**2*.35+pz+.25*math.sin(t*8+sp)); o.rotation_euler = (sp+t*8*k, sp*2+t*5, t*7*k)
            o.scale = (max(.001, vis),)*3
            for a in ("location", "rotation_euler", "scale"): o.keyframe_insert(a, frame=f)
    cam.data.dof.use_dof = True; cam.data.dof.focus_distance = 4.5; cam.data.dof.aperture_fstop = 1.1

import os
if os.environ.get("HIDE"):                                            # hata ayıklama: HIDE=bark,tea ...
    for o in bpy.data.objects:
        if o.type == "MESH" and o.data.materials and o.data.materials[0].name.split(".")[0] in os.environ["HIDE"].split(","): o.hide_render = True
if SHOT in "AC":
    M = mats(); pc, root = build_planet(M); root.rotation_euler = (0, 0, .25)
    if SHOT == "A": sky([(0, (.35, .12, .12)), (.42, (.75, .32, .26)), (.55, (1, .68, .45)), (.8, (.65, .55, .7))], 1.05)
    else: sky([(0, (.05, .14, .06)), (.42, (.22, .42, .20)), (.55, (.80, .95, .80)), (.8, (.5, .75, .8))], 1.05)
    DR = .30; D = obj(None); D.name = "drop"                          # damla yarıçapı
    ins = obj(None, sc=DR*.66/12.6, parent=D); ins.instance_type = "COLLECTION"; ins.instance_collection = pc
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=64, radius=DR); d = bpy.context.object; d.data.shade_smooth(); d.data.materials.append(glass("water")); d.parent = D
    for v in d.data.vertices:
        z = v.co.z/DR
        if z > 0: k = 1-.42*z**2.4; v.co.x *= k; v.co.y *= k; v.co.z *= 1+.30*z**2
    light("SUN", (2.5, -5, 3.5), (0, 0, 0), 3.2, (1, .92, .86), .1); light("SUN", (-3, 5, 3), (0, 0, 0), 4.5, (1, .75, .5) if SHOT == "A" else (1, .96, .85), .05)
    light("AREA", (2.2, -2.5, 2), (0, 0, 0), 60, (1, .85, .8), 2)
    cam = camera(60)
    if SHOT == "A":
        P, F, A = rose(34, True); h = sub(obj(mesh("hero", P*1.35, F, M["petal"], A), (.62, 2.1, .80), (math.radians(58), math.radians(-24), .3)), 1)
        for i in range(5):
            Q = rose(24, False); obj(mesh("bg", Q[0]*1.1, Q[1], M["petal"], Q[2]), (R.uniform(-2.6, 2.6), R.uniform(3.5, 6), R.uniform(-2.2, 2.4)), (R.uniform(.5, 1.6), R.uniform(-.5, .5), R.uniform(0, 6)))
        lf = leaf(1, .3, nu=5, nv=12)
        for i in range(12): obj(mesh("lf", lf[0]*R.uniform(.9, 1.5), lf[1], M["rleaf"], lf[2]), (R.uniform(-2, 2), R.uniform(1.4, 4.5), R.uniform(-2.4, 1)), (R.uniform(0, 2), R.uniform(-1, 1), R.uniform(0, 6)))
        # damlayı tutan taç yaprağı
        P, F, A = petal(1.5, .55, math.radians(100), math.radians(35), .3, 21, 24, 3); P = P-P[(23*21)+10]
        sub(obj(mesh("tip", rotz(P, math.pi)+np.array([0, 0, DR*1.27]), F, M["petal"], A)), 1)
        D.location = (0, 0, 0)
        for f in range(1, LEN+1):
            t = (f-1)/(LEN-1); p = smooth(0, 1, t)*.55+.45*t**3.2; dist = lerp(3.1, .36, p)
            aim(cam, (.22*(1-p), -dist, .10*(1-p)), (0, 0, .10*(1-p)), f, .05*(1-p))
            s = 1+.015*math.sin(t*22); D.scale = (1/s**.5, 1/s**.5, s); D.keyframe_insert("scale", frame=f)
            root.rotation_euler.x = math.radians(38+40*t); root.keyframe_insert("rotation_euler", frame=f)
        cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = 2.2; cam.data.dof.focus_object = D
    else:
        lf = leaf(2.4, .36, .05, .75, nu=9, nv=30); P = lf[0]-lf[0][29*9+4]
        obj(mesh("tl", rotz(P, math.pi*.93)+np.array([0, 0, DR*1.27]), lf[1], M["tea"], lf[2]*.8), (0, 0, 0))
        for i in range(26): obj(mesh("lf", *(lambda q: (q[0]*R.uniform(1, 2), q[1], M["tea"], q[2]))(leaf(1, .24, nu=5, nv=12))), (R.uniform(-2.4, 2.4), R.uniform(2, 5.5), R.uniform(-3.6, 1.8)), (R.uniform(.3, 1.6), R.uniform(-1, 1), R.uniform(0, 6)))
        for f in range(1, LEN+1):
            t = (f-1)/(LEN-1); out = 1-(1-min(1, t/.62))**3; fall = max(0, t-.62)/.38; dz = -2.7*fall**2
            s = 1+.10*smooth(.35, .62, t)-(.06*math.sin(fall*14) if fall else 0); D.scale = (1/s**.5, 1/s**.5, s); D.location = (0, 0, dz-(s-1)*.1)
            D.keyframe_insert("scale", frame=f); D.keyframe_insert("location", frame=f)
            dist = lerp(.40, 2.7, out); aim(cam, (-.15*out, -dist, .06*out+dz*.35), (0, 0, .05*out+dz*.62), f)
            root.rotation_euler.x = math.radians(-88+36*smooth(0,1,t)); root.keyframe_insert("rotation_euler", frame=f)
        cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = 2.2; cam.data.dof.focus_object = D

if SHOT == "D":
    M = mats(); sky([(0, (.80, .62, .58)), (.5, (.98, .86, .80)), (1, (.95, .93, .95))], .75)
    # fon: soldan sağa gül -> çay
    bm, nt, b = mat("bg", Roughness=1); n, l = nt.nodes, nt.links; tc = n.new("ShaderNodeTexCoord"); sx = n.new("ShaderNodeSeparateXYZ"); c = n.new("ShaderNodeValToRGB")
    l.new(tc.outputs["Generated"], sx.inputs[0]); l.new(sx.outputs[0], c.inputs[0]); l.new(c.outputs[0], b.inputs["Base Color"])
    c.color_ramp.elements[0].position = .40; c.color_ramp.elements[0].color = (.93, .70, .70, 1); c.color_ramp.elements[1].position = .60; c.color_ramp.elements[1].color = (.76, .86, .66, 1)
    e = c.color_ramp.elements.new(.5); e.color = (.94, .91, .87, 1)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 5, 3), rotation=(math.pi/2, 0, 0)); o = bpy.context.object; o.scale = (16, 12, 1); o.data.materials.append(bm)
    # su
    wm, nt, b = mat("pool", Base_Color=(.84, .82, .80, 1), Roughness=.04); b.inputs["Specular IOR Level"].default_value = .8
    ng = 260; xs = np.linspace(-4, 4, ng); ys = np.linspace(-3, 5, ng); X, Y = np.meshgrid(xs, ys)
    wo = obj(mesh("pool", np.stack([X, Y, 0*X], -1).reshape(-1, 3), gridf(ng, ng), wm)); IMP = Vector((.02, -1.02, 0)); HIT = 5
    r = np.hypot(X-IMP.x, Y-IMP.y).reshape(-1)
    # taş kaide
    st, nt, b = mat("stone", Roughness=.75); n, l = nt.nodes, nt.links; ns = n.new("ShaderNodeTexNoise"); ns.inputs["Scale"].default_value = 5; ns.inputs["Detail"].default_value = 9
    cr = n.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].position = .35; cr.color_ramp.elements[0].color = (.74, .69, .63, 1); cr.color_ramp.elements[1].position = .6; cr.color_ramp.elements[1].color = (.93, .91, .88, 1)
    tc = n.new("ShaderNodeTexCoord"); l.new(tc.outputs["Object"], ns.inputs[0]); l.new(ns.outputs[0], cr.inputs[0]); l.new(cr.outputs[0], b.inputs["Base Color"]); bp = n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .35; bp.inputs["Distance"].default_value = .03; l.new(ns.outputs[0], bp.inputs["Height"]); l.new(bp.outputs[0], b.inputs["Normal"])
    def slab(x, y, rad, h):
        bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=rad, depth=h, location=(x, y, h/2)); o = bpy.context.object; o.data.materials.append(st); mo = o.modifiers.new("b", "BEVEL"); mo.width = .03; mo.segments = 3
        rm = o.modifiers.new("r", "REMESH"); rm.mode = "VOXEL"; rm.voxel_size = .011; rm.use_smooth_shade = True
        for ty, sz, am in (("VORONOI", .16, .022), ("CLOUDS", .05, .012)):          # gerçek displacement: gözenekli kireçtaşı
            tx = bpy.data.textures.new(ty, ty); tx.noise_scale = sz; dm = o.modifiers.new("d", "DISPLACE"); dm.texture = tx; dm.strength = am; dm.mid_level = .5; dm.texture_coords = "GLOBAL"
        return h
    zb = slab(-.40, .12, .52, .34); zt = slab(.46, .02, .46, .16)
    for i in range(26):                                                    # çakıllar (ürün fotoğrafındaki gibi)
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4, radius=1); o = bpy.context.object; sd = Vector((i*3.1, 0, 0)); k = R.uniform(.035, .10)
        for v in o.data.vertices: v.co *= 1+.22*noise.noise(v.co*1.1+sd)+.03*noise.noise(v.co*5+sd)
        a = R.uniform(-2.9, -.2); rd = R.uniform(.78, 1.35); o.location = (.05+rd*1.05*math.cos(a), .1+rd*.72*math.sin(a), k*.25); o.scale = (k*1.3, k, k*.62); o.rotation_euler.z = R.uniform(0, 6)
        if abs(o.location.x) < .30: o.location.x = math.copysign(R.uniform(.45, .8), o.location.x)
        o.data.materials.append(st); o.data.shade_smooth()
    # şişe
    BW, BH, BD = .50, 1.02, .30
    def rbox(w, d, rc, nseg=10):
        out = []
        for cx, cy, a0 in ((w/2-rc, d/2-rc, 0), (-w/2+rc, d/2-rc, 90), (-w/2+rc, -d/2+rc, 180), (w/2-rc, -d/2+rc, 270)):
            for i in range(nseg): a = math.radians(a0+90*i/(nseg-1)); out.append((cx+rc*math.cos(a), cy+rc*math.sin(a)))
        return out
    def loft(rings, m, name, cap=True):
        V, F = [], []; k = len(rings[0][0])
        for pts, z in rings: V += [(x, y, z) for x, y in pts]
        for j in range(len(rings)-1): F += [(j*k+i, j*k+(i+1) % k, (j+1)*k+(i+1) % k, (j+1)*k+i) for i in range(k)]
        if cap: F += [tuple(range(k))[::-1], tuple(range(len(V)-k, len(V)))]
        return mesh(name, V, F, m)
    def body(inset, z0, z1, neck, m, name):
        rg = []
        for i in range(7): a = i/6*math.pi/2; k = (1-math.sin(a))*.06; rg.append((rbox(BW-2*inset-2*k, BD-2*inset-2*k, max(.02, .12-inset-k*.6)), z0+.06*(1-math.cos(a))))
        for i in range(11):
            a = i/10*math.pi/2; s = 1-math.cos(a); w = lerp(BW-2*inset, neck, s); dd = lerp(BD-2*inset, neck, s); rg.append((rbox(w, dd, min(min(w, dd)/2-.001, lerp(.12-inset, neck/2, s))), z1-.13+.13*math.sin(a)))
        return loft(rg, m, name)
    gl = glass("bglass", 1.46, (.985, 1, .995)); B = obj(None, (-.40, .10, zb+.002), (0, 0, math.radians(9)))
    obj(body(0, 0, BH, .17, gl, "bottle"), parent=B); 
    gm, nt, b = mat("gold", Base_Color=(.95, .66, .30, 1), Metallic=1, Roughness=.16)
    def turned(prof, m, name): return loft([([(r_*math.cos(2*math.pi*i/64), r_*math.sin(2*math.pi*i/64)) for i in range(64)], z) for r_, z in prof], m, name)
    o = obj(turned([(.115, BH-.01), (.12, BH), (.12, BH+.045), (.108, BH+.055), (.118, BH+.07), (.108, BH+.085), (.118, BH+.10), (.108, BH+.112), (.118, BH+.12), (.118, BH+.15), (.112, BH+.157), (.055, BH+.158), (.055, BH+.20), (.078, BH+.202), (.082, BH+.21), (.082, BH+.36), (.076, BH+.37)], gm, "cap"), parent=B)
    o.modifiers.new("e", "EDGE_SPLIT").split_angle = math.radians(40)
    nm, nt, b = mat("nozzle", Base_Color=(.93, .92, .90, 1), Roughness=.35); na = math.radians(-116)          # fotoğraftaki beyaz püskürtme ağzı
    for r_, dp, m_ in ((.027, .078, gm), (.021, .0795, nm)):
        q_ = Vector((math.cos(na), math.sin(na), 0)).to_track_quat("Z", "Y").to_matrix(); c_ = Vector((math.cos(na)*dp, math.sin(na)*dp, BH+.318))
        pt = [[c_+q_@Vector((r_*math.cos(i*math.pi/16), r_*math.sin(i*math.pi/16), h_)) for i in range(32)] for h_ in (-.02, .004)]
        o = obj(mesh("nz", [tuple(v) for g_ in pt for v in g_], [(i, (i+1) % 32, 32+(i+1) % 32, 32+i) for i in range(32)]+[tuple(range(32, 64))], m_), parent=B); o.modifiers.new("e", "EDGE_SPLIT").split_angle = math.radians(40)
    pm, nt, b = mat("straw", Base_Color=(.93, .93, .92, 1), Roughness=.35, Emission_Color=(.95, .93, .90, 1), Emission_Strength=.38); obj(turned([(.012, .08), (.012, BH-.02)], pm, "straw"), parent=B)
    def imgmat(name, path, rough):
        m, nt, b = mat(name, Roughness=rough); t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(str(path)); nt.links.new(t.outputs[0], b.inputs["Base Color"]); return m
    lw, lh = .375, .855; rc = .02; pts = rbox(lw, lh, rc, 6)
    lab = mesh("label", [(x, -BD/2-.003, y+.065+lh/2) for x, y in pts], [tuple(range(len(pts)))], imgmat("label", AS/"label.png", .55), smooth=False)
    uv = lab.uv_layers.new(); 
    for li, lp in enumerate(lab.loops): x, y = pts[lp.vertex_index]; uv.data[li].uv = (x/lw+.5, y/lh+.5)
    obj(lab, parent=B)
    # tüp
    pr = json.load(open(AS/"tube.json"))[::-1]; H = 1.30; y0 = pr[0][0]; k = H/(pr[-1][0]-y0); xc = (pr[0][1]+pr[0][2])/2; V, F, UV = [], [], []; ns_ = 48
    for i, (y, a, b_) in enumerate(pr):
        z = (y-y0)*k; w = (b_-a)/2*k; cx = ((a+b_)/2-xc)*k; u = max(0, (z/H-.17)/.83); dp = w if z/H < .17 else lerp(w, .012, u**1.1)
        for j in range(ns_):
            an = 2*math.pi*j/ns_; V.append((cx+w*math.cos(an), dp*math.sin(an), z)); UV.append((lerp(a+.004, b_-.004, .5+.5*math.cos(an)), y))
    for i in range(len(pr)-1): F += [(i*ns_+j, i*ns_+(j+1) % ns_, (i+1)*ns_+(j+1) % ns_, (i+1)*ns_+j) for j in range(ns_)]
    F += [tuple(range(ns_))[::-1], tuple(range(len(V)-ns_, len(V)))]
    tu = mesh("tube", V, F, imgmat("tube", AS/"jeju1.jpg", .38)); uv = tu.uv_layers.new()
    for li, lp in enumerate(tu.loops): uv.data[li].uv = UV[lp.vertex_index]
    obj(tu, (.46, .02, zt+.002), (0, 0, math.radians(-8)))
    # güller, yapraklar
    for p, s, ro in (((-.93, -.30, .10), .30, (.5, -.3, 0)), ((-1.02, .45, .22), .36, (.3, -.5, 1)), ((-.62, -.62, .05), .19, (.6, .1, 2)), ((-1.2, .05, .02), .24, (.4, -.4, 3))):
        Q = rose(32, True); sub(obj(mesh("r", Q[0], Q[1], M["petal"], Q[2]), p, ro, s), 1)
        for i in range(4): q = leaf(1, .3, nu=5, nv=10); obj(mesh("rl", q[0], q[1], M["rleaf"], q[2]), (p[0], p[1], p[2]+.02), (R.uniform(-.1, .35), R.uniform(-.3, .3), R.uniform(0, 6.28)), s*1.25)
    for i in range(34):
        q = leaf(1, .24, .2, R.uniform(.2, .8), nu=5, nv=12); a = R.uniform(-.7, 2.6); bx = R.choice([(.98, .30), (1.08, -.12), (.86, -.42)])
        obj(mesh("tl", q[0], q[1], M["tea"], q[2]), (bx[0], bx[1], .02), (R.uniform(.25, 1.25), R.uniform(-.3, .3), R.uniform(0, 6.28)), R.uniform(.28, .52))
    fp = petal(.16, .075, .35, .5, .6, 9, 9)
    for i in range(9): obj(mesh("p", fp[0], fp[1], M["petal"], fp[2]), (R.uniform(-1.1, .15), R.uniform(-1.25, -.55), .012), (math.radians(-80), 0, R.uniform(0, 6)), R.uniform(.7, 1.1))
    # düşen damla ve halkalar
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=.075); d = bpy.context.object; d.data.shade_smooth(); d.data.materials.append(glass("w2"))
    for f in range(1, LEN+1):
        d.location = (IMP.x, IMP.y, max(-.3, .06+1.6*(HIT-f)/HIT)); d.keyframe_insert("location", frame=f)
    def pool(sc, dg=None):
        t = max(0, (S.frame_current-HIT)/FPS); co = np.stack([X.reshape(-1), Y.reshape(-1), np.zeros(ng*ng)], -1)
        if t > 0:
            fr = r-.95*t; co[:, 2] = .030*np.sin(fr*24)*np.exp(-(fr/.42)**2)*math.exp(-t*.75)/(1+r*1.2)+.05*math.exp(-t*6)*np.cos(r*20)*np.exp(-(r/.16)**2)
        wo.data.vertices.foreach_set("co", co.reshape(-1).astype("f")); wo.data.update()
    bpy.app.handlers.frame_change_pre.append(pool)
    light("AREA", (-3, -1.6, 3.6), (0, 0, .7), 190, (1, .82, .72), 1.6); light("AREA", (3, -1, 2.6), (.3, 0, .7), 95, (.90, 1, .92), 1.4)
    light("AREA", (0, 3.4, 3.4), (0, 0, .8), 120, (1, .95, .88), 2.2)
    # camın kenarlarını çizen koyu paneller (kadraj dışında)
    dk, nt, b = mat("dark", Base_Color=(.03, .025, .025, 1), Roughness=1)
    for x, y in ((-2.0, 1.1), (1.75, 1.6)):
        bpy.ops.mesh.primitive_plane_add(size=1, location=(x, y, 1), rotation=(math.pi/2, 0, math.radians(70 if x < 0 else -70))); o = bpy.context.object; o.scale = (.9, 2.6, 1); o.data.materials.append(dk); o.visible_camera = False; o.visible_diffuse = False; o.visible_shadow = False
    cam = camera(52)
    for f in range(1, LEN+1):
        t = (f-1)/(LEN-1); e = 1-(1-t)**2.6; dist = lerp(3.6, 4.9, e); an = lerp(-.20, .05, e)
        aim(cam, (dist*math.sin(an)+.02, -dist*math.cos(an), lerp(.50, 1.05, e)), (.02, 0, lerp(.42, 1.06, e)), f)
    cam.data.dof.use_dof = True; cam.data.dof.focus_distance = 4.4; cam.data.dof.aperture_fstop = 5
    for f in range(1, LEN+1):
        t = (f-1)/(LEN-1); e = 1-(1-t)**2.6; cam.data.dof.focus_distance = lerp(3.4, 4.75, e); cam.data.dof.keyframe_insert("focus_distance", frame=f)

# ---------- render ----------
S.render.engine = "CYCLES"; c = S.cycles; c.samples = int(SPP); c.use_adaptive_sampling = True; c.adaptive_threshold = .04; c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"
c.max_bounces = 10 if SHOT != "B" else 5; c.diffuse_bounces = 2; c.glossy_bounces = 4; c.transmission_bounces = 10 if SHOT != "B" else 3; c.transparent_max_bounces = 8; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4
S.render.use_persistent_data = True; S.render.resolution_x, S.render.resolution_y = 1080, 1920; S.render.resolution_percentage = int(PCT); S.render.fps = FPS
S.view_settings.view_transform = "Khronos PBR Neutral"; S.view_settings.exposure = {"A": 0, "B": .1, "C": .05, "D": -.62}[SHOT]
S.render.image_settings.file_format = "PNG"; pathlib.Path(OUT).mkdir(parents=True, exist_ok=True)
S.frame_start, S.frame_end = 1, LEN
if SEL and "-" in SEL: S.frame_start, S.frame_end = map(int, SEL.split("-"))
if SEL and "-" not in SEL:
    for f in map(int, SEL.split(",")): S.frame_set(f); S.render.filepath = f"{OUT}/{SHOT}_{f:04d}.png"; bpy.ops.render.render(write_still=True)
else:
    S.render.use_overwrite = False; S.render.filepath = f"{OUT}/{SHOT}_####.png"; bpy.ops.render.render(animation=True)
