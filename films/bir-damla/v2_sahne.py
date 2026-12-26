"""v2 Isparta sahnesi, Blender'da: derinlik haritasından 3D tarla + ayrı katmanlar.  blender -b -P v2_sahne.py -- <v2tex> <çıktı.blend>"""
import bpy, sys, math, numpy as np, pathlib, random
T, OUT = sys.argv[sys.argv.index("--")+1:]; T = pathlib.Path(T).resolve(); z = np.load(T/"d.npz"); D, yh = z["D"], float(z["yh"]); F, CX = 1075., 378.; FAR = 26.; random.seed(3)
bpy.ops.wm.read_factory_settings(use_empty=False)
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
S = bpy.context.scene; COL = S.collection
def mat(n, img, alpha=False):
    m = bpy.data.materials.new(n); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(str(T/img)); t.extension = "EXTEND"; e = nt.nodes.new("ShaderNodeEmission"); o = nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(t.outputs[0], e.inputs[0])
    if alpha:
        a = nt.nodes.new("ShaderNodeBsdfTransparent"); x = nt.nodes.new("ShaderNodeMixShader"); nt.links.new(t.outputs[1], x.inputs[0]); nt.links.new(a.outputs[0], x.inputs[1]); nt.links.new(e.outputs[0], x.inputs[2]); nt.links.new(x.outputs[0], o.inputs[0])
    else: nt.links.new(e.outputs[0], o.inputs[0])
    nt.nodes.active = t; return m
def obj(n, V, Fc, uv, m):
    me = bpy.data.meshes.new(n); me.from_pydata(V, [], Fc); me.update(); u = me.uv_layers.new()
    for l in me.loops: u.data[l.index].uv = uv[l.vertex_index]
    me.materials.append(m); o = bpy.data.objects.new(n, me); COL.objects.link(o); return o
tm = mat("Tarla", "tarla.png"); H, W = D.shape
xs = np.linspace(0, W-1, 252); ys = np.concatenate([np.linspace(yh+36, yh+130, 90, endpoint=False), np.linspace(yh+130, H-1, 230)]); V, UV = [], []
for y in ys:
    for x in xs:
        Z = min(FAR, 1/max(1e-3, D[int(y), int(x)])); V.append(((x-CX)/F*Z, Z, 1-(y-yh)/F*Z)); UV.append((x/(W-1), 1-y/(H-1)))
k = len(xs); g = obj("Isparta_Field", V, [(j*k+i, (j+1)*k+i, (j+1)*k+i+1, j*k+i+1) for j in range(len(ys)-1) for i in range(k-1)], UV, tm); g.data.shade_smooth()
sy = lambda y: 1-(y-yh)/F*FAR
obj("Sky_Mountains", [(-CX/F*FAR, FAR, sy(yh+60)), ((W-CX)/F*FAR, FAR, sy(yh+60)), ((W-CX)/F*FAR, FAR, sy(0)), (-CX/F*FAR, FAR, sy(0))], [(0, 1, 2, 3)], [(0, 1-(yh+60)/H), (1, 1-(yh+60)/H), (1, 1), (0, 1)], tm)
def card(n, img, x, y, zb, h, flip=False, rot=(0, 0, 0)):
    m = bpy.data.materials.get(img) or mat(img, img+".png", True); a = m.node_tree.nodes.active.image.size; w = h*a[0]/a[1]; u = [(0, 0), (1, 0), (1, 1), (0, 1)]; u = [(1-p, q) for p, q in u] if flip else u
    o = obj(n, [(-w/2, 0, 0), (w/2, 0, 0), (w/2, 0, h), (-w/2, 0, h)], [(0, 1, 2, 3)], u, m); o.location = (x, y, zb); o.rotation_euler = rot; return o
for i, (l, dl, im) in enumerate([(.62, -9, "kids0"), (.735, 6, "kiz0"), (.86, -3, "kids1")]): f = 215+dl; card(f"Child_{i+1}", im, (393+l*f-CX)/f, F/f, 0, .33, i == 2)
for i in range(9): card(f"Bird_{i+1}", f"kus{(0,1,2,4,5,1,0,2,4)[i]}", -1.3-abs(i-3)*.42+random.uniform(-.1, .1)+2.2, 9+random.uniform(-.6, .6), 3.0+(i-3)*.15+random.uniform(-.1, .1), .30)
card("Rose_Bush_L", "gul", -.62, 1.75, -.05, .52); card("Rose_Bush_R", "gul", .70, 1.95, -.05, .56, True)
for i in range(16): card(f"Petal_{i+1}", f"yaprak{i%6}", random.uniform(-1.1, 1.1), random.uniform(1.8, 4.5), random.uniform(.6, 1.7), random.uniform(.035, .06), rot=(random.uniform(-.7, .7), random.uniform(0, 6), random.uniform(-.7, .7)))
c = bpy.data.cameras.new("Camera"); c.sensor_fit = "VERTICAL"; c.sensor_height = 36; c.lens = F*36/H*1.2; c.shift_y = (yh-H/2)/H*-1*0; o = bpy.data.objects.new("Camera", c); COL.objects.link(o); o.location = (0, 0, 1.02); o.rotation_euler = (math.pi/2-math.atan((H/2-yh-20)/F), 0, 0); S.camera = o
wd = bpy.data.worlds.new("W"); S.world = wd; wd.use_nodes = True; wd.node_tree.nodes["Background"].inputs[0].default_value = (.03, .03, .035, 1)
S.render.engine = "BLENDER_EEVEE"; S.view_settings.view_transform = "Standard"; S.render.resolution_x, S.render.resolution_y = 1080, 1920; S.render.fps = 30; S.frame_end = 120
bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=str(pathlib.Path(OUT).resolve())); print("OBJ", len(bpy.data.objects))
