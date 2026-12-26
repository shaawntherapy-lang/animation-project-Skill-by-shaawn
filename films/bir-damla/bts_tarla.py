"""Tarla sahnesi (scene.py B) için gerçek Blender penceresi: fareyle çevirme, nesne seçip taşıma. İmleç konumu imlec_*.json'a yazılır.
xvfb-run blender tarla.blend -P bts_tarla.py -- <klasör> <kare,kare|baş-son>"""
import bpy, sys, os, json, math, subprocess, pathlib, time
from mathutils import Vector
from bpy_extras.view3d_utils import location_3d_to_region_2d as proj
A = sys.argv[sys.argv.index("--")+1:]; OUT = A[0]; pathlib.Path(OUT).mkdir(parents=True, exist_ok=True)
FR = list(range(int(A[1].split("-")[0]), int(A[1].split("-")[1])+1)) if "-" in A[1] else [int(x) for x in A[1].split(",")]
FR = [n for n in FR if not os.path.exists(f"{OUT}/u_{n:04d}.png")]
T1, T2, END = 80, 205, 265; TOP = Vector((.0, 1.0, 12.3)); st = {"i": 0, "p": 0, "r": 0}; X = {}
P = bpy.context.preferences; P.view.ui_scale = 1.35; P.view.show_splash = False; P.view.smooth_view = 0; P.view.show_statusbar_stats = True
def ez(a, b, x): t = min(1, max(0, (x-a)/(b-a))); return t*t*(3-2*t)
def lerp(a, b, t): return a+(b-a)*t
def W():
    w = bpy.context.window_manager.windows[0]; v = max((a for a in w.screen.areas if a.type == "VIEW_3D"), key=lambda a: a.width*a.height); return w, w.screen, v
def prepare(k):
    w = bpy.context.window_manager.windows[0]
    if k < 2:
        a = next(a for a in w.screen.areas if a.type == ("PROPERTIES", "OUTLINER")[k])
        with bpy.context.temp_override(window=w, screen=w.screen, area=a, region=a.regions[-1]): bpy.ops.screen.area_close()
        return
    bpy.context.scene.eevee.taa_samples = 4; NM = {"rb": "Rose_Bush", "rf": "Rose_Bloom", "tb": "Tea_Bush", "bark": "Tree_Trunk", "crown": "Tree_Crown", "core": "Bush_Core", "fp": "Petal", "fl": "Leaf"}
    COL = {"Rose_Bloom": (1, .36, .52), "Rose_Bush": (.25, .62, .30), "Tea": (.50, .88, .35), "Tree_T": (.75, .52, .34), "Tree_C": (.30, .72, .34), "Petal": (1, .5, .62)}
    X["grow"] = []
    fg = bpy.data.node_groups["Fog"].nodes["range"]; fg.inputs[1].default_value, fg.inputs[2].default_value, fg.inputs[4].default_value = 6, 24, .6          # kamera burada daha uzak: sisi ona göre aç
    for o in list(bpy.data.objects):
        if o.type != "MESH": continue
        q = o.data.name.split(".")[0]; o.name = next((v for a, v in NM.items() if q.startswith(a)), "Ground" if len(o.data.vertices) > 9e3 else "Sun_Disc" if q == "Sphere" else "Mist")
        o.color = (*next((c for a, c in COL.items() if o.name.startswith(a)), (.55, .48, .42)), 1); c = o.matrix_world.translation
        if o.name.startswith(("Mist", "Sun_Disc", "Bush_Core", "Petal", "Leaf")): o.hide_set(True)
        elif not o.name.startswith("Ground") and c.normalized().dot(TOP.normalized()) < .50: o.hide_set(True)          # arka yüz: kamera görmez, gizle
    fr = [o for o in bpy.data.objects if o.type == "MESH" and not o.hide_get() and not o.name.startswith("Ground")]; rows = sorted({round(o.matrix_world.translation.x, 1) for o in fr if o.name.startswith("Rose")}, key=abs)
    for o in fr:                                                                        # ekim sırası: sıra sıra çalılar, sonra ağaçlar
        c = o.matrix_world.translation; X["grow"].append((o, 58+int(10*abs(math.sin(c.x*7+c.y*3))) if o.name.startswith("Tree") else 8+rows.index(min(rows, key=lambda q: abs(q-c.x)))*4+int((c.y+8)*.9)))
    def pair(pre, a, b):
        t = Vector((a[0], a[1], 0)); o = min((o for o in bpy.data.objects if o.name.startswith(pre[0]) and o.matrix_world.translation.z > 8), key=lambda o: ((o.matrix_world.translation-t).xy).length)
        g = [q for q in bpy.data.objects if q.type == "MESH" and (q.matrix_world.translation-o.matrix_world.translation).length < 1e-3 and q.name.startswith(tuple(pre))]; return [(q, q.matrix_world.copy()) for q in g], Vector(b)
    X["bush"] = pair(("Rose_Bloom", "Rose_Bush"), (-.86, -1.9), (1.75, -.5, .75)); X["tree"] = pair(("Tree_Crown", "Tree_Trunk"), (-.86, 1.2), (2.9, -.9, .25))
    print("PICK", [[(o.name, tuple(round(v, 2) for v in m.translation)) for o, m in X[k][0]] for k in ("bush", "tree")], len(X["grow"]), flush=True)
def cam(n):
    k = ez(8, 66, n); d = lerp(24, 11.5, k); piv = Vector((0, 0, 8.5)).lerp(TOP, k); az = lerp(-60, -28, ez(0, 74, n)); el = lerp(18, 24, k)
    az += 50*ez(84, 118, n); el += 9*ez(84, 118, n); az -= 58*ez(T2+4, END-6, n); el -= 13*ez(T2+4, END-6, n); d -= 4.2*ez(T2-8, END, n); return math.radians(az), math.radians(el), d, piv
def pose(n):
    w, s, v = W(); sp = v.spaces.active; r = sp.region_3d; sh = sp.shading; ov = sp.overlay; wire, mat = n < T1, n >= T2; sh.type = "WIREFRAME" if wire else "MATERIAL" if mat else "SOLID"
    ov.show_stats = True; ov.show_extras = ov.show_relationship_lines = ov.show_cursor = ov.show_object_origins = False; ov.show_floor = ov.show_axis_x = ov.show_axis_y = not mat; sp.show_region_ui = False; sp.lens = 60; sp.clip_end = 300
    if wire: sh.wireframe_color_type = "OBJECT"; sh.show_xray_wireframe = True; sh.xray_alpha_wireframe = .1
    elif not mat: sh.light = "MATCAP"; sh.color_type = "SINGLE"; sh.single_color = (.78, .75, .73); sh.show_cavity = True; sh.cavity_type = "WORLD"
    else: sh.use_scene_lights = sh.use_scene_world = True
    for i, (o, k) in enumerate(X["grow"]): 
        h = n < k
        if o.hide_get() != h: o.hide_set(h)
    az, el, d, piv = cam(n); di = Vector((math.sin(az)*math.cos(el), -math.cos(az)*math.cos(el), math.sin(el))); r.view_perspective = "PERSP"; r.view_location = piv; r.view_rotation = di.to_track_quat("Z", "Y"); r.view_distance = d
    act = "bush" if 130 <= n < 166 else "tree" if 178 <= n < T2+3 else None; vl = w.view_layer
    for key, a, b in (("bush", 136, 160), ("tree", 184, 202)):
        t = ez(a, b, n); g, dv = X[key]; up = Vector((0, 0, (1.7 if key == "bush" else 1.9)*math.sin(math.pi*t)**.8))
        for o, m in g:
            q = m.copy(); q.translation = m.translation+Vector((dv.x*t, dv.y*t, 0))+up-Vector((0, 0, .10*t)); o.matrix_world = q
            if o.select_get() != (act == key): o.select_set(act == key)
    vl.objects.active = X[act or "bush"][0][0][0]; sp.show_gizmo_object_translate = act is not None; X["act"] = act; v.tag_redraw()
def cursor(n):
    """imleç: pencere pikseli (sol üst köken) ve basılı mı"""
    w, s, v = W(); rg = next(r for r in v.regions if r.type == "WINDOW"); r3 = v.spaces.active.region_3d; r3.update()
    def pt(key):
        q = proj(rg, r3, X[key][0][0][0].matrix_world.translation+Vector((0, 0, .45 if key == "bush" else 1.2))); return Vector((rg.x+q.x, w.height-(rg.y+q.y)))
    az = math.degrees(cam(n)[0]); el = math.degrees(cam(n)[1]); o1 = Vector((560-(az-(-3))*5.2, 760+(el-28)*9)); L = lambda a, b, t: a.lerp(b, t)
    if n < 122: p = o1
    elif n < 134: p = L(o1, pt("bush"), ez(122, 132, n))
    elif n < 164: p = pt("bush")
    elif n < 182: p = L(pt("bush"), pt("tree"), ez(165, 178, n))
    elif n < T2: p = pt("tree")
    else: p = L(pt("tree"), Vector((820+(az-22)*7.0, 860+(el-33)*8)), ez(T2, T2+6, n))
    return round(p.x, 1), round(p.y, 1), int(84 <= n < 120 or 134 <= n < 162 or 182 <= n < 203 or n >= T2+4 or n < 74)
def step():
    if st["r"] < 3: prepare(st["r"]); st["r"] += 1; return .4
    if st["i"] >= len(FR): bpy.ops.wm.quit_blender(); return None
    n = FR[st["i"]]; w, s, v = W()
    if st["p"] == 0: pose(n); st["p"] = 1; return .02
    t = time.time(); bpy.ops.wm.redraw_timer(type="DRAW_WIN_SWAP", iterations=(4 if n >= T2 else 2)+(8 if st["i"] == 0 else 0)); c = cursor(n)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "x11grab", "-draw_mouse", "0", "-video_size", f"{w.width}x{w.height}", "-i", os.environ["DISPLAY"], "-frames:v", "1", f"{OUT}/u_{n:04d}.png"]); json.dump(c, open(f"{OUT}/c_{n:04d}.json", "w"))
    print("SHOT", n, round(time.time()-t, 1), c, flush=True); st["i"] += 1; st["p"] = 0; return .01
def tick():
    try: return step()
    except Exception: import traceback; traceback.print_exc(); sys.stderr.flush(); os._exit(1)
bpy.app.timers.register(tick, first_interval=2.5)
